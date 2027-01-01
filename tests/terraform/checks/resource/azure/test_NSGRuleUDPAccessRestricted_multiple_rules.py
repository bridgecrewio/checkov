from pathlib import Path

import pytest

from checkov.runner_filter import RunnerFilter
from checkov.terraform.runner import Runner


@pytest.mark.parametrize(
    ("rule_types", "expect_failed"),
    [
        (("safe", "public_udp"), True),
        (("safe", "safe", "public_udp"), True),
        (("public_udp", "safe"), True),
        (("public_udp", "public_udp"), True),
        (("safe", "safe"), False),
        (("private_udp", "safe"), False),
        (("safe", "denied_udp"), False),
        (("safe", "outbound_udp"), False),
    ],
)
def test_multiple_security_rules(tmp_path: Path, rule_types, expect_failed):
    rules = []
    for index, rule_type in enumerate(rule_types):
        protocol = "Tcp" if rule_type == "safe" else "Udp"
        source = "10.0.0.0/8" if rule_type in ("safe", "private_udp") else "*"
        access = "Deny" if rule_type == "denied_udp" else "Allow"
        direction = "Outbound" if rule_type == "outbound_udp" else "Inbound"
        rules.append(f"""
  security_rule {{
    name                       = "rule-{index}"
    priority                   = {100 + index * 10}
    direction                  = "{direction}"
    access                     = "{access}"
    protocol                   = "{protocol}"
    source_port_range          = "*"
    destination_port_range     = "*"
    source_address_prefix      = "{source}"
    destination_address_prefix = "*"
  }}
""")

    (tmp_path / "main.tf").write_text(
        'resource "azurerm_network_security_group" "example" {\n'
        '  name = "example"\n'
        '  location = "westeurope"\n'
        '  resource_group_name = "example"\n'
        + "".join(rules)
        + "}\n",
        encoding="utf-8",
    )

    report = Runner().run(
        root_folder=str(tmp_path),
        runner_filter=RunnerFilter(checks=["CKV_AZURE_77"]),
    )
    resource = "azurerm_network_security_group.example"
    assert not report.parsing_errors
    assert not report.skipped_checks
    assert {c.resource for c in report.failed_checks} == (
        {resource} if expect_failed else set()
    )
    assert {c.resource for c in report.passed_checks} == (
        set() if expect_failed else {resource}
    )
