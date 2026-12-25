from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleNetBIOSNameServiceAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that NetBIOS Name Service (UDP port 137) access is restricted from the internet",
            check_id="CKV_AZURE_258",
            port=137,
            protocols=("udp",),
        )


check = NSGRuleNetBIOSNameServiceAccessRestricted()
