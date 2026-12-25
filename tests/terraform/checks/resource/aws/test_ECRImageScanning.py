import os
import unittest

from checkov.runner_filter import RunnerFilter
from checkov.terraform.checks.resource.aws.ECRImageScanning import check
from checkov.common.models.enums import CheckResult
from checkov.terraform.runner import Runner


class TestECRImageScanning(unittest.TestCase):

    def test_failure(self):
        resource_conf = {'name': ['bar'], 'image_tag_mutability': ['MUTABLE']}

        scan_result = check.scan_resource_conf(conf=resource_conf)
        self.assertEqual(CheckResult.FAILED, scan_result)

    def test_success(self):
        resource_conf = {'name': ['bar'], 'image_tag_mutability': ['MUTABLE'],
                         'image_scanning_configuration': [{'scan_on_push': [True]}]}
        scan_result = check.scan_resource_conf(conf=resource_conf)
        self.assertEqual(CheckResult.PASSED, scan_result)

    def test_registry_scanning_configuration(self):
        runner = Runner()
        current_dir = os.path.dirname(os.path.realpath(__file__))

        test_files_dir = current_dir + "/example_ECRImageScanning"
        report = runner.run(root_folder=test_files_dir, runner_filter=RunnerFilter(checks=[check.id]))
        summary = report.get_summary()

        passing_resources = {
            "aws_ecr_repository.prefix",
            "aws_ecr_repository.suffix",
            "aws_ecr_repository.substring",
            "aws_ecr_repository.repository_level",
        }
        failing_resources = {
            "aws_ecr_repository.no_match",
            "aws_ecr_repository.prefix_not_anchored",
            "aws_ecr_repository.manual",
        }

        passed_check_resources = set([c.resource for c in report.passed_checks])
        failed_check_resources = set([c.resource for c in report.failed_checks])

        self.assertEqual(summary["passed"], len(passing_resources))
        self.assertEqual(summary["failed"], len(failing_resources))
        self.assertEqual(summary["skipped"], 0)
        self.assertEqual(summary["parsing_errors"], 0)

        self.assertEqual(passing_resources, passed_check_resources)
        self.assertEqual(failing_resources, failed_check_resources)


if __name__ == '__main__':
    unittest.main()
