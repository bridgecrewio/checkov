import os
import unittest

from checkov.ai_skills_scan.checks.policy_rules import ALL_CHECK_IDS
from checkov.ai_skills_scan.runner import Runner
from checkov.runner_filter import RunnerFilter

FIXTURE_DIR = os.path.join(os.path.dirname(os.path.realpath(__file__)), "fixtures")

# verified expected failures per fixture (see fixtures/vulnerable_agent)
SKILL_FAILURES = {"CKV_AI_001", "CKV_AI_004", "CKV_AI_007", "CKV_AI_009", "CKV_AI_026", "CKV_AI_104"}
YAML_FAILURES = {"CKV_AI_002", "CKV_AI_014", "CKV_AI_015", "CKV_AI_045", "CKV_AI_100", "CKV_AI_133"}
JSON_FAILURES = {"CKV_AI_136"}
VULNERABLE_FAILURES = SKILL_FAILURES | YAML_FAILURES | JSON_FAILURES

# verified expected failures for the script fixtures (see fixtures/scripts)
SCRIPT_FAILURES = {
    "CKV_AI_004",  # vulnerable.sh  - curl piped into bash
    "CKV_AI_075",  # vulnerable.sh  - history suppression
    "CKV_AI_009",  # vulnerable.sh  - rm -rf /
    "CKV_AI_023",  # vulnerable.py  - pickle.loads
    "CKV_AI_144",  # vulnerable.py  - os.system
    "CKV_AI_008",  # vulnerable.ps1 - powershell -EncodedCommand
    "CKV_AI_074",  # vulnerable.ps1 - wevtutil cl
    # vulnerable.js
    "CKV_AI_145",  # child_process.exec
    "CKV_AI_148",  # eval()
    "CKV_AI_149",  # new Function constructor
    "CKV_AI_150",  # atob() obfuscation
    "CKV_AI_151",  # rejectUnauthorized: false
    "CKV_AI_152",  # NODE_TLS_REJECT_UNAUTHORIZED=0
    "CKV_AI_153",  # fetch() over plain http://
    "CKV_AI_172",  # spawnSync with shell: true
}


def _failed_check_ids(report):
    return {record.check_id for record in report.failed_checks}


def _passed_check_ids(report):
    return {record.check_id for record in report.passed_checks}


