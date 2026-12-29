import unittest

import hcl2

from checkov.terraform.checks.resource.gcp.GoogleComputeInstanceOSLogin import check
from checkov.common.models.enums import CheckResult


class TestGoogleComputeInstanceOSLogin(unittest.TestCase):

    def test_failure(self):
        hcl_res = hcl2.loads("""
            resource "google_compute_instance" "default" {
              name         = "test"
              machine_type = "n1-standard-1"
              zone         = "us-central1-a"
              boot_disk {}
              metadata = {
                 enable-oslogin = false
              }
            }
                """)
        resource_conf = hcl_res['resource'][0]['google_compute_instance']['default']
        scan_result = check.scan_resource_conf(conf=resource_conf)
        self.assertEqual(CheckResult.FAILED, scan_result)

    def test_failure_1(self):
        hcl_res = hcl2.loads("""
            resource "google_compute_instance_template" "default" {
              name         = "test"
              machine_type = "n1-standard-1"
              zone         = "us-central1-a"
              metadata = {
                 enable-oslogin = false
              }
            }
                """)
        resource_conf = hcl_res['resource'][0]['google_compute_instance_template']['default']
        scan_result = check.scan_resource_conf(conf=resource_conf)
        self.assertEqual(CheckResult.FAILED, scan_result)

    def test_failure_2(self):
        hcl_res = hcl2.loads("""
            resource "google_compute_instance_from_template" "default" {
              name         = "test"
              source_instance_template = google_compute_instance_template.default.id
              metadata = {
                 enable-oslogin = false
              }
            }
                """)
        resource_conf = hcl_res['resource'][0]['google_compute_instance_from_template']['default']
        scan_result = check.scan_resource_conf(conf=resource_conf)
        self.assertEqual(CheckResult.FAILED, scan_result)

    def test_success_1(self):
        hcl_res = hcl2.loads("""
            resource "google_compute_instance" "default" {
              name         = "test"
              machine_type = "n1-standard-1"
              zone         = "us-central1-a"
              boot_disk {}
              metadata = {
                 foo = "bar"
              }
            }
                """)
        resource_conf = hcl_res['resource'][0]['google_compute_instance']['default']
        scan_result = check.scan_resource_conf(conf=resource_conf)
        self.assertEqual(CheckResult.PASSED, scan_result)

    def test_success_2(self):
        hcl_res = hcl2.loads("""
            resource "google_compute_instance" "default" {
              name         = "test"
              machine_type = "n1-standard-1"
              zone         = "us-central1-a"
              boot_disk {}
              metadata = {
                 enable-oslogin = true
              }
            }
                """)
        resource_conf = hcl_res['resource'][0]['google_compute_instance']['default']
        scan_result = check.scan_resource_conf(conf=resource_conf)
        self.assertEqual(CheckResult.PASSED, scan_result)

    def test_success_3(self):
        hcl_res = hcl2.loads("""
            resource "google_compute_instance_template" "default" {
              name         = "test"
              machine_type = "n1-standard-1"
              zone         = "us-central1-a"
              boot_disk {}
            }
                """)
        resource_conf = hcl_res['resource'][0]['google_compute_instance_template']['default']
        scan_result = check.scan_resource_conf(conf=resource_conf)
        self.assertEqual(CheckResult.PASSED, scan_result)

    def test_unknown_1(self):
        hcl_res = hcl2.loads("""
            resource "google_compute_instance_from_template" "default" {
              name         = "test"
              source_instance_template = google_compute_instance_template.default.id
            }
                """)
        resource_conf = hcl_res['resource'][0]['google_compute_instance_from_template']['default']
        scan_result = check.scan_resource_conf(conf=resource_conf)
        self.assertEqual(CheckResult.UNKNOWN, scan_result)

    def test_unknown_2(self):
        hcl_res = hcl2.loads("""
            resource "google_compute_instance_from_template" "default" {
              name         = "test"
              source_instance_template = google_compute_instance_template.default.id
              metadata = {
                 foo = "bar"
              }
            }
                """)
        resource_conf = hcl_res['resource'][0]['google_compute_instance_from_template']['default']
        scan_result = check.scan_resource_conf(conf=resource_conf)
        self.assertEqual(CheckResult.UNKNOWN, scan_result)


    def test_documented_false_values(self):
        for value in (False, "FALSE", "false", "False", "0", "N", "n", "No", "no"):
            hcl_value = "false" if value is False else f'"{value}"'
            with self.subTest(value=value):
                hcl_res = hcl2.loads(f"""
                    resource "google_compute_instance" "default" {{
                      name = "test"
                      metadata = {{
                        enable-oslogin = {hcl_value}
                      }}
                    }}
                """)
                resource_conf = hcl_res['resource'][0]['google_compute_instance']['default']
                self.assertEqual(CheckResult.FAILED, check.scan_resource_conf(conf=resource_conf))

    def test_documented_true_values(self):
        for value in (True, "TRUE", "true", "True", "1", "Y", "y", "Yes", "yes"):
            hcl_value = "true" if value is True else f'"{value}"'
            with self.subTest(value=value):
                hcl_res = hcl2.loads(f"""
                    resource "google_compute_instance" "default" {{
                      name = "test"
                      metadata = {{
                        enable-oslogin = {hcl_value}
                      }}
                    }}
                """)
                resource_conf = hcl_res['resource'][0]['google_compute_instance']['default']
                self.assertEqual(CheckResult.PASSED, check.scan_resource_conf(conf=resource_conf))

if __name__ == '__main__':
    unittest.main()
