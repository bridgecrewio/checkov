from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleDNSTCPAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that DNS (TCP port 53) access is restricted from the internet",
            check_id="CKV_AZURE_260",
            port=53,
        )


check = NSGRuleDNSTCPAccessRestricted()
