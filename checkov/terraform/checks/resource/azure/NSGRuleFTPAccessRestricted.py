from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleFTPAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that FTP (TCP port 21) access is restricted from the internet",
            check_id="CKV_AZURE_253",
            port=21,
        )


check = NSGRuleFTPAccessRestricted()
