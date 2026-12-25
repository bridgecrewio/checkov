import os
import unittest

from checkov.cloudformation.checks.resource.aws.ECSTaskDefinitionEFSVolumeEncryption import check
from checkov.cloudformation.runner import Runner
from checkov.runner_filter import RunnerFilter


class TestECSTaskDefinitionEFSVolumeEncryption(unittest.TestCase):

    def test_summary(self):
        runner = Runner()
        current_dir = os.path.dirname(os.path.realpath(__file__))

        test_files_dir = current_dir + "/example_ECSTaskDefinitionEFSVolumeEncryption"
        report = runner.run(root_folder=test_files_dir,runner_filter=RunnerFilter(checks=[check.id]))
        summary = report.get_summary()

        passing_resources = {
            ("ECSTaskDefinitionEFSVolumeEncryption-PASSED.yaml", "AWS::ECS::TaskDefinition.Resource0"),
            ("ECSTaskDefinitionEFSVolumeEncryption-PASSED.yaml", "AWS::ECS::TaskDefinition.Resource1"),
            ("ECSTaskDefinitionEFSVolumeEncryption-PASSED.yaml", "AWS::ECS::TaskDefinition.Resource2"),
            ("ECSTaskDefinitionEFSVolumeEncryption-PASSED.yaml", "AWS::ECS::TaskDefinition.EnabledFollowedByEnabled"),
            (
                "ECSTaskDefinitionEFSVolumeEncryption-PASSED.yaml",
                "AWS::ECS::TaskDefinition.NonEFSVolumeFollowedByEnabledEFS",
            ),
        }
        failing_resources = {
            ("ECSTaskDefinitionEFSVolumeEncryption-FAILED.yaml", "AWS::ECS::TaskDefinition.Resource0"),
            ("ECSTaskDefinitionEFSVolumeEncryption-FAILED.yaml", "AWS::ECS::TaskDefinition.Resource1"),
            ("ECSTaskDefinitionEFSVolumeEncryption-FAILED.yaml", "AWS::ECS::TaskDefinition.Resource2"),
            ("ECSTaskDefinitionEFSVolumeEncryption-FAILED.yaml", "AWS::ECS::TaskDefinition.DisabledFollowedByEnabled"),
            ("ECSTaskDefinitionEFSVolumeEncryption-FAILED.yaml", "AWS::ECS::TaskDefinition.DisabledFollowedByDisabled"),
            (
                "ECSTaskDefinitionEFSVolumeEncryption-FAILED.yaml",
                "AWS::ECS::TaskDefinition.EnabledFollowedByMissingTransitEncryption",
            ),
        }

        passed_check_resources = {(os.path.basename(c.file_path), c.resource) for c in report.passed_checks}
        failed_check_resources = {(os.path.basename(c.file_path), c.resource) for c in report.failed_checks}

        self.assertEqual(summary['passed'], 5)
        self.assertEqual(summary['failed'], 6)
        self.assertEqual(summary['skipped'], 0)
        self.assertEqual(summary['parsing_errors'], 0)

        self.assertEqual(passing_resources, passed_check_resources)
        self.assertEqual(failing_resources, failed_check_resources)


if __name__ == '__main__':
    unittest.main()
