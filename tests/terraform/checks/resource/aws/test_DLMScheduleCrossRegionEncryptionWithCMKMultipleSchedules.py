import unittest

from checkov.common.models.enums import CheckResult
from checkov.terraform.checks.resource.aws.DLMScheduleCrossRegionEncryptionWithCMK import check


def schedule(encrypted):
    rule = {"encrypted": [encrypted], "cmk_arn": ["arn:aws:kms:us-west-2:123456789012:key/x"]}
    return {"cross_region_copy_rule": [rule]}


class TestMultipleSchedules(unittest.TestCase):
    def scan(self, *schedules):
        return check.scan_resource_conf({"policy_details": [{"schedule": list(schedules)}]})

    def test_later_unencrypted_schedule_fails(self):
        self.assertEqual(self.scan(schedule(True), schedule(False)), CheckResult.FAILED)

    def test_all_encrypted_passes(self):
        self.assertEqual(self.scan(schedule(True), schedule(True)), CheckResult.PASSED)

    def test_no_copy_rule_is_unknown(self):
        self.assertEqual(self.scan({}, {}), CheckResult.UNKNOWN)


if __name__ == "__main__":
    unittest.main()
