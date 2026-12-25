import importlib
import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.terraform.runner import Runner

RESOURCES = (
    "fail_53",
    "fail_445",
    "fail_27017",
    "fail_139",
    "fail_1521",
    "fail_110",
    "fail_5432",
    "fail_25",
    "fail_23",
    "fail_all_ports_range",
    "fail_low_ports_range",
    "pass_restricted_source",
    "pass_unlisted_port",
)

# port -> resources that must fail the check for that port; every other resource must pass
EXPECTED_FAILURES = {
    53: {"fail_all_ports_range", "fail_53", "fail_low_ports_range"},
    445: {"fail_all_ports_range", "fail_445", "fail_low_ports_range"},
    27017: {"fail_all_ports_range", "fail_27017"},
    139: {"fail_all_ports_range", "fail_139", "fail_low_ports_range"},
    1521: {"fail_all_ports_range", "fail_1521"},
    110: {"fail_all_ports_range", "fail_110", "fail_low_ports_range"},
    5432: {"fail_all_ports_range", "fail_5432"},
    25: {"fail_all_ports_range", "fail_25", "fail_low_ports_range"},
    23: {"fail_all_ports_range", "fail_23", "fail_low_ports_range"},
}


class TestGoogleComputeFirewallUnrestrictedIngressCommonPorts(unittest.TestCase):
    def test(self):
        test_files_dir = Path(__file__).parent / "example_GoogleComputeFirewallUnrestrictedIngressCommonPorts"
        all_resources = {f"google_compute_firewall.{name}" for name in RESOURCES}

        for port, failing_names in EXPECTED_FAILURES.items():
            with self.subTest(port=port):
                # given
                check = importlib.import_module(f"checkov.terraform.checks.resource.gcp.GoogleComputeFirewallUnrestrictedIngress{port}").check
                failing_resources = {f"google_compute_firewall.{name}" for name in failing_names}

                # when
                report = Runner().run(root_folder=str(test_files_dir), runner_filter=RunnerFilter(checks=[check.id]))

                # then
                summary = report.get_summary()
                self.assertEqual(summary["skipped"], 0)
                self.assertEqual(summary["parsing_errors"], 0)
                self.assertEqual(failing_resources, {c.resource for c in report.failed_checks})
                self.assertEqual(all_resources - failing_resources, {c.resource for c in report.passed_checks})


if __name__ == "__main__":
    unittest.main()
