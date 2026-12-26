import unittest
from pathlib import Path

from checkov.common.models.enums import CheckResult
from checkov.terraform.checks.resource.azure.SignalRPublicAccessDisabled import check
from checkov.terraform.runner import Runner


class TestSignalRPublicAccessDisabled(unittest.TestCase):
    def test_summary(self) -> None:
        test_files_dir = Path(__file__).parent / "example_SignalRPublicAccessDisabled"
        report = Runner().run(root_folder=str(test_files_dir), external_checks_dir=None, checks=[check.id])
        summary = report.get_summary()
        passing = {record.resource for record in report.passed_checks}
        failing = {record.resource for record in report.failed_checks}
        self.assertEqual(summary["passed"], 1)
        self.assertEqual(summary["failed"], 2)
        self.assertEqual(summary["skipped"], 0)
        self.assertEqual(summary["parsing_errors"], 0)
        self.assertIn("azurerm_signalr_service.pass", passing)
        self.assertIn("azurerm_signalr_service.fail", failing)
        self.assertIn("azurerm_signalr_service.default_fail", failing)

    def test_scan_resource_conf(self) -> None:
        self.assertEqual(check.scan_resource_conf({"public_network_access_enabled": [False]}), CheckResult.PASSED)
        self.assertEqual(check.scan_resource_conf({"public_network_access_enabled": [True]}), CheckResult.FAILED)
        self.assertEqual(check.scan_resource_conf({}), CheckResult.FAILED)


if __name__ == "__main__":
    unittest.main()
