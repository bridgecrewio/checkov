from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleSQLServerBrowserAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that SQL Server Browser (UDP port 1434) access is restricted from the internet",
            check_id="CKV_AZURE_265",
            port=1434,
            protocols=("udp",),
        )


check = NSGRuleSQLServerBrowserAccessRestricted()
