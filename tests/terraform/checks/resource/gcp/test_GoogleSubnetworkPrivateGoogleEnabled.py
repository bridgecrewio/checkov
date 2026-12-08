import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.terraform.checks.resource.gcp.GoogleSubnetworkPrivateGoogleEnabled import check
from checkov.terraform.runner import Runner


class TestGoogleSubnetworkPrivateGoogleEnabled(unittest.TestCase):
    def test(self):
        # given
        test_files_dir = Path(__file__).parent / "example_GoogleSubnetworkPrivateGoogleEnabled"

        # when
        report = Runner().run(root_folder=str(test_files_dir), runner_filter=RunnerFilter(checks=[check.id]))

        # then
        summary = report.get_summary()

        passing_resources = {
            "google_compute_subnetwork.pass",
            "google_compute_subnetwork.pass2",
            "google_compute_subnetwork.pass3",
            'google_compute_subnetwork.for_each_pass["PRIVATE"]',
            'google_compute_subnetwork.for_each_pass["PRIVATE_RFC_1918"]',
        }

        failing_resources = {
            "google_compute_subnetwork.fail",
            "google_compute_subnetwork.fail2",
            "google_compute_subnetwork.fail3",
            "google_compute_subnetwork.fail4",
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
        self.assertEqual(summary["resource_count"], 32)  # 16 unknown, 1 network

        self.assertEqual(passing_resources, passed_check_resources)
        self.assertEqual(failing_resources, failed_check_resources)


if __name__ == "__main__":
    unittest.main()
