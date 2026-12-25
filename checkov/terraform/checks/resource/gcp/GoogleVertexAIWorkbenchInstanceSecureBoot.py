from __future__ import annotations

from typing import Any

from checkov.common.models.enums import CheckCategories
from checkov.terraform.checks.resource.base_resource_value_check import BaseResourceValueCheck


class GoogleVertexAIWorkbenchInstanceSecureBoot(BaseResourceValueCheck):
    def __init__(self) -> None:
        name = "Ensure Vertex AI Workbench instances have Secure Boot enabled"
        id = "CKV_GCP_147"
        supported_resources = ("google_workbench_instance",)
        categories = (CheckCategories.GENERAL_SECURITY,)
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def get_inspected_key(self) -> str:
        return "gce_setup/[0]/shielded_instance_config/[0]/enable_secure_boot"

    def get_expected_values(self) -> list[Any]:
        return [True, "true"]


check = GoogleVertexAIWorkbenchInstanceSecureBoot()
