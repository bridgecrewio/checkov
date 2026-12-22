from __future__ import annotations

from typing import Any, List

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck


class CodebuildHasLogs(BaseResourceCheck):
    def __init__(self) -> None:
        """
        NIST.800-53.r5 AC-2(12), NIST.800-53.r5 AC-2(4), NIST.800-53.r5 AC-4(26), NIST.800-53.r5 AC-6(9),
        NIST.800-53.r5 AU-10, NIST.800-53.r5 AU-12, NIST.800-53.r5 AU-2, NIST.800-53.r5 AU-3, NIST.800-53.r5 AU-6(3),
        NIST.800-53.r5 AU-6(4), NIST.800-53.r5 AU-9(7), NIST.800-53.r5 CA-7, NIST.800-53.r5 SC-7(9),
        NIST.800-53.r5 SI-3(8), NIST.800-53.r5 SI-4, NIST.800-53.r5 SI-4(20), NIST.800-53.r5 SI-7(8)
        CodeBuild project environments should have a logging configuration
        """
        name = "Ensure CodeBuild project environments have a logging configuration"
        id = "CKV_AWS_314"
        supported_resources = ('aws_codebuild_project',)
        categories = (CheckCategories.LOGGING,)
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def scan_resource_conf(self, conf: dict[str, list[Any]]) -> CheckResult:
        logs_config = conf.get('logs_config')
        if logs_config and isinstance(logs_config, list):
            logs = logs_config[0]
            if isinstance(logs, dict):
                if logs.get("cloudwatch_logs") or logs.get("s3_logs"):
                    # defaults of the AWS provider: CloudWatch logs are on, S3 logs are off
                    cloudwatch_status = self._get_status(logs.get("cloudwatch_logs"), default="ENABLED")
                    s3_status = self._get_status(logs.get("s3_logs"), default="DISABLED")
                    if cloudwatch_status == "DISABLED" and s3_status == "DISABLED":
                        return CheckResult.FAILED
                    return CheckResult.PASSED
        return CheckResult.FAILED

    @staticmethod
    def _get_status(block: Any, default: str) -> Any:
        if isinstance(block, list) and block:
            block = block[0]
        if not isinstance(block, dict):
            return default
        status = block.get("status")
        if isinstance(status, list) and status:
            status = status[0]
        return status or default

    def get_evaluated_keys(self) -> List[str]:
        return [
            "logs_config/[0]/cloudwatch_logs/[0]/status",
            "logs_config/[0]/s3_logs/[0]/status",
        ]


check = CodebuildHasLogs()
