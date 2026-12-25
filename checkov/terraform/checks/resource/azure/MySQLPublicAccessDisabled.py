from typing import Any, Dict, List

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.base_resource_value_check import BaseResourceValueCheck
from checkov.terraform.graph_builder.utils import get_referenced_vertices_in_value


class MySQLPublicAccessDisabled(BaseResourceValueCheck):
    def __init__(self) -> None:
        name = "Ensure 'public network access enabled' is set to 'False' for mySQL servers"
        id = "CKV_AZURE_53"
        supported_resources = ("azurerm_mysql_server", "azurerm_mysql_flexible_server")
        categories = (CheckCategories.NETWORKING,)
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def scan_resource_conf(self, conf: Dict[str, List[Any]]) -> CheckResult:
        if self.entity_type == "azurerm_mysql_flexible_server":
            # On azurerm_mysql_flexible_server, `public_network_access_enabled` is a computed-only
            # attribute and cannot be configured in HCL. Public access is controlled via
            # `public_network_access` ("Enabled"/"Disabled") or implicitly disabled by VNet
            # integration (`delegated_subnet_id`).
            public_network_access: Any = conf.get("public_network_access")
            if isinstance(public_network_access, list) and len(public_network_access) == 1:
                public_network_access = public_network_access[0]

            if public_network_access is not None and public_network_access != []:
                if isinstance(public_network_access, str) and public_network_access.lower() == "disabled":
                    return CheckResult.PASSED
                if self._is_variable_dependant(public_network_access) or get_referenced_vertices_in_value(
                    value=public_network_access, aliases={}, resources_types=[]
                ):
                    return CheckResult.UNKNOWN
                return CheckResult.FAILED

            delegated_subnet_id: Any = conf.get("delegated_subnet_id")
            if isinstance(delegated_subnet_id, list) and len(delegated_subnet_id) == 1:
                delegated_subnet_id = delegated_subnet_id[0]
            if delegated_subnet_id is not None and delegated_subnet_id != "" and delegated_subnet_id != []:
                return CheckResult.PASSED

            return CheckResult.FAILED

        return super().scan_resource_conf(conf)

    def get_inspected_key(self) -> str:
        if self.entity_type == "azurerm_mysql_flexible_server":
            return "public_network_access"
        return "public_network_access_enabled"

    def get_evaluated_keys(self) -> List[str]:
        if self.entity_type == "azurerm_mysql_flexible_server":
            return ["public_network_access", "delegated_subnet_id"]
        return [self.get_inspected_key()]

    def get_expected_value(self) -> Any:
        """
        Returns the default expected value, governed by provider best practices
        """
        if self.entity_type == "azurerm_mysql_flexible_server":
            return "Disabled"
        return False


check = MySQLPublicAccessDisabled()
