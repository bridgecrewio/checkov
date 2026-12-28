from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.kubernetes.base_container_check import BaseK8sContainerCheck


class DangerousGitSync(BaseK8sContainerCheck):

    def __init__(self):
        name = "Do not admit privileged containers"
        id = "CKV_K8S_159"
        categories = [CheckCategories.GENERAL_SECURITY]
        super().__init__(name=name, id=id, categories=categories)

    def scan_container_conf(self, conf) -> CheckResult:
        spec = conf.get('spec', [None])[0]
        if not spec:
            return CheckResult.UNKNOWN

        evaluated_keys_path = "spec"

        if spec.get("container"):
            containers = spec.get("container")

            for idx, container in enumerate(containers):
                if not isinstance(container, dict):
                    return CheckResult.UNKNOWN
                if container.get("env"):
                    for env in container.get("env"):
                        if env.get("name") == ["GITSYNC_GIT"]:
                            self.evaluated_keys = [
                                f'{evaluated_keys_path}/[0]/container/[{idx}]/env']
                            return CheckResult.FAILED
        return CheckResult.PASSED


check = DangerousGitSync()
