from typing import Union

from checkov.arm.checks.resource.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleICMPAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that ICMP access is restricted from the internet",
            check_id="CKV_AZURE_255",
            port=0,
            protocols=("icmp",),
        )

    def is_port_in_range(self, port_range: Union[int, str]) -> bool:
        # ICMP has no ports, so only a rule open on every destination port applies
        return str(port_range) == "*"


check = NSGRuleICMPAccessRestricted()
