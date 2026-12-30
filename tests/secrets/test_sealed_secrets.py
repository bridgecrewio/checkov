import os

from checkov.runner_filter import RunnerFilter
from checkov.secrets.runner import Runner, should_filter_sealed_secret
from checkov.secrets.sealed_secrets import sealed_secret_value_lines

RESOURCES = os.path.join(os.path.dirname(os.path.realpath(__file__)), "sealed_secrets")
YAML_FILE = os.path.join(RESOURCES, "sealed-secrets.yaml")
JSON_FILE = os.path.join(RESOURCES, "sealed-secret.json")
BASE64_HIGH_ENTROPY = "CKV_SECRET_6"


def test_finds_encrypted_data_lines_in_yaml():
    # line 10: single-line value; lines 11-12: a folded block scalar (">-" on 11, ciphertext on 12)
    assert sealed_secret_value_lines(YAML_FILE) == frozenset({10, 11, 12})


def test_finds_encrypted_data_lines_in_kubeseal_json():
    assert sealed_secret_value_lines(JSON_FILE) == frozenset({16, 17})


def test_ignores_files_without_sealed_secrets(tmp_path):
    plain = tmp_path / "secret.yaml"
    plain.write_text("apiVersion: v1\nkind: Secret\ndata:\n  token: c2VjcmV0\n")
    assert sealed_secret_value_lines(str(plain)) == frozenset()


def test_unparsable_file_is_not_filtered(tmp_path):
    # e.g. a Helm template: don't guess, let the normal checks run
    template = tmp_path / "sealed.yaml"
    template.write_text("kind: SealedSecret\nspec:\n  encryptedData: {{ .Values.secrets | toYaml }}\n")
    assert sealed_secret_value_lines(str(template)) == frozenset()


def test_missing_file_is_not_filtered():
    assert sealed_secret_value_lines(os.path.join(RESOURCES, "does-not-exist.yaml")) == frozenset()


def test_only_entropy_checks_are_filtered():
    assert should_filter_sealed_secret(YAML_FILE, 10, BASE64_HIGH_ENTROPY)
    # a real credential pattern (e.g. an AWS key) pasted into a SealedSecret by mistake is still reported
    assert not should_filter_sealed_secret(YAML_FILE, 10, "CKV_SECRET_2")
    # other lines in the same file are not filtered
    assert not should_filter_sealed_secret(YAML_FILE, 23, BASE64_HIGH_ENTROPY)


def test_runner_skips_sealed_secret_ciphertext_but_not_plain_secrets():
    report = Runner().run(
        root_folder=RESOURCES,
        external_checks_dir=None,
        runner_filter=RunnerFilter(framework=["secrets"], checks=[BASE64_HIGH_ENTROPY]),
    )
    failed = sorted((os.path.basename(c.file_path), c.file_line_range[0]) for c in report.failed_checks)
    # only the plain Secret (line 23) and the non-Bitnami lookalike (line 32) remain
    assert failed == [("sealed-secrets.yaml", 23), ("sealed-secrets.yaml", 32)]
    assert report.parsing_errors == []
