from checkov.common.models.enums import CheckCategories
from checkov.terraform.checks.resource.base_resource_value_check import BaseResourceValueCheck


class SynapseWorkspacePublicNetworkAccessDisabled(BaseResourceValueCheck):
    def __init__(self) -> None:
        name = "Ensure 'public network access enabled' is set to 'False' for Azure Synapse Workspace"
        id = "CKV_AZURE_282"
        supported_resources = ("azurerm_synapse_workspace",)
        categories = (CheckCategories.NETWORKING,)
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def get_inspected_key(self) -> str:
        return "public_network_access_enabled"

    def get_expected_value(self) -> bool:
        return False


check = SynapseWorkspacePublicNetworkAccessDisabled()
