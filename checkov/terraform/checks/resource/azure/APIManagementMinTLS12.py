from __future__ import annotations

from typing import Any

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.common.util.type_forcers import convert_str_to_bool
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck

# flags in the 'security' block that enable a protocol below TLS 1.2

# azurerm < 4.0
LEGACY_INSECURE_PROTOCOLS = (
    "enable_backend_ssl30",
    "enable_backend_tls10",
    "enable_backend_tls11",
    "enable_frontend_ssl30",
    "enable_frontend_tls10",
    "enable_frontend_tls11",
)

# azurerm >= 4.0, the same six flags renamed
INSECURE_PROTOCOLS = (
    "backend_ssl30_enabled",
    "backend_tls10_enabled",
    "backend_tls11_enabled",
    "frontend_ssl30_enabled",
    "frontend_tls10_enabled",
    "frontend_tls11_enabled",
)


class APIManagementMinTLS12(BaseResourceCheck):
    def __init__(self) -> None:
        name = "Ensure API management uses at least TLS 1.2"
        id = "CKV_AZURE_173"
        supported_resources = ("azurerm_api_management",)
        categories = (CheckCategories.ENCRYPTION,)
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def scan_resource_conf(self, conf: dict[str, list[Any]]) -> CheckResult:
        security = conf.get("security")
        if not security or not isinstance(security, list) or not isinstance(security[0], dict):
            # the block is absent, so the provider defaults apply and every insecure protocol is off
            return CheckResult.PASSED

        block: dict[str, Any] = security[0]
        for protocol in (*LEGACY_INSECURE_PROTOCOLS, *INSECURE_PROTOCOLS):
            value = block.get(protocol)
            if not value:
                continue
            if isinstance(value, list):
                value = value[0]
            if convert_str_to_bool(value) is True:
                self.evaluated_keys = [f"security/[0]/{protocol}"]
                return CheckResult.FAILED

        return CheckResult.PASSED


check = APIManagementMinTLS12()
