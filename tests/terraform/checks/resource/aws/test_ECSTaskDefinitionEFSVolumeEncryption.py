import unittest
from pathlib import Path

import hcl2

from checkov.common.models.enums import CheckResult
from checkov.runner_filter import RunnerFilter
from checkov.terraform.checks.resource.aws.ECSTaskDefinitionEFSVolumeEncryption import check
from checkov.terraform.runner import Runner

class TestECSTaskDefinitionEFSVolumeEncryption(unittest.TestCase):

    def test_success_no_volume(self):
        hcl_res = hcl2.loads("""
resource "aws_ecs_task_definition" "test" {
  family                = "service"
  container_definitions = file("task-definitions/service.json")

  volume {
    name      = "service-storage"
    host_path = "/ecs/service-storage"
  }

  placement_constraints {
    type       = "memberOf"
    expression = "attribute:ecs.availability-zone in [us-west-2a, us-west-2b]"
  }
}
        """)
        resource_conf = hcl_res['resource'][0]['aws_ecs_task_definition']['test']
        scan_result = check.scan_resource_conf(conf=resource_conf)
        self.assertEqual(CheckResult.PASSED, scan_result)

    def test_success(self):
        hcl_res = hcl2.loads("""
resource "aws_ecs_task_definition" "test" {
  family                = "service"
  container_definitions = file("task-definitions/service.json")

  volume {
    name = "service-storage"

    efs_volume_configuration {
      file_system_id          = aws_efs_file_system.fs.id
      root_directory          = "/opt/data"
      transit_encryption      = "ENABLED"
      transit_encryption_port = 2999
      authorization_config {
        access_point_id = aws_efs_access_point.test.id
        iam             = "ENABLED"
      }
    }
  }
}
        """)
        resource_conf = hcl_res['resource'][0]['aws_ecs_task_definition']['test']
        scan_result = check.scan_resource_conf(conf=resource_conf)
        self.assertEqual(CheckResult.PASSED, scan_result)
        
    def test_failure(self):
        hcl_res = hcl2.loads("""
resource "aws_ecs_task_definition" "test" {
  family                = "service"
  container_definitions = file("task-definitions/service.json")

  volume {
    name = "service-storage"

    efs_volume_configuration {
      file_system_id          = aws_efs_file_system.fs.id
      root_directory          = "/opt/data"
      transit_encryption_port = 2999
      authorization_config {
        access_point_id = aws_efs_access_point.test.id
        iam             = "ENABLED"
      }
    }
  }
}
        """)
        resource_conf = hcl_res['resource'][0]['aws_ecs_task_definition']['test']
        scan_result = check.scan_resource_conf(conf=resource_conf)
        self.assertEqual(CheckResult.FAILED, scan_result)


    def test_failure_explicit(self):
        hcl_res = hcl2.loads("""
resource "aws_ecs_task_definition" "test" {
  family                = "service"
  container_definitions = file("task-definitions/service.json")

  volume {
    name = "service-storage"

    efs_volume_configuration {
      file_system_id          = aws_efs_file_system.fs.id
      root_directory          = "/opt/data"
      transit_encryption      = "DISABLED"
      transit_encryption_port = 2999
      authorization_config {
        access_point_id = aws_efs_access_point.test.id
        iam             = "ENABLED"
      }
    }
  }
}
        """)
        resource_conf = hcl_res['resource'][0]['aws_ecs_task_definition']['test']
        scan_result = check.scan_resource_conf(conf=resource_conf)
        self.assertEqual(CheckResult.FAILED, scan_result)

    def test_multiple_volumes(self):
        test_files_dir = Path(__file__).parent / "example_ECSTaskDefinitionEFSVolumeEncryption"
        report = Runner().run(root_folder=str(test_files_dir), runner_filter=RunnerFilter(checks=[check.id]))
        summary = report.get_summary()

        passing_resources = {
            "aws_ecs_task_definition.enabled_then_enabled",
            "aws_ecs_task_definition.non_efs_then_enabled",
        }
        failing_resources = {
            "aws_ecs_task_definition.enabled_then_disabled",
            "aws_ecs_task_definition.disabled_then_enabled",
            "aws_ecs_task_definition.disabled_then_disabled",
            "aws_ecs_task_definition.enabled_then_omitted",
            "aws_ecs_task_definition.non_efs_then_disabled",
            "aws_ecs_task_definition.enabled_then_non_efs_then_omitted",
            "aws_ecs_task_definition.omitted_then_non_efs_then_enabled",
        }
        expected_failing_evaluated_keys = {
            "aws_ecs_task_definition.enabled_then_disabled": ["volume/[1]/efs_volume_configuration/[0]"],
            "aws_ecs_task_definition.disabled_then_enabled": ["volume/[0]/efs_volume_configuration/[0]"],
            "aws_ecs_task_definition.disabled_then_disabled": ["volume/[0]/efs_volume_configuration/[0]"],
            "aws_ecs_task_definition.enabled_then_omitted": ["volume/[1]/efs_volume_configuration/[0]"],
            "aws_ecs_task_definition.non_efs_then_disabled": ["volume/[1]/efs_volume_configuration/[0]"],
            "aws_ecs_task_definition.enabled_then_non_efs_then_omitted": ["volume/[2]/efs_volume_configuration/[0]"],
            "aws_ecs_task_definition.omitted_then_non_efs_then_enabled": ["volume/[0]/efs_volume_configuration/[0]"],
        }

        passed_check_resources = {c.resource for c in report.passed_checks}
        failed_check_resources = {c.resource for c in report.failed_checks}
        failed_evaluated_keys = {c.resource: c.check_result.get("evaluated_keys") for c in report.failed_checks}

        self.assertEqual(passing_resources, passed_check_resources)
        self.assertEqual(failing_resources, failed_check_resources)
        self.assertEqual(expected_failing_evaluated_keys, failed_evaluated_keys)
        self.assertEqual(summary["passed"], len(passing_resources))
        self.assertEqual(summary["failed"], len(failing_resources))
        self.assertEqual(summary["skipped"], 0)
        self.assertEqual(summary["parsing_errors"], 0)

if __name__ == '__main__':
    unittest.main()
