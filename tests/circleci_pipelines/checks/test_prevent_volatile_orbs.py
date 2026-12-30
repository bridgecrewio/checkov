from checkov.circleci_pipelines.checks.prevent_volatile_orbs import check
from checkov.common.models.enums import CheckResult


def test_volatile_orb_fails():
    result, _ = check.scan_conf({"some-orb": "orbs/orbname@volatile"})
    assert result == CheckResult.FAILED


def test_versioned_orb_passes():
    result, _ = check.scan_conf({"some-orb": "orbs/orbname@1.2.3"})
    assert result == CheckResult.PASSED
