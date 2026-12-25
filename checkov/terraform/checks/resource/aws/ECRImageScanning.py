from __future__ import annotations

import re
from typing import Any

from checkov.common.graph.graph_builder import CustomAttributes
from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.common.util.type_forcers import force_list
from checkov.terraform.checks.resource.base_resource_value_check import BaseResourceValueCheck


class ECRImageScanning(BaseResourceValueCheck):
    def __init__(self):
        name = "Ensure ECR image scanning on push is enabled"
        id = "CKV_AWS_163"
        supported_resources = ['aws_ecr_repository']
        categories = [CheckCategories.GENERAL_SECURITY]
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def _matches_filter(self, filter_value: str, repository_name: str) -> bool:
        # https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning-filters.html
        if "*" not in filter_value:
            return filter_value in repository_name
        pattern = ".*".join(re.escape(part) for part in filter_value.split("*"))
        return re.fullmatch(pattern, repository_name) is not None

    def scan_resource_conf(self, conf: dict[str, list[Any]]) -> CheckResult:
        repository_name = conf.get("name", [None])[0]

        # aws_ecr_registry_scanning_configuration doesn't reference repositories, so search the whole graph
        registry_scanning_configurations = [
            g for g in self.graph.nodes()
            if g[1].get(CustomAttributes.RESOURCE_TYPE) == "aws_ecr_registry_scanning_configuration"
        ] if self.graph else []

        if isinstance(repository_name, str):
            for registry_scanning_configuration in registry_scanning_configurations:
                for rule in force_list(registry_scanning_configuration[1].get("rule") or []):
                    if not isinstance(rule, dict) or rule.get("scan_frequency") not in ("SCAN_ON_PUSH", "CONTINUOUS_SCAN"):
                        continue
                    # registry-level scanning applies only to repositories matching one of the filters
                    for repository_filter in force_list(rule.get("repository_filter") or []):
                        filter_value = repository_filter.get("filter") if isinstance(repository_filter, dict) else None
                        if isinstance(filter_value, str) and self._matches_filter(filter_value, repository_name):
                            return CheckResult.PASSED

        return super().scan_resource_conf(conf)

    def get_inspected_key(self):
        return "image_scanning_configuration/[0]/scan_on_push"


check = ECRImageScanning()
