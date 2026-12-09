from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleDNSUDPAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that DNS (UDP port 53) access is restricted from the internet",
            check_id="CKV_AZURE_261",
            port=53,
            protocols=("udp",),
        )


check = NSGRuleDNSUDPAccessRestricted()
