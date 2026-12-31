import os
import unittest

from checkov.dockerfile.checks.UserExists import check
from checkov.dockerfile.runner import Runner
from checkov.runner_filter import RunnerFilter


class TestUserExists(unittest.TestCase):
    def test(self):
        runner = Runner()
        current_dir = os.path.dirname(os.path.realpath(__file__))

        test_files_dir = current_dir + "/example_UserExists"
        report = runner.run(root_folder=test_files_dir, runner_filter=RunnerFilter(checks=[check.id]))
        summary = report.get_summary()

        passing_resources = {
            "/success/Dockerfile.USER",
            "/success_inherited/Dockerfile.USER",
            "/success_inherited_transitive/Dockerfile.USER",
        }
        failing_resources = {
            "/failure/Dockerfile.",
            "/failure_builder_only/Dockerfile.",
            "/failure_inherits_no_user/Dockerfile.",
        }

        passed_check_resources = set([c.resource for c in report.passed_checks])
        failed_check_resources = set([c.resource for c in report.failed_checks])

        self.assertEqual(summary["passed"], 3)
        self.assertEqual(summary["failed"], 3)
        self.assertEqual(summary["skipped"], 0)
        self.assertEqual(summary["parsing_errors"], 0)

        self.assertEqual(passing_resources, passed_check_resources)
        self.assertEqual(failing_resources, failed_check_resources)


if __name__ == "__main__":
    unittest.main()
