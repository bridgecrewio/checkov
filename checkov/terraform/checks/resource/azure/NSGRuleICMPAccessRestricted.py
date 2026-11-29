from typing import List, Union

from checkov.common.util.type_forcers import force_list
from checkov.terraform.checks.resource.azure.NSGRulePortAccessRestricted import NSGRulePortAccessRestricted


class NSGRuleICMPAccessRestricted(NSGRulePortAccessRestricted):
    def __init__(self) -> None:
        super().__init__(
            name="Ensure that ICMP access is restricted from the internet",
            check_id="CKV_AZURE_255",
            port=0,
            protocols=("icmp",),
        )

    def is_port_in_range(self, ports: Union[int, str, List[Union[int, str]]]) -> bool:
        # ICMP has no ports, so only a rule open on every destination port applies
        return any(str(port) == "*" for port in force_list(ports))


check = NSGRuleICMPAccessRestricted()
