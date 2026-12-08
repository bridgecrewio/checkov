from __future__ import annotations

from typing import Any

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck

# Protocols older than TLS 1.2, as named in the `security` block.
# azurerm 3.x uses `enable_<side>_<protocol>`, azurerm 4.x renamed them to `<side>_<protocol>_enabled`.
LEGACY_PROTOCOL_FLAGS = (
    "enable_backend_ssl30",
    "enable_backend_tls10",
    "enable_backend_tls11",
    "enable_frontend_ssl30",
    "enable_frontend_tls10",
    "enable_frontend_tls11",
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
        if not security or not isinstance(security[0], dict):
            return CheckResult.PASSED

        for flag in LEGACY_PROTOCOL_FLAGS:
            value = security[0].get(flag)
            if value and value[0] in (True, "true"):
                self.evaluated_keys = [f"security/[0]/{flag}"]
                return CheckResult.FAILED
        return CheckResult.PASSED


check = APIManagementMinTLS12()
