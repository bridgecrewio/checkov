from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleTelnetAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that Telnet (TCP port 23) access is restricted from the internet",
            check_id="CKV_AZURE_266",
            port=23,
        )


check = NSGRuleTelnetAccessRestricted()
