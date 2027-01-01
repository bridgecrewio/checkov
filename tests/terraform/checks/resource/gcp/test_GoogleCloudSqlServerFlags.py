import importlib
import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.terraform.runner import Runner

# check module -> (resources that must pass, resources that must fail)
EXPECTED = {
    "GoogleCloudSqlServerExternalScriptsOff": (
        {"google_sql_database_instance.pass"},
        {"google_sql_database_instance.fail"},
    ),
    "GoogleCloudSqlServerRemoteAccessOff": (
        {"google_sql_database_instance.pass"},
        {"google_sql_database_instance.fail"},
    ),
    "GoogleCloudSqlServerTraceFlag3625On": (
        {"google_sql_database_instance.pass"},
        {"google_sql_database_instance.fail"},
    ),
    "GoogleCloudSqlServerUserConnectionsSet": (
        {"google_sql_database_instance.pass"},
        {"google_sql_database_instance.fail"},
    ),
    "GoogleCloudSqlServerUserOptionsNotSet": (
        {"google_sql_database_instance.pass"},
        {"google_sql_database_instance.fail"},
    ),
}


class TestGoogleCloudSqlServerFlags(unittest.TestCase):
    def test(self):
        test_files_dir = Path(__file__).parent / "example_GoogleCloudSqlServerFlags"

        for module_name, (passing_resources, failing_resources) in EXPECTED.items():
            with self.subTest(check=module_name):
                # given
                check = importlib.import_module(f"checkov.terraform.checks.resource.gcp.{module_name}").check

                # when
                report = Runner().run(root_folder=str(test_files_dir), runner_filter=RunnerFilter(checks=[check.id]))

                # then
                summary = report.get_summary()
                self.assertEqual(summary["skipped"], 0, f"{module_name}: unexpected skipped count")
                self.assertEqual(summary["parsing_errors"], 0, f"{module_name}: unexpected parsing errors")
                self.assertEqual(passing_resources, {c.resource for c in report.passed_checks}, f"{module_name}: passing resources mismatch")
                self.assertEqual(failing_resources, {c.resource for c in report.failed_checks}, f"{module_name}: failing resources mismatch")


if __name__ == "__main__":
    unittest.main()
