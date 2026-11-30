from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleVNCServerAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that VNC Server (TCP port 5900) access is restricted from the internet",
            check_id="CKV_AZURE_268",
            port=5900,
        )


check = NSGRuleVNCServerAccessRestricted()
