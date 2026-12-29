import unittest
from pathlib import Path

import hcl2

from checkov.common.models.enums import CheckResult
from checkov.runner_filter import RunnerFilter
from checkov.terraform.checks.resource.gcp.GoogleComputeProjectOSLogin import check
from checkov.terraform.runner import Runner


class TestGoogleComputeProjectOSLogin(unittest.TestCase):
    def test(self):
        # given
        test_files_dir = Path(__file__).parent / "example_GoogleComputeProjectOSLogin"

        # when
        report = Runner().run(root_folder=str(test_files_dir), runner_filter=RunnerFilter(checks=[check.id]))

        # then
        summary = report.get_summary()

        passing_resources = {
            "google_compute_project_metadata.pass",
        }

        failing_resources = {
            "google_compute_project_metadata.fail",
        }

        passed_check_resources = {c.resource for c in report.passed_checks}
        failed_check_resources = {c.resource for c in report.failed_checks}

        self.assertEqual(summary["passed"], 1)
        self.assertEqual(summary["failed"], 1)
        self.assertEqual(summary["skipped"], 0)
        self.assertEqual(summary["parsing_errors"], 0)

        self.assertEqual(passing_resources, passed_check_resources)
        self.assertEqual(failing_resources, failed_check_resources)


    def test_documented_true_values(self):
        for value in (True, "TRUE", "true", "True", "1", "Y", "y", "Yes", "yes"):
            hcl_value = "true" if value is True else f'"{value}"'
            with self.subTest(value=value):
                hcl_res = hcl2.loads(f"""
                    resource "google_compute_project_metadata" "default" {{
                      metadata = {{
                        enable-oslogin = {hcl_value}
                      }}
                    }}
                """)
                resource_conf = hcl_res['resource'][0]['google_compute_project_metadata']['default']
                self.assertEqual(CheckResult.PASSED, check.scan_resource_conf(conf=resource_conf))

    def test_documented_false_values(self):
        for value in (False, "FALSE", "false", "False", "0", "N", "n", "No", "no", "disabled"):
            hcl_value = "false" if value is False else f'"{value}"'
            with self.subTest(value=value):
                hcl_res = hcl2.loads(f"""
                    resource "google_compute_project_metadata" "default" {{
                      metadata = {{
                        enable-oslogin = {hcl_value}
                      }}
                    }}
                """)
                resource_conf = hcl_res['resource'][0]['google_compute_project_metadata']['default']
                self.assertEqual(CheckResult.FAILED, check.scan_resource_conf(conf=resource_conf))

if __name__ == "__main__":
    unittest.main()
