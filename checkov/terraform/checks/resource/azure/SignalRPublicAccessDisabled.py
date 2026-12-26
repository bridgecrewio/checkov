from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.base_resource_value_check import BaseResourceValueCheck


class SignalRPublicAccessDisabled(BaseResourceValueCheck):
    def __init__(self) -> None:
        name = "Ensure Azure SignalR Service disables public network access"
        id = "CKV_AZURE_280"
        supported_resources = ("azurerm_signalr_service",)
        categories = (CheckCategories.NETWORKING,)
        # The AzureRM provider enables public network access by default.
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources,
                         missing_block_result=CheckResult.FAILED)

    def get_inspected_key(self) -> str:
        return "public_network_access_enabled"

    def get_expected_value(self) -> bool:
        return False


check = SignalRPublicAccessDisabled()
