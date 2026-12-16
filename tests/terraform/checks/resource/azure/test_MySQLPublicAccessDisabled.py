import tempfile
import unittest
from pathlib import Path

import hcl2

from checkov.common.models.enums import CheckResult
from checkov.runner_filter import RunnerFilter
from checkov.terraform.checks.resource.azure.MySQLPublicAccessDisabled import check
from checkov.terraform.runner import Runner


class TestMySQLPublicAccessDisabled(unittest.TestCase):

    def test_failure(self):
        hcl_res = hcl2.loads("""
            resource "azurerm_mysql_server" "examplea" {
  name                = var.mysqlserver_name
  location            = var.resource_group.location
  resource_group_name = var.resource_group.name

  administrator_login          = var.admin_name
  administrator_login_password = var.password
  sku_name = var.sku_name
  storage_mb = var.storage_mb
  version    = var.server_version

  auto_grow_enabled            = true
  backup_retention_days        = 7
  geo_redundant_backup_enabled = false
  infrastructure_encryption_enabled = false
    public_network_access_enabled = true
}
                """)
        resource_conf = hcl_res['resource'][0]['azurerm_mysql_server']['examplea']
        scan_result = check.scan_entity_conf(conf=resource_conf, entity_type="azurerm_mysql_server")
        self.assertEqual(CheckResult.FAILED, scan_result)

    def test_missing_failure(self):
        hcl_res = hcl2.loads("""
            resource "azurerm_mysql_server" "examplea" {
  name                = var.mysqlserver_name
  location            = var.resource_group.location
  resource_group_name = var.resource_group.name

  administrator_login          = var.admin_name
  administrator_login_password = var.password
  sku_name = var.sku_name
  storage_mb = var.storage_mb
  version    = var.server_version

  auto_grow_enabled            = true
  backup_retention_days        = 7
  geo_redundant_backup_enabled = false
  infrastructure_encryption_enabled = false
}
                """)
        resource_conf = hcl_res['resource'][0]['azurerm_mysql_server']['examplea']
        scan_result = check.scan_entity_conf(conf=resource_conf, entity_type="azurerm_mysql_server")
        self.assertEqual(CheckResult.FAILED, scan_result)

    def test_success(self):
        hcl_res = hcl2.loads("""
resource "azurerm_mysql_server" "examplea" {
  name                = var.mysqlserver_name
  location            = var.resource_group.location
  resource_group_name = var.resource_group.name

  administrator_login          = var.admin_name
  administrator_login_password = var.password
  sku_name = var.sku_name
  storage_mb = var.storage_mb
  version    = var.server_version

  auto_grow_enabled            = true
  backup_retention_days        = 7
  geo_redundant_backup_enabled = false
  infrastructure_encryption_enabled = false
  public_network_access_enabled = false
}
                """)
        resource_conf = hcl_res['resource'][0]['azurerm_mysql_server']['examplea']
        scan_result = check.scan_entity_conf(conf=resource_conf, entity_type="azurerm_mysql_server")
        self.assertEqual(CheckResult.PASSED, scan_result)

    def test_flexible_server_failure(self):
        hcl_res = hcl2.loads("""
            resource "azurerm_mysql_flexible_server" "examplea" {
  name                = var.mysqlserver_name
  location            = var.resource_group.location
  resource_group_name = var.resource_group.name

  administrator_login          = var.admin_name
  administrator_password       = var.password
  sku_name = var.sku_name
  version  = var.server_version

  public_network_access = "Enabled"
}
                """)
        resource_conf = hcl_res['resource'][0]['azurerm_mysql_flexible_server']['examplea']
        self.assertIn("azurerm_mysql_flexible_server", check.supported_resources)
        scan_result = check.scan_entity_conf(conf=resource_conf, entity_type="azurerm_mysql_flexible_server")
        self.assertEqual(CheckResult.FAILED, scan_result)

    def test_flexible_server_missing_failure(self):
        hcl_res = hcl2.loads("""
            resource "azurerm_mysql_flexible_server" "examplea" {
  name                = var.mysqlserver_name
  location            = var.resource_group.location
  resource_group_name = var.resource_group.name

  administrator_login    = var.admin_name
  administrator_password = var.password
  sku_name = var.sku_name
  version  = var.server_version
}
                """)
        resource_conf = hcl_res['resource'][0]['azurerm_mysql_flexible_server']['examplea']
        scan_result = check.scan_entity_conf(conf=resource_conf, entity_type="azurerm_mysql_flexible_server")
        self.assertEqual(CheckResult.FAILED, scan_result)

    def test_flexible_server_unconfigurable_bool_ignored(self):
        hcl_res = hcl2.loads("""
resource "azurerm_mysql_flexible_server" "examplea" {
  name                   = var.mysqlserver_name
  location               = var.resource_group.location
  resource_group_name    = var.resource_group.name
  administrator_login    = var.admin_name
  administrator_password = var.password
  sku_name               = var.sku_name
  version                = var.server_version

  public_network_access_enabled = false
}
                """)
        resource_conf = hcl_res['resource'][0]['azurerm_mysql_flexible_server']['examplea']
        scan_result = check.scan_entity_conf(conf=resource_conf, entity_type="azurerm_mysql_flexible_server")
        self.assertEqual(CheckResult.FAILED, scan_result)

    def test_flexible_server_public_access_disabled_success(self):
        hcl_res = hcl2.loads("""
resource "azurerm_mysql_flexible_server" "examplea" {
  name                   = var.mysqlserver_name
  location               = var.resource_group.location
  resource_group_name    = var.resource_group.name
  administrator_login    = var.admin_name
  administrator_password = var.password
  sku_name               = var.sku_name
  version                = var.server_version

  public_network_access = "Disabled"
}
                """)
        resource_conf = hcl_res['resource'][0]['azurerm_mysql_flexible_server']['examplea']
        scan_result = check.scan_entity_conf(conf=resource_conf, entity_type="azurerm_mysql_flexible_server")
        self.assertEqual(CheckResult.PASSED, scan_result)

    def test_flexible_server_delegated_subnet_success(self):
        hcl_res = hcl2.loads("""
resource "azurerm_mysql_flexible_server" "examplea" {
  name                   = var.mysqlserver_name
  location               = var.resource_group.location
  resource_group_name    = var.resource_group.name
  administrator_login    = var.admin_name
  administrator_password = var.password
  sku_name               = var.sku_name
  version                = var.server_version

  delegated_subnet_id = azurerm_subnet.example.id
  private_dns_zone_id = azurerm_private_dns_zone.example.id
}
                """)
        resource_conf = hcl_res['resource'][0]['azurerm_mysql_flexible_server']['examplea']
        scan_result = check.scan_entity_conf(conf=resource_conf, entity_type="azurerm_mysql_flexible_server")
        self.assertEqual(CheckResult.PASSED, scan_result)

    def test_flexible_server_delegated_subnet_with_enabled_failure(self):
        hcl_res = hcl2.loads("""
resource "azurerm_mysql_flexible_server" "examplea" {
  name                   = var.mysqlserver_name
  location               = var.resource_group.location
  resource_group_name    = var.resource_group.name
  administrator_login    = var.admin_name
  administrator_password = var.password
  sku_name               = var.sku_name
  version                = var.server_version

  delegated_subnet_id   = azurerm_subnet.example.id
  public_network_access = "Enabled"
}
                """)
        resource_conf = hcl_res['resource'][0]['azurerm_mysql_flexible_server']['examplea']
        scan_result = check.scan_entity_conf(conf=resource_conf, entity_type="azurerm_mysql_flexible_server")
        self.assertEqual(CheckResult.FAILED, scan_result)

    def test_flexible_server_variable_unknown(self):
        hcl_res = hcl2.loads("""
resource "azurerm_mysql_flexible_server" "examplea" {
  name                   = var.mysqlserver_name
  location               = var.resource_group.location
  resource_group_name    = var.resource_group.name
  administrator_login    = var.admin_name
  administrator_password = var.password
  sku_name               = var.sku_name
  version                = var.server_version

  public_network_access = var.public_network_access
}
                """)
        resource_conf = hcl_res['resource'][0]['azurerm_mysql_flexible_server']['examplea']
        scan_result = check.scan_entity_conf(conf=resource_conf, entity_type="azurerm_mysql_flexible_server")
        self.assertEqual(CheckResult.UNKNOWN, scan_result)

    def test_runner_end_to_end(self):
        tf_code = """
resource "azurerm_mysql_server" "pass_single" {
  name                          = "single-pass"
  public_network_access_enabled = false
}

resource "azurerm_mysql_server" "fail_single" {
  name = "single-fail"
}

resource "azurerm_mysql_flexible_server" "pass_flex_disabled" {
  name                  = "flex-pass-disabled"
  public_network_access = "Disabled"
}

resource "azurerm_mysql_flexible_server" "pass_flex_vnet" {
  name                = "flex-pass-vnet"
  delegated_subnet_id = azurerm_subnet.example.id
}

resource "azurerm_mysql_flexible_server" "fail_flex_default" {
  name = "flex-fail-default"
}

resource "azurerm_mysql_flexible_server" "fail_flex_enabled" {
  name                  = "flex-fail-enabled"
  public_network_access = "Enabled"
}
"""
        with tempfile.TemporaryDirectory() as tmpdir:
            (Path(tmpdir) / "main.tf").write_text(tf_code, encoding="utf-8")
            report = Runner().run(root_folder=tmpdir, runner_filter=RunnerFilter(checks=[check.id]))

        passed = {c.resource for c in report.passed_checks}
        failed = {c.resource for c in report.failed_checks}

        self.assertEqual(
            {
                "azurerm_mysql_server.pass_single",
                "azurerm_mysql_flexible_server.pass_flex_disabled",
                "azurerm_mysql_flexible_server.pass_flex_vnet",
            },
            passed,
        )
        self.assertEqual(
            {
                "azurerm_mysql_server.fail_single",
                "azurerm_mysql_flexible_server.fail_flex_default",
                "azurerm_mysql_flexible_server.fail_flex_enabled",
            },
            failed,
        )


if __name__ == '__main__':
    unittest.main()
