from typing import Any

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.base_resource_value_check import BaseResourceValueCheck


class RedisCacheEnableNonSSLPort(BaseResourceValueCheck):
    def __init__(self) -> None:
        name = "Ensure that only SSL are enabled for Cache for Redis"
        id = "CKV_AZURE_91"
        supported_resources = ['azurerm_redis_cache']
        categories = [CheckCategories.NETWORKING]
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources,
                         missing_block_result=CheckResult.PASSED)

    def scan_resource_conf(self, conf: dict[str, list[Any]]) -> CheckResult:
        if "non_ssl_port_enabled" in conf:
            conf = {**conf, self.get_inspected_key(): conf["non_ssl_port_enabled"]}
        return super().scan_resource_conf(conf)

    def get_inspected_key(self) -> str:
        return "enable_non_ssl_port"

    def get_expected_value(self) -> bool:
        return False

    def get_evaluated_keys(self) -> list[str]:
        return ["non_ssl_port_enabled", "enable_non_ssl_port"]


check = RedisCacheEnableNonSSLPort()
