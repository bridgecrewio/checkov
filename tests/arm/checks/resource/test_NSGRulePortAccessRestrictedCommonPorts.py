import importlib
import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.arm.runner import Runner

# standalone security rules in the example file
RULES = (
    "fail_cifs_udp",
    "fail_ftp",
    "fail_ftp_data",
    "fail_icmp",
    "fail_msql",
    "fail_mysql",
    "fail_netbios_ns",
    "fail_netbios_dgm",
    "fail_dns_tcp",
    "fail_dns_udp",
    "fail_postgresql",
    "fail_smtp",
    "fail_sql_server",
    "fail_sql_browser",
    "fail_telnet",
    "fail_vnc_listener",
    "fail_vnc_server",
    "fail_windows_rpc",
    "fail_smb",
    "fail_all_traffic",
    "fail_tcp_range_any_source",
    "fail_udp_port_ranges",
    "pass_private_source",
    "pass_outbound",
    "pass_deny",
    "pass_icmp_specific_port",
    "pass_tcp_unlisted_port",
)
# network security groups with inline rules in the example file
GROUPS = (
    "fail_inline_vnc_server",
    "pass_inline_private",
)

# check module -> resources that must fail it; every other resource must pass
EXPECTED_FAILURES = {
    "NSGRuleCIFSUDPAccessRestricted": {"fail_all_traffic", "fail_cifs_udp"},
    "NSGRuleFTPAccessRestricted": {"fail_all_traffic", "fail_ftp", "fail_tcp_range_any_source"},
    "NSGRuleFTPDataAccessRestricted": {"fail_all_traffic", "fail_ftp_data", "fail_tcp_range_any_source"},
    "NSGRuleICMPAccessRestricted": {"fail_all_traffic", "fail_icmp"},
    "NSGRuleMSQLAccessRestricted": {"fail_all_traffic", "fail_msql"},
    "NSGRuleMySQLAccessRestricted": {"fail_all_traffic", "fail_mysql"},
    "NSGRuleNetBIOSNameServiceAccessRestricted": {"fail_all_traffic", "fail_netbios_ns", "fail_udp_port_ranges"},
    "NSGRuleNetBIOSDatagramServiceAccessRestricted": {"fail_all_traffic", "fail_netbios_dgm", "fail_udp_port_ranges"},
    "NSGRuleDNSTCPAccessRestricted": {"fail_all_traffic", "fail_dns_tcp", "fail_tcp_range_any_source"},
    "NSGRuleDNSUDPAccessRestricted": {"fail_all_traffic", "fail_dns_udp"},
    "NSGRulePostgreSQLAccessRestricted": {"fail_all_traffic", "fail_postgresql"},
    "NSGRuleSMTPAccessRestricted": {"fail_all_traffic", "fail_smtp", "fail_tcp_range_any_source"},
    "NSGRuleSQLServerAccessRestricted": {"fail_all_traffic", "fail_sql_server"},
    "NSGRuleSQLServerBrowserAccessRestricted": {"fail_all_traffic", "fail_sql_browser", "fail_udp_port_ranges"},
    "NSGRuleTelnetAccessRestricted": {"fail_all_traffic", "fail_telnet", "fail_tcp_range_any_source"},
    "NSGRuleVNCListenerAccessRestricted": {"fail_all_traffic", "fail_vnc_listener"},
    "NSGRuleVNCServerAccessRestricted": {"fail_all_traffic", "fail_vnc_server", "fail_inline_vnc_server"},
    "NSGRuleWindowsRPCAccessRestricted": {"fail_all_traffic", "fail_windows_rpc", "fail_tcp_range_any_source"},
    "NSGRuleSMBAccessRestricted": {"fail_all_traffic", "fail_smb", "fail_tcp_range_any_source"},
}


def resource_address(name: str) -> str:
    if name in GROUPS:
        return f"Microsoft.Network/networkSecurityGroups.{name}"
    return f"Microsoft.Network/networkSecurityGroups/securityRules.nsg/{name}"


class TestNSGRulePortAccessRestrictedCommonPorts(unittest.TestCase):
    def test(self):
        test_files_dir = Path(__file__).parent / "example_NSGRulePortAccessRestrictedCommonPorts"
        all_resources = {resource_address(name) for name in RULES + GROUPS}

        for module_name, failing_names in EXPECTED_FAILURES.items():
            with self.subTest(check=module_name):
                # given
                check = importlib.import_module(f"checkov.arm.checks.resource.{module_name}").check
                failing_resources = {resource_address(name) for name in failing_names}

                # when
                report = Runner().run(root_folder=str(test_files_dir), runner_filter=RunnerFilter(checks=[check.id]))

                # then
                summary = report.get_summary()
                self.assertEqual(summary["skipped"], 0)
                self.assertEqual(summary["parsing_errors"], 0)
                self.assertEqual(failing_resources, {c.resource for c in report.failed_checks})
                self.assertEqual(all_resources - failing_resources, {c.resource for c in report.passed_checks})


if __name__ == "__main__":
    unittest.main()
