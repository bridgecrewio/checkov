from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleFTPDataAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that FTP-Data (TCP port 20) access is restricted from the internet",
            check_id="CKV_AZURE_254",
            port=20,
        )


check = NSGRuleFTPDataAccessRestricted()
