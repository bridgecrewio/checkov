import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.terraform.plan_runner import Runner


class TestPlanKmsUnknownReference(unittest.TestCase):
    checks = ["CKV_AWS_158", "CKV_AWS_119"]

    def _run(self, filename: str):
        plan = Path(__file__).parent / "resources/plan_kms_unknown_reference" / filename
        report = Runner().run(
            root_folder=None,
            files=[str(plan)],
            external_checks_dir=None,
            runner_filter=RunnerFilter(framework=["terraform_plan"], checks=self.checks),
        )
        passed = {(c.check_id, c.resource) for c in report.passed_checks}
        failed = {(c.check_id, c.resource) for c in report.failed_checks}
        return passed, failed

    def test_module_variable_reference_unknown_until_apply_passes(self):
        passed, failed = self._run("tfplan_module.json")
        self.assertEqual(
            passed,
            {
                ("CKV_AWS_158", "module.app.aws_cloudwatch_log_group.with_ref"),
                ("CKV_AWS_119", "module.app.aws_dynamodb_table.with_ref"),
            },
        )
        self.assertEqual(failed, set())

    def test_var_reference_unknown_until_apply_passes_and_missing_key_fails(self):
        passed, failed = self._run("tfplan_var.json")
        self.assertIn(("CKV_AWS_158", "aws_cloudwatch_log_group.with_ref"), passed)
        self.assertIn(("CKV_AWS_119", "aws_dynamodb_table.with_ref"), passed)
        self.assertIn(("CKV_AWS_158", "aws_cloudwatch_log_group.no_key"), failed)
        self.assertIn(("CKV_AWS_119", "aws_dynamodb_table.no_key"), failed)

    def test_referenced_key_that_is_known_null_still_fails(self):
        passed, failed = self._run("tfplan_known_null.json")
        self.assertIn(("CKV_AWS_158", "aws_cloudwatch_log_group.with_ref"), failed)
        self.assertIn(("CKV_AWS_119", "aws_dynamodb_table.with_ref"), failed)
        self.assertNotIn(("CKV_AWS_158", "aws_cloudwatch_log_group.with_ref"), passed)
        self.assertNotIn(("CKV_AWS_119", "aws_dynamodb_table.with_ref"), passed)


if __name__ == "__main__":
    unittest.main()
