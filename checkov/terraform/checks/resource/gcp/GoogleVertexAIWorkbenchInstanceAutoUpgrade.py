from __future__ import annotations

from typing import Any

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck


def get_metadata(conf: dict[str, list[Any]]) -> dict[str, Any]:
    gce_setup = conf.get("gce_setup")
    if not gce_setup or not isinstance(gce_setup[0], dict):
        return {}
    metadata = gce_setup[0].get("metadata")
    if metadata and isinstance(metadata[0], dict):
        return metadata[0]
    return {}


class GoogleVertexAIWorkbenchInstanceAutoUpgrade(BaseResourceCheck):
    def __init__(self) -> None:
        name = "Ensure Vertex AI Workbench instances have automatic upgrades enabled"
        id = "CKV_GCP_149"
        supported_resources = ("google_workbench_instance",)
        categories = (CheckCategories.GENERAL_SECURITY,)
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def scan_resource_conf(self, conf: dict[str, list[Any]]) -> CheckResult:
        self.evaluated_keys = ["gce_setup/[0]/metadata"]
        schedule = get_metadata(conf).get("notebook-upgrade-schedule")
        return CheckResult.PASSED if isinstance(schedule, str) and schedule.strip() else CheckResult.FAILED


check = GoogleVertexAIWorkbenchInstanceAutoUpgrade()
