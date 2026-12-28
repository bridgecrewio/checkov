from __future__ import annotations

from abc import abstractmethod
from collections.abc import Iterable
from typing import Any

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck

POD_RESOURCES = ("kubernetes_pod", "kubernetes_pod_v1")
SERVICE_RESOURCES = (
    "kubernetes_deployment",
    "kubernetes_deployment_v1",
    "kubernetes_daemonset",
    "kubernetes_daemon_set_v1",
    "kubernetes_stateful_set",
    "kubernetes_stateful_set_v1",
    "kubernetes_replication_controller",
    "kubernetes_replication_controller_v1",
)
JOB_RESOURCES = (
    "kubernetes_job",
    "kubernetes_job_v1",
    "kubernetes_cron_job",
    "kubernetes_cron_job_v1",
)


def _first_block(conf: Any, name: str) -> dict[str, Any] | None:
    block = conf.get(name) if isinstance(conf, dict) else None
    return block[0] if isinstance(block, list) and block and isinstance(block[0], dict) else None


class BaseK8sContainerCheck(BaseResourceCheck):
    """Runs a container check for every container of every workload resource.

    The check sees one container at a time as a plain pod, so it needs no knowledge about templates.
    """

    def __init__(
        self,
        name: str,
        id: str,
        categories: list[CheckCategories],
        supported_resources: Iterable[str] = POD_RESOURCES + SERVICE_RESOURCES + JOB_RESOURCES,
        container_types: tuple[str, ...] = ("container", "init_container"),
    ) -> None:
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)
        self.container_types = container_types

    @staticmethod
    def extract_pod_spec(conf: dict[str, Any]) -> tuple[dict[str, Any] | None, str]:
        spec, path = _first_block(conf, "spec"), "spec"
        for name in ("job_template", "template"):
            block = _first_block(spec, name)
            if block is not None:
                spec, path = _first_block(block, "spec"), f"{path}/[0]/{name}/[0]/spec"
        return spec, path

    def scan_resource_conf(self, conf: dict[str, Any]) -> CheckResult:
        spec, path = self.extract_pod_spec(conf)
        if spec is None or not any(spec.get(container_type) for container_type in self.container_types):
            return self.scan_container_conf(conf)

        results = set()
        for container_type in self.container_types:
            for idx, container in enumerate(spec.get(container_type) or []):
                self.evaluated_keys = []
                result = self.scan_container_conf({"spec": [{**spec, "container": [container]}]})
                if result == CheckResult.FAILED:
                    self.evaluated_keys = [
                        key.replace("spec/[0]/container/[0]", f"{path}/[0]/{container_type}/[{idx}]", 1)
                        for key in self.evaluated_keys
                    ]
                    return result
                results.add(result)
        return CheckResult.PASSED if CheckResult.PASSED in results else CheckResult.UNKNOWN

    @abstractmethod
    def scan_container_conf(self, conf: dict[str, Any]) -> CheckResult:
        """Return the result for a pod with exactly one container."""
