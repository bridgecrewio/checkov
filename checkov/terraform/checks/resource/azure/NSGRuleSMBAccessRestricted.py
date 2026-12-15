from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleSMBAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that SMB (TCP port 445) access is restricted from the internet",
            check_id="CKV_AZURE_270",
            port=445,
        )


check = NSGRuleSMBAccessRestricted()
