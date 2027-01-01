import os
import unittest

from checkov.kubernetes.checks.resource.k8s.RootContainers import check
from checkov.kubernetes.runner import Runner
from checkov.runner_filter import RunnerFilter

class TestRootContainersOverrides(unittest.TestCase):

    def test_summary(self):
        runner = Runner()
        current_dir = os.path.dirname(os.path.realpath(__file__))

        test_files_dir = os.path.join(current_dir, "example_RootContainersOverrides")
        report = runner.run(root_folder=test_files_dir, runner_filter=RunnerFilter(checks=[check.id]))
        summary = report.get_summary()

        self.assertEqual(summary['passed'], 3)
        self.assertEqual(summary['failed'], 4)
        self.assertEqual(summary['skipped'], 0)
        self.assertEqual(summary['parsing_errors'], 0)

        failed_resources = {failed.resource for failed in report.failed_checks}
        self.assertEqual(
            failed_resources,
            {
                "Pod.default.container-uid-zero",
                "Pod.default.container-nonroot-true-uid-zero",
                "Pod.default.container-nonroot-false",
                "Pod.default.container-nonroot-true-uid-zero-no-pod-sc",
            },
        )
        passed_resources = {passed.resource for passed in report.passed_checks}
        self.assertEqual(
            passed_resources,
            {
                "Pod.default.container-uid-nonzero",
                "Pod.default.pod-nonroot-inherited",
                "Pod.default.container-nonroot-true-uid-nonzero-no-pod-sc",
            },
        )

if __name__ == '__main__':
    unittest.main()
