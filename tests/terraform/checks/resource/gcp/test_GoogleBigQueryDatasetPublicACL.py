import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.terraform.checks.resource.gcp.GoogleBigQueryDatasetPublicACL import check
from checkov.terraform.plan_runner import Runner as PlanRunner
from checkov.terraform.runner import Runner


class TestGoogleBigQueryDatasetPublicACL(unittest.TestCase):
    def test(self):
        # given
        test_files_dir = Path(__file__).parent / "example_GoogleBigQueryDatasetPublicACL"

        # when
        report = Runner().run(root_folder=str(test_files_dir), runner_filter=RunnerFilter(checks=[check.id]))

        # then
        summary = report.get_summary()

        passing_resources = {
            "google_bigquery_dataset.pass_special_group",
            "google_bigquery_dataset.pass_user_by_email",
            "google_bigquery_dataset.pass_group_by_email",
            "google_bigquery_dataset.pass_domain",
            "google_bigquery_dataset.pass_view",
            "google_bigquery_dataset.pass_routine",
            "google_bigquery_dataset.pass_dataset",
            "google_bigquery_dataset.pass_iam_member",
        }

        failing_resources = {
            "google_bigquery_dataset.fail_special_group",
            "google_bigquery_dataset.fail_all_users",
            "google_bigquery_dataset.fail_new_key",
            "google_bigquery_dataset.fail_iam_member",
            "google_bigquery_dataset.fail_iam_member_authenticated",
        }

        passed_check_resources = {c.resource for c in report.passed_checks}
        failed_check_resources = {c.resource for c in report.failed_checks}

        self.assertEqual(summary["passed"], len(passing_resources))
        self.assertEqual(summary["failed"], len(failing_resources))
        self.assertEqual(summary["skipped"], 0)
        self.assertEqual(summary["parsing_errors"], 0)

        self.assertEqual(passing_resources, passed_check_resources)
        self.assertEqual(failing_resources, failed_check_resources)

    def test_tf_plan(self):
        test_files_path = (
            Path(__file__).parent / "example_GoogleBigQueryDatasetPublicACL_tfplan" / "tfplan.json"
        )

        report = PlanRunner().run(files=[str(test_files_path)], runner_filter=RunnerFilter(checks=[check.id]))
        summary = report.get_summary()

        passed_check_resources = {c.resource for c in report.passed_checks}
        failed_check_resources = {c.resource for c in report.failed_checks}

        self.assertEqual(summary["passed"], 1)
        self.assertEqual(summary["failed"], 1)
        self.assertEqual(summary["skipped"], 0)
        self.assertEqual(summary["parsing_errors"], 0)
        self.assertEqual({"google_bigquery_dataset.private_member"}, passed_check_resources)
        self.assertEqual({"google_bigquery_dataset.public_member"}, failed_check_resources)


if __name__ == "__main__":
    unittest.main()
