import pytest

from checkov.terraform.module_loading.loaders.versions_parser import VersionConstraint, get_version_constraints


@pytest.mark.parametrize(
    "input_str,expected",
    [
        ("1.2.0", "=1.2.0"),
        ("1.2.0-rc1", "=1.2.0rc1"),
        (">= 1.2.0, < 2.0.0", ">=1.2.0,<2.0.0"),
        ("not-a-version", ""),
        ("<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=>=1.2.3", ""),
    ],
    ids=["sem_ver", "pre_release", "multi", "not_a_version", "back_tracking"],
)
def test_get_version_constraints(input_str: str, expected: str) -> None:
    result = get_version_constraints(input_str)

    assert ",".join(str(version) for version in result) == expected


def _single_constraint(raw_version: str) -> VersionConstraint:
    constraints = get_version_constraints(raw_version)
    assert len(constraints) == 1
    return constraints[0]


@pytest.mark.parametrize(
    "constraint,candidate,expected",
    [
        ("=1.2.0-rc1", "1.2.0-rc1", True),
        ("1.2.0-alpha1", "1.2.0-alpha1", True),
        ("=1.2.0", "1.2.0-rc1", False),
        ("=1.2.0", "1.2.0", True),
        ("!=1.0.0", "1.1.0-alpha1", False),
        ("!=1.0.0", "1.0.0", False),
        ("!=1.0.0", "1.1.0", True),
        (">=1.0.0", "2.0.0-alpha1", False),
        (">=1.0.0", "1.5.0", True),
        (">=1.0.0", "1.0.0", True),
        (">=1.0.0", "0.9.0", False),
        (">1.0.0", "1.1.0-beta2", False),
        (">1.0.0", "1.0.1", True),
        (">1.0.0", "1.0.0", False),
        ("<0.25.0", "0.25.0-rc.1", False),
        ("<0.25.0", "0.25.0-rc1", False),
        ("<0.25.0", "0.24.1", True),
        ("<0.25.0", "0.25.0", False),
        ("<=1.2.0", "1.2.0-alpha1", False),
        ("<=1.2.0", "1.2.0", True),
        ("<=1.2.0", "1.3.0", False),
        ("~>1.2.0", "1.2.1-rc1", False),
        ("~>1.2.0", "1.2.5", True),
        ("~>1.2.0", "1.2.0", True),
        (">=0.24.0", "0.25.0-rc.1", False),
        (">=1.2.0-alpha1", "1.2.0-beta2", False),
        (">=1.2.0-alpha1", "1.2.0", True),
    ],
    ids=[
        "exact_prerelease",
        "bare_prerelease_is_exact",
        "exact_release_rejects_prerelease",
        "exact_release",
        "not_equal_ignores_prerelease",
        "not_equal_same_release",
        "not_equal_other_release",
        "gte_ignores_higher_prerelease",
        "gte_release",
        "gte_equal_release",
        "gte_older_release",
        "gt_ignores_prerelease",
        "gt_release",
        "gt_equal_release",
        "lt_ignores_dotted_rc",
        "lt_ignores_rc",
        "lt_release",
        "lt_equal_release",
        "lte_ignores_prerelease",
        "lte_release",
        "lte_newer_release",
        "pessimistic_ignores_prerelease",
        "pessimistic_release",
        "pessimistic_equal_release",
        "gte_ignores_dotted_rc",
        "range_with_prerelease_bound_ignores_other_prereleases",
        "range_with_prerelease_bound_allows_release",
    ],
)
def test_versions_matching_prerelease_only_for_exact_constraint(
    constraint: str, candidate: str, expected: bool
) -> None:
    # Terraform matches pre-release versions only against an exact "=" constraint.
    assert _single_constraint(constraint).versions_matching(candidate) is expected


def test_versions_matching_combined_range_ignores_prerelease() -> None:
    constraints = get_version_constraints(">= 0.24.0, < 0.25.0")

    assert [constraint.versions_matching("0.25.0-rc.1") for constraint in constraints] == [False, False]
    assert all(constraint.versions_matching("0.24.1") for constraint in constraints)
