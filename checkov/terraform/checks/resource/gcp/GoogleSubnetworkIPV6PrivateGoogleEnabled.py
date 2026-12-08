from typing import Any, List, Dict

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.base_resource_value_check import BaseResourceValueCheck

# Only workload subnets host VMs that can use Private Google Access. Proxy-only subnets are
# reserved for Google-managed proxies; PSC, PRIVATE_NAT, PEER_MIGRATION and CUSTOM_HARDWARE_LINK
# subnets host no VMs, so the setting would have no effect. PEER_MIGRATION subnets hold only IP
# addresses and PSC endpoints, and are switched to PRIVATE (and so checked) once the migration
# completes. Any other value, including one Checkov can't resolve, is checked, since GCP defaults
# to PRIVATE.
NON_WORKLOAD_PURPOSES = (
    "INTERNAL_HTTPS_LOAD_BALANCER",
    "REGIONAL_MANAGED_PROXY",
    "GLOBAL_MANAGED_PROXY",
    "PRIVATE_SERVICE_CONNECT",
    "PRIVATE_NAT",
    "PEER_MIGRATION",
    "CUSTOM_HARDWARE_LINK",
)

# Stack types that give the subnet IPv6 addresses. IPV4_ONLY (the default) has none.
IPV6_STACK_TYPES = ("IPV4_IPV6", "IPV6_ONLY")


class GoogleSubnetworkIPV6PrivateGoogleEnabled(BaseResourceValueCheck):
    def __init__(self) -> None:
        name = "Ensure that Private google access is enabled for IPV6"
        id = "CKV_GCP_76"
        supported_resources = ("google_compute_subnetwork",)
        categories = (CheckCategories.NETWORKING,)
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def scan_resource_conf(self, conf: Dict[str, List[Any]]) -> CheckResult:
        purpose = conf.get("purpose")

        if purpose and isinstance(purpose, list) and purpose[0] in NON_WORKLOAD_PURPOSES:
            return CheckResult.UNKNOWN

        stack = conf.get("stack_type")
        # If None then is default (IPV4_ONLY) so policy does not apply
        if not stack or (isinstance(stack, list) and stack[0] not in IPV6_STACK_TYPES):
            return CheckResult.UNKNOWN

        return super().scan_resource_conf(conf)

    def get_inspected_key(self) -> str:
        return "private_ipv6_google_access"

    def get_expected_values(self) -> List[Any]:
        return ["ENABLE_OUTBOUND_VM_ACCESS_TO_GOOGLE", "ENABLE_BIDIRECTIONAL_ACCESS_TO_GOOGLE"]


check = GoogleSubnetworkIPV6PrivateGoogleEnabled()
