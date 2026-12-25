import importlib
import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.terraform.runner import Runner

# check module -> (resources that must pass, resources that must fail); resources not listed are not evaluated
EXPECTED = {
    "AzureDefenderOnContainers": (
        {"azurerm_security_center_subscription_pricing.containers_standard_no_va", "azurerm_security_center_subscription_pricing.containers_standard_with_va", "azurerm_security_center_subscription_pricing.cosmos_free", "azurerm_security_center_subscription_pricing.cosmos_standard", "azurerm_security_center_subscription_pricing.dns_free", "azurerm_security_center_subscription_pricing.dns_standard", "azurerm_security_center_subscription_pricing.key_vaults_free", "azurerm_security_center_subscription_pricing.oss_db_free", "azurerm_security_center_subscription_pricing.oss_db_standard", "azurerm_security_center_subscription_pricing.sql_servers_free", "azurerm_security_center_subscription_pricing.sql_vms_standard", "azurerm_security_center_subscription_pricing.vms_free", "azurerm_security_center_subscription_pricing.vms_p1_no_extensions", "azurerm_security_center_subscription_pricing.vms_p2_all_extensions"},
        {"azurerm_security_center_subscription_pricing.containers_free"},
    ),
    "AzureDefenderOnCosmosDb": (
        {"azurerm_security_center_subscription_pricing.containers_free", "azurerm_security_center_subscription_pricing.containers_standard_no_va", "azurerm_security_center_subscription_pricing.containers_standard_with_va", "azurerm_security_center_subscription_pricing.cosmos_standard", "azurerm_security_center_subscription_pricing.dns_free", "azurerm_security_center_subscription_pricing.dns_standard", "azurerm_security_center_subscription_pricing.key_vaults_free", "azurerm_security_center_subscription_pricing.oss_db_free", "azurerm_security_center_subscription_pricing.oss_db_standard", "azurerm_security_center_subscription_pricing.sql_servers_free", "azurerm_security_center_subscription_pricing.sql_vms_standard", "azurerm_security_center_subscription_pricing.vms_free", "azurerm_security_center_subscription_pricing.vms_p1_no_extensions", "azurerm_security_center_subscription_pricing.vms_p2_all_extensions"},
        {"azurerm_security_center_subscription_pricing.cosmos_free"},
    ),
    "AzureDefenderOnDatabases": (
        {"azurerm_security_center_subscription_pricing.containers_free", "azurerm_security_center_subscription_pricing.containers_standard_no_va", "azurerm_security_center_subscription_pricing.containers_standard_with_va", "azurerm_security_center_subscription_pricing.cosmos_standard", "azurerm_security_center_subscription_pricing.dns_free", "azurerm_security_center_subscription_pricing.dns_standard", "azurerm_security_center_subscription_pricing.key_vaults_free", "azurerm_security_center_subscription_pricing.oss_db_standard", "azurerm_security_center_subscription_pricing.sql_vms_standard", "azurerm_security_center_subscription_pricing.vms_free", "azurerm_security_center_subscription_pricing.vms_p1_no_extensions", "azurerm_security_center_subscription_pricing.vms_p2_all_extensions"},
        {"azurerm_security_center_subscription_pricing.cosmos_free", "azurerm_security_center_subscription_pricing.oss_db_free", "azurerm_security_center_subscription_pricing.sql_servers_free"},
    ),
    "AzureDefenderOnOpenSourceRelationalDatabases": (
        {"azurerm_security_center_subscription_pricing.containers_free", "azurerm_security_center_subscription_pricing.containers_standard_no_va", "azurerm_security_center_subscription_pricing.containers_standard_with_va", "azurerm_security_center_subscription_pricing.cosmos_free", "azurerm_security_center_subscription_pricing.cosmos_standard", "azurerm_security_center_subscription_pricing.dns_free", "azurerm_security_center_subscription_pricing.dns_standard", "azurerm_security_center_subscription_pricing.key_vaults_free", "azurerm_security_center_subscription_pricing.oss_db_standard", "azurerm_security_center_subscription_pricing.sql_servers_free", "azurerm_security_center_subscription_pricing.sql_vms_standard", "azurerm_security_center_subscription_pricing.vms_free", "azurerm_security_center_subscription_pricing.vms_p1_no_extensions", "azurerm_security_center_subscription_pricing.vms_p2_all_extensions"},
        {"azurerm_security_center_subscription_pricing.oss_db_free"},
    ),
    "AzureDefenderContainerVulnerabilityAssessment": (
        {"azurerm_security_center_subscription_pricing.containers_standard_with_va", "azurerm_security_center_subscription_pricing.cosmos_free", "azurerm_security_center_subscription_pricing.cosmos_standard", "azurerm_security_center_subscription_pricing.dns_free", "azurerm_security_center_subscription_pricing.dns_standard", "azurerm_security_center_subscription_pricing.key_vaults_free", "azurerm_security_center_subscription_pricing.oss_db_free", "azurerm_security_center_subscription_pricing.oss_db_standard", "azurerm_security_center_subscription_pricing.sql_servers_free", "azurerm_security_center_subscription_pricing.sql_vms_standard", "azurerm_security_center_subscription_pricing.vms_free", "azurerm_security_center_subscription_pricing.vms_p1_no_extensions", "azurerm_security_center_subscription_pricing.vms_p2_all_extensions"},
        {"azurerm_security_center_subscription_pricing.containers_free", "azurerm_security_center_subscription_pricing.containers_standard_no_va"},
    ),
    "AzureDefenderAgentlessVmScanning": (
        {"azurerm_security_center_subscription_pricing.containers_free", "azurerm_security_center_subscription_pricing.containers_standard_no_va", "azurerm_security_center_subscription_pricing.containers_standard_with_va", "azurerm_security_center_subscription_pricing.cosmos_free", "azurerm_security_center_subscription_pricing.cosmos_standard", "azurerm_security_center_subscription_pricing.dns_free", "azurerm_security_center_subscription_pricing.dns_standard", "azurerm_security_center_subscription_pricing.key_vaults_free", "azurerm_security_center_subscription_pricing.oss_db_free", "azurerm_security_center_subscription_pricing.oss_db_standard", "azurerm_security_center_subscription_pricing.sql_servers_free", "azurerm_security_center_subscription_pricing.sql_vms_standard", "azurerm_security_center_subscription_pricing.vms_p2_all_extensions"},
        {"azurerm_security_center_subscription_pricing.vms_free", "azurerm_security_center_subscription_pricing.vms_p1_no_extensions"},
    ),
    "AzureDefenderFileIntegrityMonitoring": (
        {"azurerm_security_center_subscription_pricing.containers_free", "azurerm_security_center_subscription_pricing.containers_standard_no_va", "azurerm_security_center_subscription_pricing.containers_standard_with_va", "azurerm_security_center_subscription_pricing.cosmos_free", "azurerm_security_center_subscription_pricing.cosmos_standard", "azurerm_security_center_subscription_pricing.dns_free", "azurerm_security_center_subscription_pricing.dns_standard", "azurerm_security_center_subscription_pricing.key_vaults_free", "azurerm_security_center_subscription_pricing.oss_db_free", "azurerm_security_center_subscription_pricing.oss_db_standard", "azurerm_security_center_subscription_pricing.sql_servers_free", "azurerm_security_center_subscription_pricing.sql_vms_standard", "azurerm_security_center_subscription_pricing.vms_p2_all_extensions"},
        {"azurerm_security_center_subscription_pricing.vms_free", "azurerm_security_center_subscription_pricing.vms_p1_no_extensions"},
    ),
    "AzureDefenderOnDns": (
        {"azurerm_security_center_subscription_pricing.containers_free", "azurerm_security_center_subscription_pricing.containers_standard_no_va", "azurerm_security_center_subscription_pricing.containers_standard_with_va", "azurerm_security_center_subscription_pricing.cosmos_free", "azurerm_security_center_subscription_pricing.cosmos_standard", "azurerm_security_center_subscription_pricing.dns_standard", "azurerm_security_center_subscription_pricing.key_vaults_free", "azurerm_security_center_subscription_pricing.oss_db_free", "azurerm_security_center_subscription_pricing.oss_db_standard", "azurerm_security_center_subscription_pricing.sql_servers_free", "azurerm_security_center_subscription_pricing.sql_vms_standard", "azurerm_security_center_subscription_pricing.vms_p2_all_extensions"},
        {"azurerm_security_center_subscription_pricing.dns_free", "azurerm_security_center_subscription_pricing.vms_free", "azurerm_security_center_subscription_pricing.vms_p1_no_extensions"},
    ),
}


class TestAzureDefenderPlansCommon(unittest.TestCase):
    def test(self):
        test_files_dir = Path(__file__).parent / "example_AzureDefenderPlansCommon"

        for module_name, (passing_resources, failing_resources) in EXPECTED.items():
            with self.subTest(check=module_name):
                # given
                check = importlib.import_module(f"checkov.terraform.checks.resource.azure.{module_name}").check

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
