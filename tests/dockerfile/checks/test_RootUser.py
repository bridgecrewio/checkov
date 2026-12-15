import os
import unittest

from checkov.dockerfile.checks.RootUser import check
from checkov.dockerfile.runner import Runner
from checkov.runner_filter import RunnerFilter


class TestRootUser(unittest.TestCase):
    def test(self):
        runner = Runner()
        current_dir = os.path.dirname(os.path.realpath(__file__))

        test_files_dir = current_dir + "/example_RootUser"
        report = runner.run(root_folder=test_files_dir, runner_filter=RunnerFilter(checks=[check.id]))
        summary = report.get_summary()

        passing_resources = {
            "/success/Dockerfile.USER",
            "/success_nonroot_group/Dockerfile.USER",
        }
        failing_resources = {
            "/failure/Dockerfile.USER",
            "/failure_uid/Dockerfile.USER",
            "/failure_root_group/Dockerfile.USER",
        }

        passed_check_resources = set([c.resource for c in report.passed_checks])
        failed_check_resources = set([c.resource for c in report.failed_checks])

        self.assertEqual(summary["passed"], 2)
        self.assertEqual(summary["failed"], 3)
        self.assertEqual(summary["skipped"], 0)
        self.assertEqual(summary["parsing_errors"], 0)

        self.assertEqual(passing_resources, passed_check_resources)
        self.assertEqual(failing_resources, failed_check_resources)


if __name__ == "__main__":
    unittest.main()
