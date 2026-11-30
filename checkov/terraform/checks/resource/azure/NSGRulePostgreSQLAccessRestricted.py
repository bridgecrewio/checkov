from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRulePostgreSQLAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that PostgreSQL (TCP port 5432) access is restricted from the internet",
            check_id="CKV_AZURE_262",
            port=5432,
        )


check = NSGRulePostgreSQLAccessRestricted()
