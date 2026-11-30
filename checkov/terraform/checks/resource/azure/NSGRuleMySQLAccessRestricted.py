from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleMySQLAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that MySQL (TCP port 3306) access is restricted from the internet",
            check_id="CKV_AZURE_257",
            port=3306,
        )


check = NSGRuleMySQLAccessRestricted()
