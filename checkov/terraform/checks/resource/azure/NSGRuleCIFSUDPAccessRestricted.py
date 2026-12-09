from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleCIFSUDPAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that CIFS (UDP port 445) access is restricted from the internet",
            check_id="CKV_AZURE_252",
            port=445,
            protocols=("udp",),
        )


check = NSGRuleCIFSUDPAccessRestricted()
