import importlib
import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.terraform.runner import Runner

# check module -> (resources that must pass, resources that must fail); resources not listed are not evaluated
EXPECTED = {
    "GoogleVertexAIWorkbenchInstanceVtpm": (
        {"google_workbench_instance.compliant"},
        {"google_workbench_instance.defaults", "google_workbench_instance.shielded_disabled", "google_workbench_instance.single_user"},
    ),
    "GoogleVertexAIWorkbenchInstanceSecureBoot": (
        {"google_workbench_instance.compliant"},
        {"google_workbench_instance.defaults", "google_workbench_instance.shielded_disabled", "google_workbench_instance.single_user"},
    ),
    "GoogleVertexAIWorkbenchInstanceIntegrityMonitoring": (
        {"google_workbench_instance.compliant"},
        {"google_workbench_instance.defaults", "google_workbench_instance.shielded_disabled", "google_workbench_instance.single_user"},
    ),
    "GoogleVertexAIWorkbenchInstanceRootAccessDisabled": (
        {"google_workbench_instance.compliant"},
        {"google_workbench_instance.defaults", "google_workbench_instance.shielded_disabled", "google_workbench_instance.single_user"},
    ),
    "GoogleVertexAIWorkbenchInstanceAutoUpgrade": (
        {"google_workbench_instance.compliant"},
        {"google_workbench_instance.defaults", "google_workbench_instance.shielded_disabled", "google_workbench_instance.single_user"},
    ),
    "GoogleVertexAIWorkbenchInstanceSingleUserAccess": (
        {"google_workbench_instance.compliant", "google_workbench_instance.defaults", "google_workbench_instance.shielded_disabled"},
        {"google_workbench_instance.single_user"},
    ),
}


class TestGoogleVertexAIWorkbenchInstanceCommon(unittest.TestCase):
    def test(self):
        test_files_dir = Path(__file__).parent / "example_GoogleVertexAIWorkbenchInstanceCommon"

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
