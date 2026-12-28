from __future__ import annotations

from typing import Any

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.kubernetes.base_container_check import (
    BaseK8sContainerCheck,
    POD_RESOURCES,
    SERVICE_RESOURCES,
)


class ReadinessProbe(BaseK8sContainerCheck):
    def __init__(self) -> None:
        name = "Readiness Probe Should be Configured"
        id = "CKV_K8S_9"
        categories = [CheckCategories.GENERAL_SECURITY]
        # init containers and jobs run to completion and do not need probes
        super().__init__(
            name=name,
            id=id,
            categories=categories,
            supported_resources=POD_RESOURCES + SERVICE_RESOURCES,
            container_types=("container",),
        )

    def scan_container_conf(self, conf: dict[str, Any]) -> CheckResult:
        spec, _ = self.extract_pod_spec(conf)
        if not spec or not spec.get("container"):
            return CheckResult.UNKNOWN
        container = spec["container"][0]
        if not isinstance(container, dict):
            return CheckResult.UNKNOWN
        if container.get("readiness_probe"):
            return CheckResult.PASSED
        self.evaluated_keys = ["spec/[0]/container/[0]"]
        return CheckResult.FAILED


check = ReadinessProbe()
