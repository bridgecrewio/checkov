from __future__ import annotations

from typing import Any

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.common.util.type_forcers import force_list
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck

_OPERATOR_KEYS = (
    "equals",
    "not_equals",
    "starts_with",
    "ends_with",
    "not_starts_with",
    "not_ends_with",
)


class CloudtrailAdvancedEventSelectorManagement(BaseResourceCheck):
    def __init__(self) -> None:
        name = "Ensure CloudTrail advanced_event_selector retains Management events"
        id = "CKV_AWS_395"
        supported_resources = ("aws_cloudtrail",)
        categories = (CheckCategories.LOGGING,)
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def scan_resource_conf(self, conf: dict[str, list[Any]]) -> CheckResult:
        dynamic_blocks = conf.get("dynamic")
        if dynamic_blocks and any(
            isinstance(block, dict) and "advanced_event_selector" in block for block in force_list(dynamic_blocks)
        ):
            return CheckResult.UNKNOWN

        raw_selectors = conf.get("advanced_event_selector")
        if not raw_selectors:
            return CheckResult.UNKNOWN

        selectors = force_list(raw_selectors)
        reads_covered = False
        writes_covered = False

        for selector in selectors:
            if not isinstance(selector, dict):
                return CheckResult.UNKNOWN

            sel_reads, sel_writes = self._management_coverage(selector)
            reads_covered = reads_covered or sel_reads
            writes_covered = writes_covered or sel_writes
            if reads_covered and writes_covered:
                return CheckResult.PASSED

        return CheckResult.FAILED

    def get_evaluated_keys(self) -> list[str]:
        return ["advanced_event_selector"]

    @classmethod
    def _management_coverage(cls, selector: dict[str, Any]) -> tuple[bool, bool]:
        raw_field_selectors = selector.get("field_selector")
        if not raw_field_selectors:
            return False, False

        field_selectors = force_list(raw_field_selectors)
        if not field_selectors:
            return False, False

        has_management_category = False
        sel_reads = True
        sel_writes = True

        for field_selector in field_selectors:
            if not isinstance(field_selector, dict):
                return False, False

            field_name = cls._extract_single_str(field_selector.get("field"))
            if field_name is None:
                return False, False

            if field_name == "eventCategory":
                if cls._has_other_operators(field_selector, allowed="equals"):
                    return False, False
                values = cls._extract_values(field_selector.get("equals"))
                if not values or "Management" not in values:
                    return False, False
                has_management_category = True
            elif field_name == "readOnly":
                if cls._has_other_operators(field_selector, allowed="equals"):
                    return False, False
                values = cls._extract_values(field_selector.get("equals"))
                if not values:
                    return False, False

                has_true = False
                has_false = False
                for value in values:
                    if value == "true" or value is True:
                        has_true = True
                    elif value == "false" or value is False:
                        has_false = True
                    else:
                        return False, False

                sel_reads = sel_reads and has_true
                sel_writes = sel_writes and has_false
            elif field_name == "eventSource":
                if cls._has_other_operators(field_selector, allowed="not_equals"):
                    return False, False
                if cls._extract_values(field_selector.get("not_equals")) is None:
                    return False, False
            else:
                return False, False

        if not has_management_category:
            return False, False

        return sel_reads, sel_writes

    @staticmethod
    def _has_other_operators(field_selector: dict[str, Any], allowed: str) -> bool:
        for operator in _OPERATOR_KEYS:
            if operator == allowed:
                continue
            value = field_selector.get(operator)
            if value not in (None, [], [[]]):
                return True
        return False

    @staticmethod
    def _extract_single_str(raw: Any) -> str | None:
        if isinstance(raw, str):
            return raw
        if isinstance(raw, list) and len(raw) == 1 and isinstance(raw[0], str):
            return raw[0]
        return None

    @staticmethod
    def _extract_values(raw: Any) -> list[Any] | None:
        if raw is None:
            return None
        items = raw if isinstance(raw, list) else [raw]
        flattened: list[Any] = []
        for item in items:
            if isinstance(item, list):
                for inner in item:
                    if isinstance(inner, (str, bool)):
                        flattened.append(inner)
                    else:
                        return None
            elif isinstance(item, (str, bool)):
                flattened.append(item)
            else:
                return None
        return flattened


check = CloudtrailAdvancedEventSelectorManagement()
