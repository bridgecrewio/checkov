from __future__ import annotations

from typing import Any

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck


class AzureDefenderFileIntegrityMonitoring(BaseResourceCheck):
    def __init__(self) -> None:
        name = "Ensure that Microsoft Defender for Cloud File Integrity Monitoring is enabled"
        id = "CKV_AZURE_277"
        supported_resources = ("azurerm_security_center_subscription_pricing",)
        categories = (CheckCategories.GENERAL_SECURITY,)
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def scan_resource_conf(self, conf: dict[str, list[Any]]) -> CheckResult:
        if conf.get("resource_type", [None])[0] != "VirtualMachines":
            return CheckResult.PASSED
        if conf.get("tier", [None])[0] != "Standard":
            return CheckResult.FAILED
        for extension in conf.get("extension") or []:
            if isinstance(extension, dict) and extension.get("name", [None])[0] == "FileIntegrityMonitoring":
                return CheckResult.PASSED
        return CheckResult.FAILED

    def get_evaluated_keys(self) -> list[str]:
        return ["resource_type", "tier", "extension"]


check = AzureDefenderFileIntegrityMonitoring()
