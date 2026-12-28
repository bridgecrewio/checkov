import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.terraform.checks.resource.azure.SynapseWorkspacePublicNetworkAccessDisabled import check
from checkov.terraform.runner import Runner


class TestSynapseWorkspacePublicNetworkAccessDisabled(unittest.TestCase):
    def test_summary(self) -> None:
        test_files_dir = Path(__file__).parent / "example_SynapseWorkspacePublicNetworkAccessDisabled"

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
        self.assertEqual(passing_resources, {"azurerm_synapse_workspace.pass"})
        self.assertEqual(
            failing_resources,
            {
                "azurerm_synapse_workspace.fail",
                "azurerm_synapse_workspace.fail_default",
            },
        )


if __name__ == "__main__":
    unittest.main()
