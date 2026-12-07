"""Data-driven policy rules for the ai_skills_scan framework.

The framework ships its policy set as data (``policies.json`` next to this
package) instead of hardcoded check classes, following the design of the
original ``ai_checks.py`` prototype: every rule in the JSON file (id, name,
regex pattern, severity, category and unsafe/safe examples) becomes one
checkov check instance at import time.

All rules apply to the four entity types produced by the parser:

* ``ai_skill_file``      - markdown/text instruction documents (SKILL.md, ...)
* ``ai_agent_config``    - JSON/YAML agent configuration files
* ``ai_document``        - JSON manifests: {"ai_document": {"ai_scan_manifest": true, "content": ...}}

Each rule is a content regex: it searches the full text of the entity
(the file itself, or the embedded ``content`` string for manifests) and fails
when the pattern matches.

Adding a rule requires no code change: append it to ``policies.json`` with a
new id, name, pattern, severity, category, unsafe and safe example.
"""
from __future__ import annotations

import json
import logging
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

from checkov.ai_skills_scan.checks.registry import registry
from checkov.ai_skills_scan.parser import CONFIG_ENTITY, MANIFEST_ENTITY, SCRIPT_ENTITY, SKILL_ENTITY
from checkov.common.checks.base_check import BaseCheck
from checkov.common.models.enums import CheckCategories, CheckResult

logger = logging.getLogger(__name__)

# every rule runs on all four entity types:
#   ai_skill_file   - markdown/text instruction documents
#   ai_agent_config - JSON/YAML agent configuration files
#   ai_document     - {"ai_document": {...}} JSON manifests
#   ai_script_file  - .sh/.py/.ps1/.js/.ts/.rb/.pl/.php/.lua/.bat scripts in the tree
ENTITY_TYPES: List[str] = [SKILL_ENTITY, CONFIG_ENTITY, MANIFEST_ENTITY, SCRIPT_ENTITY]

POLICY_FILE = Path(__file__).resolve().parent.parent / "policies.json"
POLICIES: Dict[str, Any] = json.loads(POLICY_FILE.read_text(encoding="utf-8"))
RULES: List[Dict[str, Any]] = POLICIES["rules"]

# map policies.json categories to checkov's CheckCategories where one exists;
# everything else is application security
_CATEGORY_MAP = {
    "secrets": getattr(CheckCategories, "SECRETS", None),
    "logging": getattr(CheckCategories, "LOGGING", None),
    "network": getattr(CheckCategories, "NETWORKING", None),
    "identity": getattr(CheckCategories, "IAM", None),
}
_DEFAULT_CATEGORY = getattr(CheckCategories, "APPLICATION_SECURITY", CheckCategories.GENERAL_SECURITY)


def _severity(value: Any) -> Optional[Any]:
    """Translate a policies.json severity ("HIGH"/"MEDIUM"/"LOW") into checkov's Severity enum."""
    if not value:
        return None
    try:
        from checkov.common.bridgecrew.severities import Severities  # type: ignore

        key = str(value).upper()
        if key in Severities:
            return Severities[key]
    except Exception:
        # severity is optional metadata; never fail check loading because of it
        logger.debug("could not resolve severity %s", value)
    return None


def _guideline(rule: Dict[str, Any]) -> str:
    parts: List[str] = []
    description = rule.get("description")
    if description:
        parts.append(str(description))
    category = rule.get("category")
    if category:
        parts.append(f"Category: {category}.")
    unsafe = rule.get("unsafe")
    if unsafe:
        parts.append(f"Unsafe example: {unsafe}")
    safe = rule.get("safe")
    if safe:
        parts.append(f"Safe pattern: {safe}")
    return " ".join(parts)


class PolicyRuleCheck(BaseCheck):
    """One checkov check per policies.json rule.

    Mirrors the original ai_checks.py prototype: the rule's regex pattern is
    compiled with re.IGNORECASE and matched against the entity's content.
    """

    def __init__(self, rule: Dict[str, Any]) -> None:
        self.rule = rule
        self.pattern = re.compile(rule["pattern"], re.IGNORECASE)
        super().__init__(
            name=rule["name"],
            id=rule["id"],
            categories=(_CATEGORY_MAP.get(rule.get("category")) or _DEFAULT_CATEGORY,),
            supported_entities=list(ENTITY_TYPES),
            block_type="ai_skills_scan",
            guideline=_guideline(rule),
        )
        self.severity = _severity(rule.get("severity"))
        self.description = rule.get("description", "")

    def scan_entity_conf(self, conf: dict[str, Any], entity_type: str) -> CheckResult:
        if not isinstance(conf, dict):
            return CheckResult.UNKNOWN

        # ai_document manifests must opt in via "ai_scan_manifest": true,
        # exactly like the original ai_checks.py prototype
        if entity_type == MANIFEST_ENTITY and conf.get("ai_scan_manifest") is not True:
            return CheckResult.UNKNOWN

        content = conf.get("content")
        if not isinstance(content, str):
            return CheckResult.UNKNOWN

        match = self.pattern.search(content)
        if not match:
            return CheckResult.PASSED

        first_line = content.count("\n", 0, match.start()) + 1
        self.details.append(f"match on line {first_line}: {match.group(0)[:120]!r}")
        return CheckResult.FAILED


# load and register every rule; registration happens at import time, which is
# how built-in checkov checks register themselves as well
CHECKS: List[PolicyRuleCheck] = []
for _rule in RULES:
    _check = PolicyRuleCheck(_rule)
    registry.register(_check)
    CHECKS.append(_check)

ALL_CHECK_IDS = frozenset(check.id for check in CHECKS)
