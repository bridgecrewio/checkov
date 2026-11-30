from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleWindowsRPCAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that Windows RPC (TCP port 135) access is restricted from the internet",
            check_id="CKV_AZURE_269",
            port=135,
        )


check = NSGRuleWindowsRPCAccessRestricted()
