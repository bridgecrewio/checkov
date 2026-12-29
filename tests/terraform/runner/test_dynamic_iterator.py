import pytest

from checkov.runner_filter import RunnerFilter
from checkov.terraform.runner import Runner

TEMPLATE = """
resource "aws_security_group" "a" {
  dynamic "ingress" {
    for_each = [{ port = 22 }]
    ITERATOR
    content {
      from_port   = NAME.value.port
      to_port     = NAME.value.port
      protocol    = "tcp"
      cidr_blocks = ["0.0.0.0/0"]
    }
  }
}
"""


@pytest.mark.parametrize("iterator,name", [("", "ingress"), ("iterator = r", "r")])
def test_dynamic_block_open_ssh_fails(tmp_path, iterator, name):
    config = TEMPLATE.replace("ITERATOR", iterator).replace("NAME", name)
    (tmp_path / "main.tf").write_text(config)

    report = Runner().run(str(tmp_path), runner_filter=RunnerFilter(checks=["CKV_AWS_24"]))

    assert len(report.failed_checks) == 1
    assert len(report.passed_checks) == 0
