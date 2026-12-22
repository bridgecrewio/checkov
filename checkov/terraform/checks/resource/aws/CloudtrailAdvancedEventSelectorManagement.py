from __future__ import annotations

import json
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
_ALLOWED_MANAGEMENT_EVENT_SOURCE_EXCLUSIONS = frozenset(
    {
        "kms.amazonaws.com",
        "rdsdata.amazonaws.com",
    }
)


class CloudtrailAdvancedEventSelectorManagement(BaseResourceCheck):
    def __init__(self) -> None:
        name = "Ensure CloudTrail advanced_event_selector retains Management events"
        id = "CKV_AWS_395"
        supported_resources = ("aws_cloudtrail",)
        categories = (CheckCategories.LOGGING,)
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def scan_resource_conf(self, conf: dict[str, list[Any]]) -> CheckResult:
        raw_selectors = conf.get("advanced_event_selector")
        if not raw_selectors:
            return CheckResult.UNKNOWN

        selectors = force_list(raw_selectors)
        reads_covered = False
        writes_covered = False
        reads_unknown = False
        writes_unknown = False

        if self._has_dynamic_block(conf, "advanced_event_selector"):
            all_templates, has_opaque_active = self._extract_dynamic_templates(conf, "advanced_event_selector")
            selectors = [s for s in selectors if not any(s == tmpl for tmpl in all_templates)]
            # If no static selectors exist, an empty dynamic for_each keeps CloudTrail's
            # default Management logging; return UNKNOWN instead of failing on the template.
            if not selectors:
                return CheckResult.UNKNOWN
            if has_opaque_active:
                reads_unknown = True
                writes_unknown = True
            for tmpl in all_templates:
                if not isinstance(tmpl, dict):
                    reads_unknown = True
                    writes_unknown = True
                    continue
                t_reads, t_writes, t_reads_unk, t_writes_unk = self._management_coverage(tmpl)
                reads_unknown = reads_unknown or t_reads or t_reads_unk
                writes_unknown = writes_unknown or t_writes or t_writes_unk

        for selector in selectors:
            if not isinstance(selector, dict):
                reads_unknown = True
                writes_unknown = True
                continue

            sel_reads, sel_writes, sel_reads_unk, sel_writes_unk = self._management_coverage(selector)
            reads_covered = reads_covered or sel_reads
            writes_covered = writes_covered or sel_writes
            reads_unknown = reads_unknown or sel_reads_unk
            writes_unknown = writes_unknown or sel_writes_unk
            if reads_covered and writes_covered:
                return CheckResult.PASSED

        if (reads_covered or reads_unknown) and (writes_covered or writes_unknown):
            return CheckResult.UNKNOWN
        return CheckResult.FAILED

    def get_evaluated_keys(self) -> list[str]:
        return ["advanced_event_selector"]

    def _management_coverage(self, selector: dict[str, Any]) -> tuple[bool, bool, bool, bool]:
        has_dynamic_field = self._has_dynamic_block(selector, "field_selector")
        raw_field_selectors = selector.get("field_selector")
        if not raw_field_selectors:
            return False, False, has_dynamic_field, has_dynamic_field

        field_selectors = force_list(raw_field_selectors)
        if has_dynamic_field:
            all_field_templates, _ = self._extract_dynamic_templates(selector, "field_selector")
            field_selectors = [fs for fs in field_selectors if not any(fs == tmpl for tmpl in all_field_templates)]

        has_management_category = False
        sel_reads = True
        sel_writes = True
        sel_unknown = False

        for field_selector in field_selectors:
            if not isinstance(field_selector, dict):
                if self._is_variable_dependant(field_selector):
                    sel_unknown = True
                    continue
                return False, False, False, False

            raw_field = field_selector.get("field")
            if self._contains_variable(raw_field):
                sel_unknown = True
                continue

            field_name = self._extract_single_str(raw_field)
            if field_name is None:
                return False, False, False, False

            if field_name == "eventCategory":
                if self._has_other_operators(field_selector, allowed="equals"):
                    return False, False, False, False
                raw_equals = field_selector.get("equals")
                if self._contains_variable(raw_equals):
                    sel_unknown = True
                    continue
                values = self._extract_values(raw_equals)
                if values != ["Management"]:
                    return False, False, False, False
                has_management_category = True
            elif field_name == "readOnly":
                if self._has_other_operators(field_selector, allowed="equals"):
                    return False, False, False, False
                raw_equals = field_selector.get("equals")
                if self._contains_variable(raw_equals):
                    sel_unknown = True
                    continue
                values = self._extract_values(raw_equals)
                if not values:
                    return False, False, False, False

                has_true = False
                has_false = False
                for value in values:
                    if value == "true" or value is True:
                        has_true = True
                    elif value == "false" or value is False:
                        has_false = True
                    else:
                        return False, False, False, False

                sel_reads = sel_reads and has_true
                sel_writes = sel_writes and has_false
            elif field_name == "eventSource":
                if self._has_other_operators(field_selector, allowed="not_equals"):
                    return False, False, False, False
                raw_not_equals = field_selector.get("not_equals")
                if self._contains_variable(raw_not_equals):
                    sel_unknown = True
                    continue
                values = self._extract_values(raw_not_equals)
                if not values or any(v not in _ALLOWED_MANAGEMENT_EVENT_SOURCE_EXCLUSIONS for v in values):
                    return False, False, False, False
            else:
                return False, False, False, False

        if sel_unknown or has_dynamic_field:
            return False, False, sel_reads, sel_writes
        if not has_management_category:
            return False, False, False, False

        return sel_reads, sel_writes, False, False

    def _contains_variable(self, raw: Any) -> bool:
        if isinstance(raw, list):
            return any(self._contains_variable(item) for item in raw)
        return self._is_variable_dependant(raw)

    @classmethod
    def _has_dynamic_block(cls, conf: dict[str, Any], block_name: str) -> bool:
        dynamic_blocks = conf.get("dynamic")
        if not dynamic_blocks:
            return False
        for block in force_list(dynamic_blocks):
            parsed = cls._parse_dynamic_block(block)
            if parsed is not None and block_name in parsed:
                return True
        return False

    @classmethod
    def _extract_dynamic_templates(cls, conf: dict[str, Any], block_name: str) -> tuple[list[Any], bool]:
        # Note: Checkov's HCL2 parser/renderer collapses unresolved `for_each = var.*`
        # to `for_each: []` alongside `default = []`, so we cannot distinguish known-empty
        # collections from unresolved variable collections at check time.
        dynamic_blocks = conf.get("dynamic")
        if not dynamic_blocks:
            return [], False
        all_templates: list[Any] = []
        has_opaque_active = False
        for block in force_list(dynamic_blocks):
            parsed = cls._parse_dynamic_block(block)
            if parsed is None or block_name not in parsed:
                continue
            entry = parsed[block_name]
            extracted: list[Any]
            if isinstance(entry, dict) and "content" in entry:
                content = entry["content"]
                extracted = content if isinstance(content, list) else [content]
            elif isinstance(entry, list):
                extracted = entry
            else:
                extracted = [entry]
            if not extracted:
                has_opaque_active = True
            all_templates.extend(extracted)
        if not all_templates:
            has_opaque_active = True
        return all_templates, has_opaque_active

    @staticmethod
    def _parse_dynamic_block(block: Any) -> dict[str, Any] | None:
        if isinstance(block, str):
            try:
                loaded = json.loads(block)
            except ValueError:
                return None
            return loaded if isinstance(loaded, dict) else None
        return block if isinstance(block, dict) else None

    @staticmethod
    def _has_other_operators(field_selector: dict[str, Any], allowed: str) -> bool:
        for operator in _OPERATOR_KEYS:
            if operator == allowed:
                continue
            for item in force_list(field_selector.get(operator)):
                if isinstance(item, list):
                    if any(inner is not None for inner in item):
                        return True
                elif item is not None:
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
                    elif inner is not None:
                        return None
            elif isinstance(item, (str, bool)):
                flattened.append(item)
            elif item is not None:
                return None
        return flattened


check = CloudtrailAdvancedEventSelectorManagement()
