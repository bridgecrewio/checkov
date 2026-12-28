import unittest
from pathlib import Path

from checkov.common.models.enums import CheckResult
from checkov.runner_filter import RunnerFilter
from checkov.terraform.checks.resource.aws.ECSContainerPrivilege import check
from checkov.terraform.runner import Runner


class TestECSContainerPrivilege(unittest.TestCase):
    def test(self):
        # given
        test_files_dir = Path(__file__).parent / "example_ECSContainerPrivilege"

        # when
        report = Runner().run(root_folder=str(test_files_dir), runner_filter=RunnerFilter(checks=[check.id]))

        # then
        summary = report.get_summary()

        passing_resources = {
            "aws_ecs_task_definition.pass",
            "aws_ecs_task_definition.pass_unknown_key",
        }
        failing_resources = {
            "aws_ecs_task_definition.fail"
        }

        passed_check_resources = {c.resource for c in report.passed_checks}
        failed_check_resources = {c.resource for c in report.failed_checks}

        self.assertEqual(summary["passed"], len(passing_resources))
        self.assertEqual(summary["failed"], len(failing_resources))
        self.assertEqual(summary["skipped"], 0)
        self.assertEqual(summary["parsing_errors"], 0)

        self.assertEqual(passing_resources, passed_check_resources)
        self.assertEqual(failing_resources, failed_check_resources)

    def test_plan_privileged_container_fails(self):
        result = check.scan_resource_conf(
            {"container_definitions": [{"name": "second", "privileged": True}]}
        )

        self.assertEqual(CheckResult.FAILED, result)
        self.assertEqual(["container_definitions/[0]/privileged"], check.evaluated_keys)

    def test_plan_unprivileged_container_passes(self):
        result = check.scan_resource_conf(
            {"container_definitions": [{"name": "second", "privileged": False}]}
        )

        self.assertEqual(CheckResult.PASSED, result)


if __name__ == "__main__":
    unittest.main()