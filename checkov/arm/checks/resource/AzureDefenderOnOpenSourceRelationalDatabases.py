from __future__ import annotations

from typing import Any

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.arm.base_resource_check import BaseResourceCheck

PRICING_NAMES = ('OpenSourceRelationalDatabases',)


class AzureDefenderOnOpenSourceRelationalDatabases(BaseResourceCheck):
    def __init__(self) -> None:
        name = "Ensure that Microsoft Defender for Cloud is set to On for Open-Source Relational Databases"
        id = "CKV_AZURE_274"
        supported_resources = ("Microsoft.Security/pricings",)
        categories = (CheckCategories.GENERAL_SECURITY,)
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def scan_resource_conf(self, conf: dict[str, Any]) -> CheckResult:
        if conf.get("name") not in PRICING_NAMES:
            return CheckResult.PASSED
        properties = conf.get("properties")
        tier = properties.get("pricingTier") if isinstance(properties, dict) else None
        return CheckResult.PASSED if str(tier).lower() == "standard" else CheckResult.FAILED

    def get_evaluated_keys(self) -> list[str]:
        return ["name", "properties/pricingTier"]


check = AzureDefenderOnOpenSourceRelationalDatabases()
