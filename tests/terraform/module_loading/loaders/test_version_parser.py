import pytest

from checkov.terraform.module_loading.loaders.versions_parser import get_version_constraints


@pytest.mark.parametrize(
    "input_str,expected",
    [
        ("1.2.0", "=1.2.0"),
        ("1.2.0-rc1", "=1.2.0rc1"),
        ("1.0.0-rc.1", "=1.0.0rc1"),
        ("= 1.2.3-beta.1", "=1.2.3b1"),
        ("v4.1.0", "=4.1.0"),
        ("~> v1.2.3", "~>1.2.3"),
        (">= v1.0.0, < 2.0.0", ">=1.0.0,<2.0.0"),
        (">= 1.2.0, < 2.0.0", ">=1.2.0,<2.0.0"),
        ("not-a-version", ""),
        ("<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=<=>=1.2.3", ""),
    ],
    ids=[
        "sem_ver",
        "pre_release",
        "dotted_pre_release",
        "dotted_pre_release_with_operator",
        "v_prefix",
        "v_prefix_with_operator",
        "v_prefix_multi",
        "multi",
        "not_a_version",
        "back_tracking",
    ],
)
def test_get_version_constraints(input_str: str, expected: str) -> None:
    result = get_version_constraints(input_str)

    assert ",".join(str(version) for version in result) == expected
