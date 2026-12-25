from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleVNCListenerAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that VNC Listener (TCP port 5500) access is restricted from the internet",
            check_id="CKV_AZURE_267",
            port=5500,
        )


check = NSGRuleVNCListenerAccessRestricted()
