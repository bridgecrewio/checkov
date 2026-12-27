import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.terraform.checks.resource.kubernetes.ReadinessProbe import check
from checkov.terraform.runner import Runner


class TestReadinessProbe(unittest.TestCase):
    def test(self):
        # given
        test_files_dir = Path(__file__).parent / "example_ReadinessProbe"

        # when
        report = Runner().run(root_folder=str(test_files_dir), runner_filter=RunnerFilter(checks=[check.id]))

        # then
        summary = report.get_summary()

        passing_resources = {
            "kubernetes_pod.pass",
            "kubernetes_pod_v1.pass",
            "kubernetes_deployment.pass",
            "kubernetes_deployment_v1.pass",
        }

        failing_resources = {
            "kubernetes_pod.fail",
            "kubernetes_pod_v1.fail",
            "kubernetes_deployment.fail",
            "kubernetes_deployment_v1.fail",
        }

        passing_resources.update({
            "kubernetes_daemonset.pass_workload",
            "kubernetes_daemon_set_v1.pass_workload",
            "kubernetes_stateful_set.pass_workload",
            "kubernetes_stateful_set_v1.pass_workload",
            "kubernetes_replication_controller.pass_workload",
            "kubernetes_replication_controller_v1.pass_workload",
            "kubernetes_pod.pass_init_container_without_probe",
            "kubernetes_stateful_set.pass_init_container_without_probe",
        })

        failing_resources.update({
            "kubernetes_daemonset.fail_workload",
            "kubernetes_daemon_set_v1.fail_workload",
            "kubernetes_stateful_set.fail_workload",
            "kubernetes_stateful_set_v1.fail_workload",
            "kubernetes_replication_controller.fail_workload",
            "kubernetes_replication_controller_v1.fail_workload",
            "kubernetes_pod.fail_second_container",
            "kubernetes_deployment.fail_second_container",
        })

        passed_check_resources = {c.resource for c in report.passed_checks}
        failed_check_resources = {c.resource for c in report.failed_checks}

        self.assertEqual(summary["passed"], len(passing_resources))
        self.assertEqual(summary["failed"], len(failing_resources))
        self.assertEqual(summary["skipped"], 0)
        self.assertEqual(summary["parsing_errors"], 0)

        self.assertEqual(passing_resources, passed_check_resources)
        self.assertEqual(failing_resources, failed_check_resources)

        # Jobs and CronJobs run to completion, so the probe checks do not apply to them
        evaluated_resources = passed_check_resources | failed_check_resources
        for job in ("kubernetes_job.job_without_probe", "kubernetes_job_v1.job_without_probe",
                    "kubernetes_cron_job.job_without_probe", "kubernetes_cron_job_v1.job_without_probe"):
            self.assertNotIn(job, evaluated_resources)


if __name__ == '__main__':
    unittest.main()
