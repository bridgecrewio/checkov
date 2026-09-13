from checkov.common.packaging.version import LegacyVersion, parse


def test_legacy_versions_sort_before_pep440_versions():
    # LegacyVersion builds on a private packaging base class, so its ordering has to hold for every supported release
    versions = [parse("2.0"), parse("not-pep440"), parse("1.0")]

    assert isinstance(versions[1], LegacyVersion)
    assert [str(v) for v in sorted(versions)] == ["not-pep440", "1.0", "2.0"]
    assert parse("1.0") > parse("not-pep440")
    assert parse("not-pep440") == parse("not-pep440")
