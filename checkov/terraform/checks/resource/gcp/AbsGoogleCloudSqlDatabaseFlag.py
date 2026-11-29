from __future__ import annotations

from typing import Any, Optional, Sequence

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck


class AbsGoogleCloudSqlDatabaseFlag(BaseResourceCheck):
    """
    Evaluates a single database flag of a google_sql_database_instance for one database engine.

    :param database_engine: substring of database_version the check applies to, e.g. "POSTGRES", "MYSQL", "SQLSERVER"
    :param flag_name: name of the database flag
    :param allowed_values: values that pass; None means any value passes as long as the flag is set
    :param forbidden: when True the check fails if the flag is set at all (allowed_values is ignored)
    :param missing_flag_result: result when the flag is not set
    """

    def __init__(
        self,
        name: str,
        id: str,
        database_engine: str,
        flag_name: str,
        allowed_values: Optional[Sequence[str]] = None,
        forbidden: bool = False,
        missing_flag_result: CheckResult = CheckResult.FAILED,
        categories: Sequence[CheckCategories] = (CheckCategories.GENERAL_SECURITY,),
    ) -> None:
        super().__init__(name=name, id=id, categories=categories, supported_resources=("google_sql_database_instance",))
        self.database_engine = database_engine
        self.flag_name = flag_name
        self.allowed_values = [str(v).lower() for v in allowed_values] if allowed_values is not None else None
        self.forbidden = forbidden
        self.missing_flag_result = missing_flag_result

    def scan_resource_conf(self, conf: dict[str, list[Any]]) -> CheckResult:
        database_version = conf.get("database_version")
        if not database_version or not isinstance(database_version[0], str):
            return CheckResult.UNKNOWN
        if self.database_engine not in database_version[0]:
            return CheckResult.UNKNOWN

        self.evaluated_keys = ["database_version", "settings/[0]/database_flags"]
        settings = conf.get("settings")
        flags: list[Any] = []
        if settings and isinstance(settings[0], dict):
            flags = settings[0].get("database_flags") or []
            if flags and isinstance(flags[0], list):
                # 'database_flags': [[{'name': '<key>', 'value': '<value>'}, ...]]
                flags = flags[0]
            else:
                # 'database_flags': [{'name': ['<key>'], 'value': ['<value>']}, ...]
                flags = [
                    {key: flag[key][0] for key in ("name", "value") if isinstance(flag.get(key), list) and flag[key]}
                    for flag in flags
                    if isinstance(flag, dict)
                ]

        for flag in flags:
            if not isinstance(flag, dict) or flag.get("name") != self.flag_name:
                continue
            if self.forbidden:
                return CheckResult.FAILED
            if self.allowed_values is None:
                return CheckResult.PASSED
            return CheckResult.PASSED if str(flag.get("value")).lower() in self.allowed_values else CheckResult.FAILED

        return self.missing_flag_result
