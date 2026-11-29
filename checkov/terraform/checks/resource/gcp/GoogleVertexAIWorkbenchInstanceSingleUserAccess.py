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


class GoogleVertexAIWorkbenchInstanceSingleUserAccess(BaseResourceCheck):
    def __init__(self) -> None:
        name = "Ensure Vertex AI Workbench instances do not use single user JupyterLab access mode"
        id = "CKV_GCP_150"
        supported_resources = ("google_workbench_instance",)
        categories = (CheckCategories.IAM,)
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def scan_resource_conf(self, conf: dict[str, list[Any]]) -> CheckResult:
        self.evaluated_keys = ["gce_setup/[0]/metadata"]
        metadata = get_metadata(conf)
        if str(metadata.get("proxy-mode")).lower() == "mail" or metadata.get("proxy-user-mail"):
            return CheckResult.FAILED
        return CheckResult.PASSED


check = GoogleVertexAIWorkbenchInstanceSingleUserAccess()
