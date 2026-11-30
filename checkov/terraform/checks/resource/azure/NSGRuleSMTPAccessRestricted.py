from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleSMTPAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that SMTP (TCP port 25) access is restricted from the internet",
            check_id="CKV_AZURE_263",
            port=25,
        )


check = NSGRuleSMTPAccessRestricted()
