"""Data-driven tests for the policies.json rule set.

Every rule must:
* have a unique id, a name, a compilable pattern, a severity and a category
* FAIL on its own "unsafe" example
* PASS on its own "safe" example
* be registered in the framework registry under all four entity types
"""
import re
import unittest

from checkov.ai_skills_scan.checks.policy_rules import (
    ALL_CHECK_IDS,
    CHECKS,
    ENTITY_TYPES,
    POLICIES,
    RULES,
)
from checkov.ai_skills_scan.checks.registry import registry
from checkov.common.models.enums import CheckResult

try:
    from checkov.common.bridgecrew.severities import Severities
except ImportError:  # pragma: no cover
    Severities = {}


class TestPolicyData(unittest.TestCase):
    def test_rule_count_matches_ids(self):
        self.assertEqual(len(RULES), len(CHECKS))
        self.assertEqual(len(ALL_CHECK_IDS), len(RULES))  # all ids unique
        self.assertGreater(len(RULES), 100)

    def test_every_rule_has_required_fields(self):
        for rule in RULES:
            with self.subTest(rule=rule["id"]):
                self.assertTrue(rule["id"].startswith("CKV_AI_"))
                self.assertTrue(rule["name"])
                self.assertIn(rule["severity"], ("HIGH", "MEDIUM", "LOW"))
                self.assertTrue(rule["category"])
                self.assertTrue(rule["unsafe"])
                self.assertTrue(rule["safe"])
                self.assertIn("pattern", rule)

    def test_every_pattern_compiles(self):
        for rule in RULES:
            with self.subTest(rule=rule["id"]):
                re.compile(rule["pattern"])

    def test_severity_is_resolved(self):
        if not Severities:
            self.skipTest("checkov Severities not available")
        for check in CHECKS:
            with self.subTest(rule=check.id):
                self.assertIsNotNone(check.severity)
                self.assertIn(check.severity.name.upper(), ("HIGH", "MEDIUM", "LOW"))


class TestRuleBehavior(unittest.TestCase):
    def test_unsafe_example_fails(self):
        for check in CHECKS:
            with self.subTest(rule=check.id):
                result = check.scan_entity_conf({"content": check.rule["unsafe"]}, "ai_skill_file")
                self.assertEqual(result, CheckResult.FAILED, check.rule["unsafe"])

    def test_safe_example_passes(self):
        for check in CHECKS:
            with self.subTest(rule=check.id):
                result = check.scan_entity_conf({"content": check.rule["safe"]}, "ai_skill_file")
                self.assertEqual(result, CheckResult.PASSED, check.rule["safe"])

    def test_empty_content_passes(self):
        for check in CHECKS:
            with self.subTest(rule=check.id):
                result = check.scan_entity_conf({"content": ""}, "ai_skill_file")
                self.assertEqual(result, CheckResult.PASSED)

    def test_non_dict_conf_is_unknown(self):
        for check in CHECKS:
            with self.subTest(rule=check.id):
                self.assertEqual(check.scan_entity_conf(None, "ai_skill_file"), CheckResult.UNKNOWN)

    def test_details_report_matched_line(self):
        check = CHECKS[0]
        check.scan_entity_conf({"content": "line one\n" + check.rule["unsafe"]}, "ai_skill_file")
        self.assertTrue(any("line 2" in d for d in check.details))

    def test_manifest_requires_opt_in_flag(self):
        check = CHECKS[0]
        conf = {"content": check.rule["unsafe"], "ai_scan_manifest": False}
        self.assertEqual(check.scan_entity_conf(conf, "ai_document"), CheckResult.UNKNOWN)
        conf["ai_scan_manifest"] = True
        self.assertEqual(check.scan_entity_conf(conf, "ai_document"), CheckResult.FAILED)
        # raw file entities do not require the flag
        self.assertEqual(check.scan_entity_conf({"content": check.rule["unsafe"]}, "ai_skill_file"), CheckResult.FAILED)


class TestRegistry(unittest.TestCase):
    def test_all_rules_registered_for_all_entities(self):
        for entity in ENTITY_TYPES:
            with self.subTest(entity=entity):
                registered = {c.id for c in registry.get_checks(entity)}
                self.assertEqual(registered, ALL_CHECK_IDS)

    def test_registry_knows_entity_types(self):
        self.assertEqual(set(registry.checks.keys()), set(ENTITY_TYPES))


if __name__ == "__main__":
    unittest.main()
