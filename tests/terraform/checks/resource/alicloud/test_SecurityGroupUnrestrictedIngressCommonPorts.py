import importlib
import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.terraform.runner import Runner

RESOURCES = (
    "fail_1521",
    "fail_20",
    "fail_23",
    "fail_5900",
    "fail_5500",
    "fail_80",
    "fail_3306",
    "fail_21",
    "fail_25",
    "fail_5432",
    "fail_1434",
    "fail_1433",
    "fail_53",
    "fail_all_ports",
    "fail_low_ports_no_cidr",
    "pass_restricted_source",
    "pass_unlisted_port",
)

# port -> resources that must fail the check for that port; every other resource must pass
EXPECTED_FAILURES = {
    1521: {"fail_all_ports", "fail_1521"},
    20: {"fail_all_ports", "fail_20", "fail_low_ports_no_cidr"},
    23: {"fail_all_ports", "fail_23", "fail_low_ports_no_cidr"},
    5900: {"fail_all_ports", "fail_5900"},
    5500: {"fail_all_ports", "fail_5500"},
    80: {"fail_all_ports", "fail_80", "fail_low_ports_no_cidr"},
    3306: {"fail_all_ports", "fail_3306"},
    21: {"fail_all_ports", "fail_21", "fail_low_ports_no_cidr"},
    25: {"fail_all_ports", "fail_25", "fail_low_ports_no_cidr"},
    5432: {"fail_all_ports", "fail_5432"},
    1434: {"fail_all_ports", "fail_1434"},
    1433: {"fail_all_ports", "fail_1433"},
    53: {"fail_all_ports", "fail_53", "fail_low_ports_no_cidr"},
}


class TestSecurityGroupUnrestrictedIngressCommonPorts(unittest.TestCase):
    def test(self):
        test_files_dir = Path(__file__).parent / "example_SecurityGroupUnrestrictedIngressCommonPorts"
        all_resources = {f"alicloud_security_group_rule.{name}" for name in RESOURCES}

        for port, failing_names in EXPECTED_FAILURES.items():
            with self.subTest(port=port):
                # given
                check = importlib.import_module(f"checkov.terraform.checks.resource.alicloud.SecurityGroupUnrestrictedIngress{port}").check
                failing_resources = {f"alicloud_security_group_rule.{name}" for name in failing_names}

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
