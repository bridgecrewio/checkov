import pytest

from checkov.common.models.enums import CheckResult
from checkov.github_actions.checks.job.ShellInjection import check


@pytest.mark.parametrize(
    "context",
    [
        "github.event.issue.title",
        "github.head_ref",
        "github.event.commits[0].message",
        "github.event.commits[0].committer.name",
        "github.event.head_commit.committer.email",
        "github.event.discussion.title",
        "github.event.discussion.body",
        "github.event.workflow_run.head_branch",
        "github.event.workflow_run.head_commit.message",
        "github.event.workflow_run.head_commit.author.name",
        "github.event.workflow_run.pull_requests[0].head.ref",
    ],
)
def test_untrusted_context_fails(context):
    result, _ = check.scan_conf({"run": f'echo "${{{{ {context} }}}}"'})

    assert result == CheckResult.FAILED


def test_expression_split_over_lines_fails():
    result, _ = check.scan_conf({"run": 'echo "${{\n  github.event.issue.title\n}}"'})

    assert result == CheckResult.FAILED


@pytest.mark.parametrize(
    "run",
    [
        'echo "${{ github.sha }}"',
        'echo "${{ github.event.commits[0].id }}"',
        'echo "${{ github.event.discussion.number }}"',
        'echo "${{ github.event.workflow_run.head_sha }}"',
        'echo "${{ contains(github.event.discussion.title, \'bug\') }}"',
        'echo "$TITLE"',
    ],
)
def test_safe_run_passes(run):
    result, _ = check.scan_conf({"run": run})

    assert result == CheckResult.PASSED
