import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.terraform.checks.resource.aws.CodebuildHasLogs import check
from checkov.terraform.runner import Runner


class TestCodebuildHasLogs(unittest.TestCase):
    def test(self):
        # given
        test_files_dir = Path(__file__).parent / "example_CodebuildHasLogs"

        # when
        report = Runner().run(root_folder=str(test_files_dir), runner_filter=RunnerFilter(checks=[check.id]))

        # then
        summary = report.get_summary()

        passing_resources = {
            "aws_codebuild_project.pass",
            "aws_codebuild_project.pass_cloudwatch_default_status",
            "aws_codebuild_project.pass_only_s3",
            "aws_codebuild_project.pass_unknown_status",
        }
        failing_resources = {
            "aws_codebuild_project.fail",
            "aws_codebuild_project.fail_cloudwatch_disabled",
            "aws_codebuild_project.fail_both_disabled",
            "aws_codebuild_project.fail_s3_default_status",
        }

        passed_check_resources = {c.resource for c in report.passed_checks}
        failed_check_resources = {c.resource for c in report.failed_checks}

        self.assertEqual(summary["passed"], len(passing_resources))
        self.assertEqual(summary["failed"], len(failing_resources))
        self.assertEqual(summary["parsing_errors"], 0)
        self.assertEqual(summary["resource_count"], 8)

        self.assertEqual(passing_resources, passed_check_resources)
        self.assertEqual(failing_resources, failed_check_resources)


if __name__ == "__main__":
    unittest.main()