class TestRunner(unittest.TestCase):
    def test_vulnerable_agent_fails_expected_checks(self):
        report = Runner().run(
            root_folder=os.path.join(FIXTURE_DIR, "vulnerable_agent"),
            runner_filter=RunnerFilter(),
        )
        failed = _failed_check_ids(report)
        msg = f"missing: {VULNERABLE_FAILURES - failed}, unexpected: {failed - VULNERABLE_FAILURES}"
        self.assertEqual(failed, VULNERABLE_FAILURES, msg)

    def test_vulnerable_skill_file(self):
        report = Runner().run(
            files=[os.path.join(FIXTURE_DIR, "vulnerable_agent", "SKILL.md")],
            runner_filter=RunnerFilter(),
        )
        self.assertEqual(_failed_check_ids(report), SKILL_FAILURES)
        # every other rule passed on this file
        self.assertEqual(_passed_check_ids(report), ALL_CHECK_IDS - SKILL_FAILURES)

    def test_secure_agent_passes_all_checks(self):
        report = Runner().run(
            root_folder=os.path.join(FIXTURE_DIR, "secure_agent"),
            runner_filter=RunnerFilter(),
        )
        self.assertEqual(len(report.failed_checks), 0, [r.check_id for r in report.failed_checks])
        # 3 entities (SKILL.md + agent_config.json + deploy_helper.py) x every rule passed
        self.assertEqual(len(report.passed_checks), 3 * len(ALL_CHECK_IDS))
        self.assertEqual(_passed_check_ids(report), ALL_CHECK_IDS)

    def test_skip_comment_suppresses_check(self):
        report = Runner().run(
            files=[os.path.join(FIXTURE_DIR, "skip_comments", "SKILL.md")],
            runner_filter=RunnerFilter(),
        )
        skipped_ids = {record.check_id for record in report.skipped_checks}
        self.assertIn("CKV_AI_001", skipped_ids)
        self.assertNotIn("CKV_AI_001", _failed_check_ids(report))
        # the non-suppressed rule still fails
        self.assertIn("CKV_AI_007", _failed_check_ids(report))

    def test_runner_filter_selects_single_check(self):
        report = Runner().run(
            files=[os.path.join(FIXTURE_DIR, "vulnerable_agent", "SKILL.md")],
            runner_filter=RunnerFilter(checks=["CKV_AI_009"]),
        )
        self.assertEqual(_failed_check_ids(report), {"CKV_AI_009"})

    def test_runner_filter_skips_check(self):
        report = Runner().run(
            files=[os.path.join(FIXTURE_DIR, "vulnerable_agent", "SKILL.md")],
            runner_filter=RunnerFilter(skip_checks=["CKV_AI_009"]),
        )
        self.assertNotIn("CKV_AI_009", _failed_check_ids(report))

    def test_parse_errors_are_reported(self):
        report = Runner().run(
            root_folder=os.path.join(FIXTURE_DIR, "parse_errors"),
            runner_filter=RunnerFilter(),
        )
        self.assertEqual(len(report.parsing_errors), 1)
        self.assertIn("mcp.json", report.parsing_errors[0])

    def test_records_have_expected_fields(self):
        report = Runner().run(
            files=[os.path.join(FIXTURE_DIR, "vulnerable_agent", "mcp_servers.json")],
            runner_filter=RunnerFilter(),
        )
        self.assertTrue(report.failed_checks)
        record = report.failed_checks[0]
        self.assertTrue(record.file_path.startswith("/"))
        self.assertIn("mcp_servers.json", record.resource)
        self.assertTrue(record.file_line_range[0] >= 1)
        self.assertTrue(record.check_result["result"])
        self.assertIsNotNone(record.severity)

    def test_manifest_scan(self):
        report = Runner().run(
            root_folder=os.path.join(FIXTURE_DIR, "manifests"),
            runner_filter=RunnerFilter(),
        )
        failed = _failed_check_ids(report)
        self.assertEqual(failed, {"CKV_AI_001", "CKV_AI_009"})

    def test_manifest_without_opt_in_flag_is_unknown(self):
        # the unmarked manifest must not produce any failed or passed records
        report = Runner().run(
            files=[os.path.join(FIXTURE_DIR, "manifests", "unmarked_manifest.json")],
            runner_filter=RunnerFilter(),
        )
        self.assertEqual(len(report.failed_checks), 0)
        self.assertEqual(len(report.passed_checks), 0)
        self.assertEqual(len(report.skipped_checks), 0)

    def test_scripts_in_directory_are_scanned(self):
        # no instruction file references these scripts; they are picked up
        # purely because they sit in the scanned tree
        report = Runner().run(
            root_folder=os.path.join(FIXTURE_DIR, "scripts"),
            runner_filter=RunnerFilter(),
        )
        failed = _failed_check_ids(report)
        self.assertEqual(failed, SCRIPT_FAILURES)

    def test_secure_script_passes_all_checks(self):
        report = Runner().run(
            files=[os.path.join(FIXTURE_DIR, "secure_agent", "deploy_helper.py")],
            runner_filter=RunnerFilter(),
        )
        self.assertEqual(len(report.failed_checks), 0)
        self.assertEqual(len(report.passed_checks), len(ALL_CHECK_IDS))

    def test_summary_counts(self):
        report = Runner().run(
            files=[os.path.join(FIXTURE_DIR, "secure_agent", "SKILL.md")],
            runner_filter=RunnerFilter(),
        )
        summary = report.get_summary()
        self.assertEqual(summary["failed"], 0)
        self.assertEqual(summary["passed"], len(ALL_CHECK_IDS))


if __name__ == "__main__":
    unittest.main()
