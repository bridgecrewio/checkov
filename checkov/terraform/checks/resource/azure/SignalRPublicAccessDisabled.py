from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck


class SignalRPublicAccessDisabled(BaseResourceCheck):
    def __init__(self) -> None:
        name = "Ensure Azure SignalR Service disables public network access"
        id = "CKV_AZURE_280"
        supported_resources = ("azurerm_signalr_service",)
        categories = (CheckCategories.NETWORKING,)
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def scan_resource_conf(self, conf: dict) -> CheckResult:
        # public_network_access_enabled defaults to true in the azurerm provider,
        # so an omitted argument leaves the service reachable from public networks.
        public_access = conf.get("public_network_access_enabled")
        if public_access and isinstance(public_access, list):
            if public_access[0] is False:
                return CheckResult.PASSED
        return CheckResult.FAILED

    def get_evaluated_keys(self) -> list[str]:
        return ["public_network_access_enabled"]


check = SignalRPublicAccessDisabled()
