from __future__ import annotations

from typing import Any

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.kubernetes.checks.resource.base_spec_check import BaseK8Check


class WildcardRoles(BaseK8Check):
    # CIS-1.6 5.1.3
    def __init__(self) -> None:
        name = "Minimize wildcard use in Roles and ClusterRoles"
        id = "CKV_K8S_49"
        categories = (CheckCategories.KUBERNETES,)
        supported_kind = ('Role', 'ClusterRole',)
        super().__init__(name=name, id=id, categories=categories, supported_entities=supported_kind)

    def scan_spec_conf(self, conf: dict[str, Any]) -> CheckResult:
        rules = conf.get("rules")
        if isinstance(rules, list):
            for rule in rules:
                if not isinstance(rule, dict):
                    continue
                for key in ("apiGroups", "resources", "verbs"):
                    values = rule.get(key)
                    if isinstance(values, list) and any(isinstance(s, str) and "*" in s for s in values):
                        return CheckResult.FAILED

        return CheckResult.PASSED


check = WildcardRoles()
