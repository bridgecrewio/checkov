import pytest

from checkov.runner_filter import RunnerFilter
from checkov.terraform.runner import Runner

TEMPLATE = """
resource "aws_security_group" "a" {
  dynamic "ingress" {
    for_each = PORTS
    content {
      from_port   = ingress.value
      to_port     = ingress.value
      protocol    = "tcp"
      cidr_blocks = ["0.0.0.0/0"]
    }
  }
}
"""


@pytest.mark.parametrize("ports,failed", [("[22]", 1), ("[443, 22]", 1), ("[443]", 0), ("toset([22])", 1), ("toset([443])", 0)])
def test_dynamic_block_plain_list(tmp_path, ports, failed):
    (tmp_path / "main.tf").write_text(TEMPLATE.replace("PORTS", ports))

    report = Runner().run(str(tmp_path), runner_filter=RunnerFilter(checks=["CKV_AWS_24"]))

    assert len(report.failed_checks) == failed
