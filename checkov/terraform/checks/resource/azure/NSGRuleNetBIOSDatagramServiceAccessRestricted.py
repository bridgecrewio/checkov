from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleNetBIOSDatagramServiceAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that NetBIOS Datagram Service (UDP port 138) access is restricted from the internet",
            check_id="CKV_AZURE_259",
            port=138,
            protocols=("udp",),
        )


check = NSGRuleNetBIOSDatagramServiceAccessRestricted()
