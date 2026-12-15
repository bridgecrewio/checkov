from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleMSQLAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that MSQL (TCP port 4333) access is restricted from the internet",
            check_id="CKV_AZURE_256",
            port=4333,
        )


check = NSGRuleMSQLAccessRestricted()
