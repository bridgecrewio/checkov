import importlib
import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.terraform.runner import Runner

# check module -> (resources that must pass, resources that must fail); resources not listed are not evaluated
EXPECTED = {
    "GoogleCloudSqlServerUserConnectionsSet": (
        {"google_sql_database_instance.sqlserver_compliant"},
        {"google_sql_database_instance.sqlserver_bad_values", "google_sql_database_instance.sqlserver_no_flags"},
    ),
    "GoogleCloudSqlServerUserOptionsNotSet": (
        {"google_sql_database_instance.sqlserver_compliant", "google_sql_database_instance.sqlserver_no_flags"},
        {"google_sql_database_instance.sqlserver_bad_values"},
    ),
    "GoogleCloudSqlServerTraceFlag3625On": (
        {"google_sql_database_instance.sqlserver_compliant"},
        {"google_sql_database_instance.sqlserver_bad_values", "google_sql_database_instance.sqlserver_no_flags"},
    ),
    "GoogleCloudSqlServerExternalScriptsOff": (
        {"google_sql_database_instance.sqlserver_compliant"},
        {"google_sql_database_instance.sqlserver_bad_values", "google_sql_database_instance.sqlserver_no_flags"},
    ),
    "GoogleCloudSqlServerRemoteAccessOff": (
        {"google_sql_database_instance.sqlserver_compliant"},
        {"google_sql_database_instance.sqlserver_bad_values", "google_sql_database_instance.sqlserver_no_flags"},
    ),
    "GoogleCloudMySqlSkipShowDatabaseOn": (
        {"google_sql_database_instance.mysql_skip_show_on"},
        {"google_sql_database_instance.mysql_no_flags", "google_sql_database_instance.mysql_skip_show_off"},
    ),
    "GoogleCloudPostgreSqlLogErrorVerbosity": (
        {"google_sql_database_instance.postgres_compliant", "google_sql_database_instance.postgres_terse_fatal"},
        {"google_sql_database_instance.postgres_no_flags", "google_sql_database_instance.postgres_verbose_warning"},
    ),
    "GoogleCloudPostgreSqlLogMinErrorStatementSeverity": (
        {"google_sql_database_instance.postgres_compliant", "google_sql_database_instance.postgres_no_flags", "google_sql_database_instance.postgres_terse_fatal"},
        {"google_sql_database_instance.postgres_verbose_warning"},
    ),
    "GoogleCloudPostgreSqlLogStatementAppropriate": (
        {"google_sql_database_instance.postgres_compliant", "google_sql_database_instance.postgres_terse_fatal"},
        {"google_sql_database_instance.postgres_no_flags", "google_sql_database_instance.postgres_verbose_warning"},
    ),
}


class TestGoogleCloudSqlDatabaseFlagsCommon(unittest.TestCase):
    def test(self):
        test_files_dir = Path(__file__).parent / "example_GoogleCloudSqlDatabaseFlagsCommon"

        for module_name, (passing_resources, failing_resources) in EXPECTED.items():
            with self.subTest(check=module_name):
                # given
                check = importlib.import_module(f"checkov.terraform.checks.resource.gcp.{module_name}").check

                # when
                report = Runner().run(root_folder=str(test_files_dir), runner_filter=RunnerFilter(checks=[check.id]))

                # then
                summary = report.get_summary()
                self.assertEqual(summary["skipped"], 0)
                self.assertEqual(summary["parsing_errors"], 0)
                self.assertEqual(set(passing_resources), {c.resource for c in report.passed_checks})
                self.assertEqual(set(failing_resources), {c.resource for c in report.failed_checks})


if __name__ == "__main__":
    unittest.main()
