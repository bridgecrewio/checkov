from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleSQLServerAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that SQL Server (TCP port 1433) access is restricted from the internet",
            check_id="CKV_AZURE_264",
            port=1433,
        )


check = NSGRuleSQLServerAccessRestricted()
