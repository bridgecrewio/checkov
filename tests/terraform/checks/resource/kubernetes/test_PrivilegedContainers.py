import unittest
from pathlib import Path

from checkov.runner_filter import RunnerFilter
from checkov.terraform.checks.resource.kubernetes.PrivilegedContainer import check
from checkov.terraform.runner import Runner


class TestPrivilegedContainer(unittest.TestCase):
    def test(self):
        # given
        test_files_dir = Path(__file__).parent / "example_PrivilegedContainers"

        # when
        report = Runner().run(root_folder=str(test_files_dir), runner_filter=RunnerFilter(checks=[check.id]))

        # then
        summary = report.get_summary()

        passing_resources = {
            "kubernetes_pod.pass",
            "kubernetes_pod.pass2",
            "kubernetes_pod_v1.pass",
            "kubernetes_pod_v1.pass2",
            "kubernetes_deployment.pass",
            "kubernetes_deployment.pass2",
            "kubernetes_deployment_v1.pass",
            "kubernetes_deployment_v1.pass2",
        }

        failing_resources = {
            "kubernetes_pod.fail",
            "kubernetes_pod.fail2",
            "kubernetes_pod_v1.fail",
            "kubernetes_pod_v1.fail2",
            "kubernetes_deployment.fail",
            "kubernetes_deployment.fail2",
            "kubernetes_deployment_v1.fail",
            "kubernetes_deployment_v1.fail2",
        }

        passing_resources.update({
            "kubernetes_daemonset.pass_workload",
            "kubernetes_daemon_set_v1.pass_workload",
            "kubernetes_stateful_set.pass_workload",
            "kubernetes_stateful_set_v1.pass_workload",
            "kubernetes_replication_controller.pass_workload",
            "kubernetes_replication_controller_v1.pass_workload",
            "kubernetes_job.pass_workload",
            "kubernetes_job_v1.pass_workload",
            "kubernetes_cron_job.pass_workload",
            "kubernetes_cron_job_v1.pass_workload",
        })

        failing_resources.update({
            "kubernetes_daemonset.fail_workload",
            "kubernetes_daemon_set_v1.fail_workload",
            "kubernetes_stateful_set.fail_workload",
            "kubernetes_stateful_set_v1.fail_workload",
            "kubernetes_replication_controller.fail_workload",
            "kubernetes_replication_controller_v1.fail_workload",
            "kubernetes_job.fail_workload",
            "kubernetes_job_v1.fail_workload",
            "kubernetes_cron_job.fail_workload",
            "kubernetes_cron_job_v1.fail_workload",
            "kubernetes_pod.fail_init_container",
            "kubernetes_pod_v1.fail_init_container",
            "kubernetes_deployment.fail_init_container",
            "kubernetes_deployment_v1.fail_init_container",
            "kubernetes_daemonset.fail_init_container",
            "kubernetes_daemon_set_v1.fail_init_container",
            "kubernetes_stateful_set.fail_init_container",
            "kubernetes_stateful_set_v1.fail_init_container",
            "kubernetes_replication_controller.fail_init_container",
            "kubernetes_replication_controller_v1.fail_init_container",
            "kubernetes_job.fail_init_container",
            "kubernetes_job_v1.fail_init_container",
            "kubernetes_cron_job.fail_init_container",
            "kubernetes_cron_job_v1.fail_init_container",
            "kubernetes_pod.fail_second_container",
            "kubernetes_deployment_v1.fail_second_container",
        })

        passed_check_resources = {c.resource for c in report.passed_checks}
        failed_check_resources = {c.resource for c in report.failed_checks}

        self.assertEqual(summary["passed"], len(passing_resources))
        self.assertEqual(summary["failed"], len(failing_resources))
        self.assertEqual(summary["skipped"], 0)
        self.assertEqual(summary["parsing_errors"], 0)

        self.assertEqual(passing_resources, passed_check_resources)
        self.assertEqual(failing_resources, failed_check_resources)


if __name__ == '__main__':
    unittest.main()
