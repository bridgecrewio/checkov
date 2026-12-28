from unittest import TestCase

from checkov.terraform.graph_builder.local_graph import TerraformLocalGraph


class TestModuleAddressPrefix(TestCase):
    def test_get_module_address_prefix(self):
        cases = [
            ("module.srv-0000.aws_security_group.this", "module.srv-0000."),
            ("module.a.module.b[0].aws_x.this", "module.a.module.b[0]."),
            ('module.x["k"].aws_x.this', 'module.x["k"].'),
            ("aws_x.this", ""),
            ("", ""),
            ("module.a.data.aws_x.this", "module.a."),
        ]
        for address, expected in cases:
            with self.subTest(address=address):
                self.assertEqual(expected, TerraformLocalGraph._get_module_address_prefix(address))
