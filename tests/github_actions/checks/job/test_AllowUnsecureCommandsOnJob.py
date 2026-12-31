from pathlib import Path

from checkov.github_actions.checks.job.AllowUnsecureCommandsOnJob import check
from checkov.github_actions.runner import Runner
from checkov.runner_filter import RunnerFilter


def test_examples():
    # given
    test_file = (
        Path(__file__).parent
        / "example_AllowUnsecureCommandsOnJob/.github/workflows/unsecure_commands.yaml"
    )

    # when
    report = Runner().run(files=[str(test_file)], runner_filter=RunnerFilter(checks=[check.id]))

    # then
    summary = report.get_summary()

    passing_resources = {
        "jobs(pass-bool)",
        "jobs(pass-string)",
        "jobs(pass-string-capital)",
        "jobs(pass-string-zero)",
    }
    failing_resources = {
        "jobs(fail-bool)",
        "jobs(fail-string)",
    }

    passed_check_resources = {c.resource for c in report.passed_checks if ".steps" not in c.resource}
    failed_check_resources = {c.resource for c in report.failed_checks}

    assert summary["failed"] == len(failing_resources)
    assert summary["skipped"] == 0
    assert summary["parsing_errors"] == 0

    assert passed_check_resources == passing_resources
    assert failed_check_resources == failing_resources
