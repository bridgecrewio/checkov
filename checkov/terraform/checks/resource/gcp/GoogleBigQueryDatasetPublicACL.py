from __future__ import annotations

from typing import Any

from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck
from checkov.common.models.enums import CheckResult, CheckCategories

ALLOWED_ACCESS_TYPES = (
    "user_by_email",
    "group_by_email",
    "domain",
    "view",
    "routine",
    "dataset",
    "iam_member",
    "special_group",
)

PUBLIC_ACCESS_GROUPS = (
    ["allAuthenticatedUsers"],
    ["allUsers"],
)


class GoogleBigQueryDatasetPublicACL(BaseResourceCheck):
    def __init__(self) -> None:
        name = "Ensure that BigQuery datasets are not anonymously or publicly accessible"
        id = "CKV_GCP_15"
        supported_resources = ("google_bigquery_dataset",)
        categories = (CheckCategories.GENERAL_SECURITY,)
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def scan_resource_conf(self, conf: dict[str, list[Any]]) -> CheckResult:
        """
            Looks for ACL configuration at bigquery_dataset:
            https://www.terraform.io/docs/providers/google/r/bigquery_dataset.html#access
        :param conf: bigquery_dataset configuration
        :return: <CheckResult>
        """
        if "access" in conf.keys():
            for idx, access in enumerate(conf["access"]):
                for key in ("special_group", "iam_member"):
                    if access.get(key) in PUBLIC_ACCESS_GROUPS:
                        self.evaluated_keys = [f'access/[{idx}]/{key}']
                        return CheckResult.FAILED
                # access block with only the role key found in the statefile
                # when manually adding "allUsers" to the dataset
                if not any(key in access for key in ALLOWED_ACCESS_TYPES):
                    self.evaluated_keys = [f'access/[{idx}]']
                    return CheckResult.FAILED
            self.evaluated_keys = ['access']
        return CheckResult.PASSED


check = GoogleBigQueryDatasetPublicACL()
