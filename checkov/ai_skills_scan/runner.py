from __future__ import annotations

import fnmatch
import logging
import os
from typing import Any, Dict, List, Optional, Tuple

from checkov.ai_skills_scan.parser import parse_file
from checkov.common.bridgecrew.check_type import CheckType
from checkov.common.models.enums import CheckResult
from checkov.common.output.record import Record
from checkov.common.output.report import Report
from checkov.common.runners.base_runner import BaseRunner, filter_ignored_paths
from checkov.common.util.file_utils import safe_relpath
from checkov.common.util.suppression import collect_suppressions_for_context
from checkov.runner_filter import RunnerFilter

logger = logging.getLogger(__name__)


class Runner(BaseRunner):
    """Scans AI agent skill files, instruction documents, agent configuration
    files, ai_document manifests and agent-related scripts for security and
    safety misconfigurations.

    Framework name: ai_skills_scan
    """

    check_type = CheckType.AI_SKILLS_SCAN  # noqa: CCE003

    def __init__(self) -> None:
        super().__init__(
            file_extensions=[
                ".md", ".mdc", ".markdown", ".txt", ".json", ".yaml", ".yml",
                ".sh", ".bash", ".zsh", ".py", ".ps1", ".psm1", ".bat", ".cmd",
                ".js", ".mjs", ".cjs", ".ts", ".rb", ".pl", ".pm", ".php", ".lua",
            ],
            file_names=[".cursorrules", ".clinerules", "SKILL.md", "AGENTS.md", "CLAUDE.md", "mcp.json"],
        )
        self.report: Optional[Report] = None

    def require_external_checks(self) -> bool:
        return False

    def import_registry(self):
        from checkov.ai_skills_scan.checks.registry import registry

        return registry

    def _relative_path(self, file_path: str, root_folder: Optional[str]) -> str:
        try:
            if root_folder:
                return safe_relpath(file_path, root_folder)
            return os.path.relpath(file_path)
        except Exception:
            return os.path.basename(file_path)

    @staticmethod
    def _is_excluded(file_path: str, root_folder: Optional[str], excluded_paths: List[str]) -> bool:
        if not excluded_paths:
            return False
        base_name = os.path.basename(file_path)
        rel_path = ""
        if root_folder:
            try:
                rel_path = os.path.relpath(file_path, root_folder)
            except ValueError:
                rel_path = ""
        for pattern in excluded_paths:
            if fnmatch.fnmatch(base_name, pattern):
                return True
            if rel_path and fnmatch.fnmatch(rel_path, pattern):
                return True
            if fnmatch.fnmatch(file_path, pattern):
                return True
        return False

    def run(
        self,
        root_folder: Optional[str] = None,
        external_checks_dir: Optional[List[str]] = None,
        files: Optional[List[str]] = None,
        runner_filter: Optional[RunnerFilter] = None,
        collect_skip_comments: bool = True,
    ) -> Report | List[Report]:
        runner_filter = runner_filter or RunnerFilter()
        registry = self.import_registry()
        self.report = Report(self.check_type)

        if not files and not root_folder:
            logger.debug("No resources to scan.")
            return self.report

        if external_checks_dir:
            for directory in external_checks_dir:
                registry.load_external_checks(directory)

        candidate_files: List[str] = []
        if files:
            candidate_files = [f for f in files]
        if root_folder:
            for root, d_names, f_names in os.walk(root_folder):
                # let checkov filter out ignored directories (node_modules, .git, ...)
                filter_ignored_paths(root, d_names, runner_filter.excluded_paths, self.included_paths())
                for f_name in f_names:
                    file_path = os.path.join(root, f_name)
                    if self._is_excluded(file_path, root_folder, runner_filter.excluded_paths):
                        continue
                    candidate_files.append(file_path)

        for file_path in candidate_files:
            try:
                parsed = parse_file(file_path)
            except ValueError as e:
                logger.warning("Skipping unparseable agent configuration file %s: %s", file_path, e)
                if hasattr(self.report, "parsing_errors"):
                    self.report.parsing_errors.append(self._relative_path(file_path, root_folder))
                continue
            except Exception:
                logger.exception("Error while parsing file %s", file_path)
                continue
            if not parsed:
                continue

            definition, definitions_raw = parsed
            skipped_checks = collect_suppressions_for_context(definitions_raw) if collect_skip_comments else []
            results = registry.scan(file_path, definition, skipped_checks, runner_filter)
            self.add_results_to_report(
                report=self.report,
                file_path=file_path,
                definition=definition,
                definitions_raw=definitions_raw,
                results=results,
                root_folder=root_folder,
            )

        return self.report

    def add_results_to_report(
        self,
        report: Report,
        file_path: str,
        definition: Dict[str, Any],
        definitions_raw: List[Tuple[int, str]],
        results: Dict[Any, Any],
        root_folder: Optional[str] = None,
    ) -> None:
        conf = next(iter(definition.values()), {})
        start = int(conf.get("__startline__", 1) or 1)
        end = int(conf.get("__endline__", len(definitions_raw)) or len(definitions_raw))
        rel_path = self._relative_path(file_path, root_folder)

        for check, result in results.items():
            if not isinstance(result, dict):
                continue
            check_result = {
                "result": result.get("result", CheckResult.UNKNOWN),
                "evaluated_keys": result.get("evaluated_keys") or [],
            }
            if result.get("suppress_comment"):
                check_result["suppress_comment"] = result["suppress_comment"]

            record = Record(
                check_id=check.id,
                bc_check_id=check.bc_id,
                check_name=check.name,
                check_result=check_result,
                code_block=definitions_raw,
                file_path=f"/{rel_path}",
                file_line_range=[start, end],
                resource=rel_path,
                evaluations=None,
                check_class=check.__class__.__module__,
                file_abs_path=os.path.abspath(file_path),
                entity_tags=None,
                severity=check.severity,
                details=list(getattr(check, "details", None) or []),
            )
            record.set_guideline(check.guideline)
            report.add_record(record)
