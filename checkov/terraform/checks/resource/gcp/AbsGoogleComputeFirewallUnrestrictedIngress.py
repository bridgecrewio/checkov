from checkov.common.util.type_forcers import force_int, force_list

from checkov.common.models.enums import CheckResult
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck

# Protocols for which an omitted "ports" list means "all ports" in GCP.
PORT_PROTOCOLS = ("tcp", "udp", "sctp")

# Source ranges that allow traffic from any address.
OPEN_SOURCE_RANGES = ("0.0.0.0/0", "::/0")  # nosec


class AbsGoogleComputeFirewallUnrestrictedIngress(BaseResourceCheck):
    def __init__(self, name, id, categories, supported_resources, port):
        super().__init__(name, id, categories, supported_resources)
        self.port = port

    def scan_resource_conf(self, conf):
        if 'allow' in conf:
            allow_blocks = conf['allow']
            self.evaluated_keys = ['allow']
            for block in allow_blocks:
                if isinstance(block, str):
                    self.evaluated_keys = [f'allow/[{allow_blocks.index(block)}]']
                    return CheckResult.UNKNOWN
                if self._is_port_allowed(block) and self._is_source_open(conf):
                    self.evaluated_keys = [f'allow/[{allow_blocks.index(block)}]/ports', 'source_ranges']
                    return CheckResult.FAILED
        return CheckResult.PASSED

    def _is_port_allowed(self, block):
        protocol = self._get_protocol(block)
        if protocol == "all":
            # protocol "all" covers every protocol and every port
            return True
        ports = force_list(block.get('ports', []))
        if not ports or not ports[0]:
            # for tcp/udp/sctp an omitted or empty ports list allows all ports;
            # for other protocols (icmp, esp, ah, ...) ports do not apply
            return protocol in PORT_PROTOCOLS
        return self._is_port_in_range(block['ports'])

    def _is_source_open(self, conf):
        source_ranges = self._get_source_ranges(conf)
        if source_ranges:
            return any(source_range in OPEN_SOURCE_RANGES for source_range in source_ranges)
        # An ingress rule with no source filter defaults to 0.0.0.0/0 in GCP.
        # Egress rules use destination_ranges instead, so they are not open here.
        if self._get_direction(conf) == "EGRESS":
            return False
        return not conf.get('source_tags') and not conf.get('source_service_accounts')

    def _get_protocol(self, block):
        protocol = force_list(block.get('protocol', []))
        if protocol and isinstance(protocol[0], str):
            return protocol[0].lower()
        return None

    def _get_direction(self, conf):
        direction = force_list(conf.get('direction', []))
        if direction and isinstance(direction[0], str):
            return direction[0].upper()
        return "INGRESS"

    def _get_source_ranges(self, conf):
        source_ranges_list = conf.get('source_ranges', [])
        if not source_ranges_list:
            return []
        source_ranges = force_list(source_ranges_list[0])
        return [source_range for source_range in source_ranges if isinstance(source_range, str)]

    def _is_port_in_range(self, ports_list):
        if len(ports_list) == 0:
            return False
        if isinstance(ports_list[0], list):
            ports_list = ports_list[0]
        for port_range in ports_list:
            port = force_int(port_range)
            if port and self.port == port:
                return True
            if port is None and port_range and '-' in str(port_range):
                try:
                    [from_port, to_port] = str(port_range).split('-')
                    if int(from_port) <= self.port <= int(to_port):
                        return True
                except Exception:
                    return False
        return False
