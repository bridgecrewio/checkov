import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.terraform.checks.resource.azure.EventHubNamespacePublicNetworkAccessDisabled import check
from checkov.terraform.runner import Runner


class TestEventHubNamespacePublicNetworkAccessDisabled(unittest.TestCase):
    def test_summary(self) -> None:
        test_files_dir = Path(__file__).parent / "example_EventHubNamespacePublicNetworkAccessDisabled"

        report = Runner().run(
            root_folder=str(test_files_dir),
            runner_filter=RunnerFilter(checks=[check.id]),
        )
        summary = report.get_summary()

        passing_resources = {
            record.resource
            for record in report.passed_checks
            if record.check_id == check.id
        }
        failing_resources = {
            record.resource
            for record in report.failed_checks
            if record.check_id == check.id
        }

        self.assertEqual(summary["parsing_errors"], 0)
        self.assertEqual(passing_resources, {"azurerm_eventhub_namespace.pass"})
        self.assertEqual(
            failing_resources,
            {
                "azurerm_eventhub_namespace.fail",
                "azurerm_eventhub_namespace.fail_default",
            },
        )


if __name__ == "__main__":
    unittest.main()
