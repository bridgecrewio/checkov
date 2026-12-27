import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.terraform.checks.resource.gcp.GoogleSubnetworkLoggingEnabled import check
from checkov.terraform.runner import Runner


class TestGoogleSubnetworkLoggingEnabled(unittest.TestCase):
    def test(self):
        # given
        test_files_dir = Path(__file__).parent / "example_GoogleSubnetworkLoggingEnabled"

        # when
        report = Runner().run(root_folder=str(test_files_dir), runner_filter=RunnerFilter(checks=[check.id]))

        # then
        summary = report.get_summary()

        passing_resources = {
            "google_compute_subnetwork.enabled",
            "google_compute_subnetwork.enabled_private",
            "google_compute_subnetwork.enabled_private_rfc_1918",
            'google_compute_subnetwork.for_each_pass["PRIVATE"]',
            'google_compute_subnetwork.for_each_pass["PRIVATE_RFC_1918"]',
        }

        failing_resources = {
            "google_compute_subnetwork.default",
            "google_compute_subnetwork.private_no_logs",
            "google_compute_subnetwork.null_purpose_no_logs",
            'google_compute_subnetwork.for_each_fail["PRIVATE"]',
            'google_compute_subnetwork.for_each_fail["PRIVATE_RFC_1918"]',
            'google_compute_subnetwork.for_each_lookup["no_key"]',
            'google_compute_subnetwork.for_each_lookup["null_key"]',
            'google_compute_subnetwork.for_each_typed["unset"]',
            "google_compute_subnetwork.unresolved_purpose",
        }

        passed_check_resources = {c.resource for c in report.passed_checks}
        failed_check_resources = {c.resource for c in report.failed_checks}

        self.assertEqual(summary["passed"], len(passing_resources))
        self.assertEqual(summary["failed"], len(failing_resources))
        self.assertEqual(summary["skipped"], 0)
        self.assertEqual(summary["parsing_errors"], 0)
        self.assertEqual(summary["resource_count"], 30)  # 16 unknown

        self.assertEqual(passing_resources, passed_check_resources)
        self.assertEqual(failing_resources, failed_check_resources)


if __name__ == "__main__":
    unittest.main()
