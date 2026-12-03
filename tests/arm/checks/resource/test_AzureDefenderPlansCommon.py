import importlib
import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.arm.runner import Runner

# check module -> (resources that must pass, resources that must fail); resources not listed are not evaluated
EXPECTED = {
    "AzureDefenderOnContainers": (
        {"Microsoft.Security/pricings.Containers", "Microsoft.Security/pricings.CosmosDbs", "Microsoft.Security/pricings.KeyVaults", "Microsoft.Security/pricings.OpenSourceRelationalDatabases", "Microsoft.Security/pricings.SqlServerVirtualMachines", "Microsoft.Security/pricings.SqlServers"},
        set(),
    ),
    "AzureDefenderOnCosmosDb": (
        {"Microsoft.Security/pricings.Containers", "Microsoft.Security/pricings.KeyVaults", "Microsoft.Security/pricings.OpenSourceRelationalDatabases", "Microsoft.Security/pricings.SqlServerVirtualMachines", "Microsoft.Security/pricings.SqlServers"},
        {"Microsoft.Security/pricings.CosmosDbs"},
    ),
    "AzureDefenderOnDatabases": (
        {"Microsoft.Security/pricings.Containers", "Microsoft.Security/pricings.KeyVaults", "Microsoft.Security/pricings.SqlServers"},
        {"Microsoft.Security/pricings.CosmosDbs", "Microsoft.Security/pricings.OpenSourceRelationalDatabases", "Microsoft.Security/pricings.SqlServerVirtualMachines"},
    ),
    "AzureDefenderOnOpenSourceRelationalDatabases": (
        {"Microsoft.Security/pricings.Containers", "Microsoft.Security/pricings.CosmosDbs", "Microsoft.Security/pricings.KeyVaults", "Microsoft.Security/pricings.SqlServerVirtualMachines", "Microsoft.Security/pricings.SqlServers"},
        {"Microsoft.Security/pricings.OpenSourceRelationalDatabases"},
    ),
}


class TestAzureDefenderPlansCommon(unittest.TestCase):
    def test(self):
        test_files_dir = Path(__file__).parent / "example_AzureDefenderPlansCommon"

        for module_name, (passing_resources, failing_resources) in EXPECTED.items():
            with self.subTest(check=module_name):
                # given
                check = importlib.import_module(f"checkov.arm.checks.resource.{module_name}").check

                # when
                report = Runner().run(root_folder=str(test_files_dir), runner_filter=RunnerFilter(checks=[check.id]))

                # then
                summary = report.get_summary()
                self.assertEqual(summary["skipped"], 0)
                self.assertEqual(summary["parsing_errors"], 0)
                self.assertEqual(set(passing_resources), {c.resource for c in report.passed_checks})
                self.assertEqual(set(failing_resources), {c.resource for c in report.failed_checks})


if __name__ == "__main__":
    unittest.main()
