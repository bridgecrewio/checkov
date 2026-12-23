from __future__ import annotations

from typing import Any

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.common.util.data_structures_utils import find_in_dict
from checkov.kubernetes.checks.resource.base_spec_check import BaseK8Check
from checkov.common.util.type_forcers import force_list


class Seccomp(BaseK8Check):

    def __init__(self) -> None:
        # CIS-1.5 5.7.2
        name = "Ensure that the seccomp profile is set to docker/default or runtime/default"
        id = "CKV_K8S_31"
        # Location: Pod.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod
        # Location: CronJob.spec.jobTemplate.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod
        # Location: *.spec.template.metadata.annotations.seccomp.security.alpha.kubernetes.io/pod
        # Location: *.spec.securityContext.seccompProfile.type
        supported_kind = ('Pod', 'Deployment', 'DaemonSet', 'StatefulSet', 'ReplicaSet', 'ReplicationController', 'Job', 'CronJob')
        categories = (CheckCategories.KUBERNETES,)
        super().__init__(name=name, id=id, categories=categories, supported_entities=supported_kind)

    def scan_spec_conf(self, conf: dict[str, Any]) -> CheckResult:
        metadata = {}

        if conf['kind'] == 'Pod':
            pod_spec = conf.get("spec")
        elif conf['kind'] == 'CronJob':
            pod_spec = find_in_dict(input_dict=conf, key_path="spec/jobTemplate/spec/template/spec")
        else:
            pod_spec = find_in_dict(input_dict=conf, key_path="spec/template/spec")

        if isinstance(pod_spec, dict):
            result = self._check_seccomp_profiles(pod_spec)
            if result:
                return result

        if conf['kind'] == 'Pod':
            if "metadata" in conf:
                metadata = conf["metadata"]
        elif conf['kind'] in ['Deployment', 'StatefulSet', 'DaemonSet', 'Job', 'ReplicaSet']:
            metadata = find_in_dict(input_dict=conf, key_path="spec/template/metadata")
            if not metadata and "metadata" in conf:
                metadata = conf["metadata"]
        elif conf['kind'] == 'CronJob':
            inner_template = find_in_dict(input_dict=conf, key_path="spec/jobTemplate/spec/template")
            if inner_template and isinstance(inner_template, dict):
                if "spec" in inner_template:
                    inner_spec = inner_template["spec"]
                    if "metadata" in inner_spec:
                        metadata = inner_spec["metadata"]
                if "metadata" in inner_template:
                    metadata = inner_template["metadata"]

        else:
            inner_metadata = find_in_dict(input_dict=conf, key_path="spec/template/metadata")
            metadata = inner_metadata if inner_metadata else metadata

        if metadata:
            if metadata.get('annotations'):
                for annotation in force_list(metadata["annotations"]):
                    for key in annotation:
                        if "seccomp.security.alpha.kubernetes.io/pod" in key:
                            if "docker/default" in annotation[key] or "runtime/default" in annotation[key]:
                                return CheckResult.PASSED
        return CheckResult.FAILED

    def _check_seccomp_profiles(self, pod_spec: dict[str, Any]) -> CheckResult | None:
        """Returns None if the seccompProfile fields don't decide the result"""
        pod_profile = find_in_dict(pod_spec, "securityContext/seccompProfile/type")
        containers = force_list(pod_spec.get("containers") or []) + force_list(pod_spec.get("initContainers") or [])
        profiles = [pod_profile]
        if containers:
            # a container-level profile overrides the pod-level one
            profiles = [
                find_in_dict(container, "securityContext/seccompProfile/type") or pod_profile
                for container in containers
            ]
        if any(profile and profile != "RuntimeDefault" for profile in profiles):
            return CheckResult.FAILED
        if all(profiles):
            return CheckResult.PASSED
        return None


check = Seccomp()
