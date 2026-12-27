import pytest

from checkov.common.models.enums import CheckResult
from checkov.terraform.checks.resource.kubernetes.base_container_check import (
    JOB_RESOURCES,
    POD_RESOURCES,
    SERVICE_RESOURCES,
)
from checkov.terraform.checks.resource.kubernetes.CPULimits import check as cpu_limits
from checkov.terraform.checks.resource.kubernetes.LivenessProbe import check as liveness_probe
from checkov.terraform.checks.resource.kubernetes.PrivilegedContainer import check as privileged

GOOD = {"name": ["ok"], "security_context": [{"privileged": [False]}], "resources": [{"limits": [{"cpu": "1"}]}]}
BAD = {"name": ["bad"], "security_context": [{"privileged": [True]}]}


def _resource(resource_type, spec):
    if resource_type in POD_RESOURCES:
        return {"spec": [spec]}, "spec"
    template = {"template": [{"spec": [spec]}]}
    if "cron_job" in resource_type:
        return {"spec": [{"job_template": [{"spec": [template]}]}]}, (
            "spec/[0]/job_template/[0]/spec/[0]/template/[0]/spec"
        )
    return {"spec": [template]}, "spec/[0]/template/[0]/spec"


@pytest.mark.parametrize("container_type", ["container", "init_container"])
@pytest.mark.parametrize("resource_type", POD_RESOURCES + SERVICE_RESOURCES + JOB_RESOURCES)
def test_bad_container_is_found_everywhere(resource_type, container_type):
    assert resource_type in privileged.supported_entities
    conf, _ = _resource(resource_type, {"container": [GOOD]})
    assert privileged.scan_resource_conf(conf) == CheckResult.PASSED

    spec = {"container": [GOOD]}
    spec[container_type] = spec.get(container_type, []) + [BAD]
    conf, path = _resource(resource_type, spec)
    assert privileged.scan_resource_conf(conf) == CheckResult.FAILED
    idx = len(spec[container_type]) - 1
    assert privileged.evaluated_keys == [f"{path}/[0]/{container_type}/[{idx}]/security_context/[0]/privileged"]


def test_second_container_is_checked():
    assert cpu_limits.scan_resource_conf({"spec": [{"container": [GOOD]}]}) == CheckResult.PASSED
    assert cpu_limits.scan_resource_conf({"spec": [{"container": [GOOD, BAD]}]}) == CheckResult.FAILED


def test_probes_are_not_required_for_jobs_and_init_containers():
    assert not set(JOB_RESOURCES) & set(liveness_probe.supported_entities)
    conf = {"spec": [{"container": [{"liveness_probe": [{}, 1]}], "init_container": [BAD]}]}
    assert liveness_probe.scan_resource_conf(conf) == CheckResult.PASSED
