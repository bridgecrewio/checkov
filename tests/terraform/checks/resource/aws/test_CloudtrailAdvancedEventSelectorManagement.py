import os
import unittest

from checkov.common.models.enums import CheckResult
from checkov.runner_filter import RunnerFilter
from checkov.terraform.checks.resource.aws.CloudtrailAdvancedEventSelectorManagement import check
from checkov.terraform.runner import Runner


class TestCloudtrailAdvancedEventSelectorManagement(unittest.TestCase):
    def test(self) -> None:
        runner = Runner()
        current_dir = os.path.dirname(os.path.realpath(__file__))

        test_files_dir = current_dir + "/example_CloudtrailAdvancedEventSelectorManagement"
        report = runner.run(root_folder=test_files_dir, runner_filter=RunnerFilter(checks=[check.id]))
        summary = report.get_summary()

        passing_resources = {
            "aws_cloudtrail.pass_management_and_data",
            "aws_cloudtrail.pass_split_read_write_management",
            "aws_cloudtrail.pass_management_excluding_kms",
            "aws_cloudtrail.pass_static_management_plus_dynamic",
        }
        failing_resources = {
            "aws_cloudtrail.fail_data_only",
            "aws_cloudtrail.fail_readonly_management_only",
            "aws_cloudtrail.fail_writeonly_management_only",
            "aws_cloudtrail.fail_management_narrowed_by_event_source",
            "aws_cloudtrail.fail_management_disallowed_event_source_exclusion",
            "aws_cloudtrail.fail_multiple_event_categories",
        }
        unknown_resources = {
            "aws_cloudtrail.unknown_no_advanced_selector",
            "aws_cloudtrail.unknown_legacy_event_selector",
            "aws_cloudtrail.unknown_dynamic_advanced_selector",
            "aws_cloudtrail.unknown_dynamic_field_selector_first",
            "aws_cloudtrail.unknown_dynamic_field_selector_second",
            "aws_cloudtrail.unknown_variable_event_category",
        }

        passed_check_resources = {c.resource for c in report.passed_checks}
        failed_check_resources = {c.resource for c in report.failed_checks}

        self.assertEqual(summary["passed"], len(passing_resources))
        self.assertEqual(summary["failed"], len(failing_resources))
        self.assertEqual(summary["skipped"], 0)
        self.assertEqual(summary["parsing_errors"], 0)

        self.assertEqual(passing_resources, passed_check_resources)
        self.assertEqual(failing_resources, failed_check_resources)
        self.assertTrue(unknown_resources.isdisjoint(passed_check_resources))
        self.assertTrue(unknown_resources.isdisjoint(failed_check_resources))

    def test_plan_null_operators(self) -> None:
        # Matches plan_parser._hclify output where unset JSON nulls become [None].
        conf = {
            "advanced_event_selector": [
                {
                    "name": ["Management events"],
                    "field_selector": [
                        {
                            "field": ["eventCategory"],
                            "equals": [["Management"]],
                            "not_equals": [None],
                            "starts_with": [None],
                            "ends_with": [None],
                            "not_starts_with": [None],
                            "not_ends_with": [None],
                        }
                    ],
                }
            ]
        }
        self.assertEqual(check.scan_resource_conf(conf), CheckResult.PASSED)


if __name__ == "__main__":
    unittest.main()
