import unittest

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.runner_filter import RunnerFilter
from checkov.serverless.base_registry import EntityDetails, ServerlessRegistry
from checkov.serverless.checks.function.base_function_check import BaseFunctionCheck
from checkov.serverless.registry import sls_registry


class TestScannerRegistry(unittest.TestCase):

    def test_num_of_scanners(self):
        scanners_counter = 0
        for key in list(sls_registry.checks.keys()):
            scanners_counter += len(sls_registry.checks[key])

        self.assertGreater(scanners_counter, 1)

    def test_non_colliding_check_ids(self):
        check_id_check_class_map = {}
        for (resource_type, checks) in sls_registry.checks.items():
            for check in checks:
                check_id_check_class_map.setdefault(check.id, []).append(check)

        for check_id, check_classes in check_id_check_class_map.items():
            self.assertEqual(len(set(check_classes)), 1)



class RaisingServerlessCheck(BaseFunctionCheck):
    def __init__(self):
        super().__init__(
            name='Raising check',
            id='CKV_SERVERLESS_RAISING_TEST',
            categories=[CheckCategories.GENERAL_SECURITY],
            supported_entities=['serverless_raisingtest'],
        )

    def scan_function_conf(self, conf):
        raise RuntimeError('check failed')


class TestServerlessRegistryScan(unittest.TestCase):
    def test_scan_contains_check_exception(self):
        check = RaisingServerlessCheck()
        registry = ServerlessRegistry()
        registry.register(check)

        results = registry.scan(
            scanned_file='serverless.yaml',
            entity=EntityDetails(provider_type='raisingtest', data={}),
            skipped_checks=[],
            runner_filter=RunnerFilter(),
        )

        self.assertEqual(results[check]['result'], CheckResult.UNKNOWN)


if __name__ == '__main__':
    unittest.main()
