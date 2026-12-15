from __future__ import annotations

from typing import Any

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck


class AzureDefenderOnDns(BaseResourceCheck):
    def __init__(self) -> None:
        # Defender for DNS is included in Defender for Servers Plan 2; the standalone Dns plan is deprecated
        name = "Ensure that Microsoft Defender for Cloud is set to On for DNS"
        id = "CKV_AZURE_278"
        supported_resources = ("azurerm_security_center_subscription_pricing",)
        categories = (CheckCategories.GENERAL_SECURITY,)
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def scan_resource_conf(self, conf: dict[str, list[Any]]) -> CheckResult:
        resource_type = conf.get("resource_type", [None])[0]
        tier = conf.get("tier", [None])[0]
        if resource_type == "VirtualMachines":
            return CheckResult.PASSED if tier == "Standard" and conf.get("subplan", [None])[0] == "P2" else CheckResult.FAILED
        if resource_type == "Dns":
            return CheckResult.PASSED if tier == "Standard" else CheckResult.FAILED
        return CheckResult.PASSED

    def get_evaluated_keys(self) -> list[str]:
        return ["resource_type", "tier", "subplan"]


check = AzureDefenderOnDns()
