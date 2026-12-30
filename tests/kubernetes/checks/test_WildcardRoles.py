import os
import unittest

from checkov.common.models.enums import CheckResult
from checkov.kubernetes.checks.resource.k8s.WildcardRoles import check
from checkov.kubernetes.runner import Runner
from checkov.runner_filter import RunnerFilter


class TestWildcardRoles(unittest.TestCase):

    def test_summary(self):
        runner = Runner()
        current_dir = os.path.dirname(os.path.realpath(__file__))

        test_files_dir = current_dir + "/example_WildcardRoles"
        report = runner.run(root_folder=test_files_dir,runner_filter=RunnerFilter(checks=[check.id]))
        summary = report.get_summary()

        passing_resources = {
            'Role.test.test-should-pass-3',
            'Role.test.test-should-pass-2',
            'Role.test.test-should-pass-4',
        }
        failing_resources = {
            'Role.test.test-should-fail-1',
            'Role.test.test-should-fail-2',
            'ClusterRole.test.test-should-fail-3',
            'Role.test.test-should-fail-4',
            'ClusterRole.default.test-should-fail-5',
            'Role.test.test-should-fail-6',
            'ClusterRole.default.test-should-fail-7',
        }

        self.assertEqual(summary['passed'], 3)
        self.assertEqual(summary['failed'], 7)
        self.assertEqual(summary['skipped'], 0)
        self.assertEqual(summary['parsing_errors'], 0)

        passed_check_resources = set([c.resource for c in report.passed_checks])
        failed_check_resources = set([c.resource for c in report.failed_checks])

        self.assertEqual(passing_resources, passed_check_resources)
        self.assertEqual(failing_resources, failed_check_resources)

    def test_scan_spec_conf_handles_malformed_and_null_rules(self):
        conf = {
            "kind": "ClusterRole",
            "rules": [
                None,
                {"apiGroups": None, "resources": ["pods"], "verbs": ["get"]},
                {"apiGroups": ["apps"], "resources": "deployments", "verbs": [None, 123, "list"]},
                {"apiGroups": ["*"], "resources": ["secrets"], "verbs": ["get"]},
            ],
        }
        self.assertEqual(check.scan_spec_conf(conf), CheckResult.FAILED)

        safe_conf = {
            "kind": "ClusterRole",
            "rules": [
                None,
                {"apiGroups": None, "resources": None, "verbs": None},
                {"apiGroups": [""], "resources": ["configmaps"], "verbs": ["get"]},
            ],
        }
        self.assertEqual(check.scan_spec_conf(safe_conf), CheckResult.PASSED)


if __name__ == '__main__':
    unittest.main()
