import re
from importlib.metadata import version
from pathlib import Path

import pytest
from packaging.specifiers import SpecifierSet
from packaging.version import Version

REPO_ROOT = Path(__file__).parents[2]


def _declared_specifier(file_name: str, pattern: str) -> SpecifierSet:
    content = (REPO_ROOT / file_name).read_text()
    match = re.search(pattern, content, re.MULTILINE)
    assert match, f"requirement not found in {file_name}"
    return SpecifierSet(match.group(1))


@pytest.mark.parametrize("package", ["networkx", "packaging"])
def test_installed_version_satisfies_declared_requirement(package):
    # the declared requirement must not exclude the release the test suite runs against
    setup_spec = _declared_specifier("setup.py", rf'"{package}([^"]*)"')
    pipfile_spec = _declared_specifier("Pipfile", rf'^{package} = "([^"]*)"')

    assert setup_spec == pipfile_spec
    assert Version(version(package)) in setup_spec
