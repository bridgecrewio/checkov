"""Fail when CodeQL reports error-level results on lines changed in a pull request.

Usage: codeql_changed_lines_check.py <unified-diff-file> <sarif-file>

The diff is expected to be produced with ``git diff --unified=0``.
Results outside the changed lines are ignored, so existing findings
elsewhere in the codebase do not affect the outcome.
"""
from __future__ import annotations

import json
import re
import sys
from typing import Any

HUNK_RE = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@")


def parse_changed_lines(diff_text: str) -> dict[str, set[int]]:
    changed: dict[str, set[int]] = {}
    current_file: str | None = None
    for line in diff_text.splitlines():
        if line.startswith("+++ "):
            path = line[4:].strip()
            current_file = None if path == "/dev/null" else path.removeprefix("b/")
            continue
        if current_file is None:
            continue
        match = HUNK_RE.match(line)
        if match:
            start = int(match.group(1))
            count = int(match.group(2)) if match.group(2) is not None else 1
            changed.setdefault(current_file, set()).update(range(start, start + count))
    return changed


def rule_default_levels(run: dict[str, Any]) -> dict[str, str]:
    """Map rule id to its default level. CodeQL usually omits ``level`` on results."""
    tool = run.get("tool", {})
    components = [tool.get("driver", {}), *tool.get("extensions", [])]
    levels = {}
    for component in components:
        for rule in component.get("rules", []):
            level = rule.get("defaultConfiguration", {}).get("level")
            if rule.get("id") and level:
                levels[rule["id"]] = level
    return levels


def result_level(result: dict[str, Any], default_levels: dict[str, str]) -> str:
    if "level" in result:
        return str(result["level"])
    rule_id = result.get("ruleId") or result.get("rule", {}).get("id")
    # SARIF default level is "warning" when neither the result nor the rule sets one
    return default_levels.get(rule_id, "warning")


def find_results_in_changed_lines(sarif: dict[str, Any], changed: dict[str, set[int]]) -> list[str]:
    findings = []
    for run in sarif.get("runs", []):
        default_levels = rule_default_levels(run)
        for result in run.get("results", []):
            if result_level(result, default_levels) != "error":
                continue
            locations = result.get("locations") or []
            if not locations:
                continue
            physical = locations[0].get("physicalLocation", {})
            uri = physical.get("artifactLocation", {}).get("uri")
            start_line = physical.get("region", {}).get("startLine")
            if uri is None or start_line is None:
                continue
            if start_line in changed.get(uri, set()):
                message = result.get("message", {}).get("text", "").splitlines()[0:1]
                message = message[0] if message else ""
                findings.append(f"{result.get('ruleId', '<unknown>')}  {uri}:{start_line}  {message}")
    return findings


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__)
        return 2
    with open(argv[1], encoding="utf-8") as diff_file:
        changed = parse_changed_lines(diff_file.read())
    with open(argv[2], encoding="utf-8") as sarif_file:
        sarif = json.load(sarif_file)

    findings = find_results_in_changed_lines(sarif, changed)
    if findings:
        print(f"CodeQL found {len(findings)} error-level result(s) on changed lines:")
        print("\n".join(findings))
        return 1
    print("No CodeQL error-level results on changed lines")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
