import unittest
from pathlib import Path

from checkov.terraform.checks.resource.azure.StaticWebAppPublicAccessDisabled import check
from checkov.terraform.runner import Runner


class TestStaticWebAppPublicAccessDisabled(unittest.TestCase):
    def test_summary(self) -> None:
        test_files_dir = Path(__file__).parent / "example_StaticWebAppPublicAccessDisabled"

        report = Runner().run(root_folder=str(test_files_dir), external_checks_dir=None)
        summary = report.get_summary()

        passing_resources = {
            record.resource for record in report.passed_checks if record.check_id == check.id
        }
        failing_resources = {
            record.resource for record in report.failed_checks if record.check_id == check.id
        }

        self.assertEqual(summary["parsing_errors"], 0)
        self.assertEqual(passing_resources, {"azurerm_static_web_app.pass"})
        self.assertEqual(
            failing_resources,
            {"azurerm_static_web_app.fail", "azurerm_static_web_app.fail_default"},
        )


if __name__ == "__main__":
    unittest.main()
