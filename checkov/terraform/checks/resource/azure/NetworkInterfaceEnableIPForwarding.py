from typing import Any

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.base_resource_value_check import BaseResourceValueCheck


class NetworkInterfaceEnableIPForwarding(BaseResourceValueCheck):
    def __init__(self) -> None:
        name = "Ensure that Network Interfaces disable IP forwarding"
        id = "CKV_AZURE_118"
        supported_resources = ['azurerm_network_interface']
        categories = [CheckCategories.NETWORKING]
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources,
                         missing_block_result=CheckResult.PASSED)

    def scan_resource_conf(self, conf: dict[str, list[Any]]) -> CheckResult:
        if "ip_forwarding_enabled" in conf:
            conf = {**conf, self.get_inspected_key(): conf["ip_forwarding_enabled"]}
        return super().scan_resource_conf(conf)

    def get_inspected_key(self) -> str:
        return 'enable_ip_forwarding'

    def get_expected_value(self) -> bool:
        return False

    def get_evaluated_keys(self) -> list[str]:
        return ['ip_forwarding_enabled', 'enable_ip_forwarding']


check = NetworkInterfaceEnableIPForwarding()
