from typing import Any

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.base_resource_value_check import BaseResourceValueCheck


class StorageAccountsTransportEncryption(BaseResourceValueCheck):
    def __init__(self) -> None:
        name = "Ensure that 'enable_https_traffic_only' is enabled"
        id = "CKV_AZURE_3"
        supported_resources = ("azurerm_storage_account",)
        categories = (CheckCategories.ENCRYPTION,)
        super().__init__(
            name=name,
            id=id,
            categories=categories,
            supported_resources=supported_resources,
            missing_block_result=CheckResult.PASSED,
        )

    def scan_resource_conf(self, conf: dict[str, list[Any]]) -> CheckResult:
        if "https_traffic_only_enabled" in conf:
            conf = {**conf, self.get_inspected_key(): conf["https_traffic_only_enabled"]}
        return super().scan_resource_conf(conf)

    def get_inspected_key(self) -> str:
        return "enable_https_traffic_only"

    def get_evaluated_keys(self) -> list[str]:
        return ["https_traffic_only_enabled", "enable_https_traffic_only"]


check = StorageAccountsTransportEncryption()
