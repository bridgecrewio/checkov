import os

import responses
import pytest
from unittest import mock

from checkov.terraform.module_loading.loaders.registry_loader import RegistryLoader
from checkov.terraform.module_loading.loaders.versions_parser import order_versions_in_descending_order
from checkov.terraform.module_loading.module_params import ModuleParams


@responses.activate
def test_module_version_url_invoked_once():
    # given
    module_version_url = "https://registry.terraform.io/v1/modules/terraform-aws-modules/example/versions"
    responses.add(
        method=responses.GET,
        url=module_version_url,
        json={"modules": [{"versions": [{"version": "1.0.0"}]}]},
        status=200,
    )
    loader = RegistryLoader()
    RegistryLoader.modules_versions_cache = {}  # reset cache
    module_params = ModuleParams("", "", "terraform-aws-modules/example", "", "", "")
    loader.discover(module_params)

    # when
    loader._is_matching_loader(module_params)
    loader._is_matching_loader(module_params)

    # then
    responses.assert_call_count(module_version_url, 1)
    assert loader.modules_versions_cache == {module_version_url: ["1.0.0"]}

def test_determine_tf_api_endpoints_tfc():
    # given
    loader = RegistryLoader()
    module_params = ModuleParams("", "", "terraform-aws-modules/example", "", "", "")
    loader.discover(module_params)

    # when
    loader._determine_tf_api_endpoints(module_params)

    # then
    assert module_params.tf_host_name == "app.terraform.io"
    assert module_params.tf_modules_endpoint == "https://registry.terraform.io/v1/modules/"
    assert module_params.tf_modules_versions_endpoint == "https://registry.terraform.io/v1/modules/terraform-aws-modules/example/versions"

@pytest.mark.parametrize(
    "discovery_response",
    [
        ({
        "modules.v1": "/api/registry/v1/modules/",
        "providers.v1": "/api/registry/v1/providers/",
        "state.v2": "/api/v2/",
        "tfe.v2": "/api/v2/",
        "tfe.v2.1": "/api/v2/",
        "tfe.v2.2": "/api/v2/",
        "versions.v1": "https://checkpoint-api.hashicorp.com/v1/versions/"
        }),
        ({
        "modules.v1": "https://example.registry.com/api/registry/v1/modules/",
        "providers.v1": "https://example.registry.com/api/registry/v1/providers/",
        "state.v2": "https://example.registry.com/api/v2/",
        "tfe.v2": "https://example.registry.com/api/v2/",
        "tfe.v2.1": "https://example.registry.com/api/v2/",
        "tfe.v2.2": "https://example.registry.com/api/v2/",
        "versions.v1": "https://checkpoint-api.hashicorp.com/v1/versions/"
        }),
    ]
)
@responses.activate
def test_determine_tf_api_endpoints_tfe(discovery_response):
    # given
    loader = RegistryLoader()
    module_params = ModuleParams("", "", "example.registry.com/terraform-aws-modules/example", "", "", "")
    with mock.patch.dict("os.environ", {"TF_HOST_NAME": "example.registry.com"}):
        loader.discover(module_params)
    responses.add(
        method=responses.GET,
        url=f"https://{module_params.tf_host_name}/.well-known/terraform.json",
        json=discovery_response,
        status=200,
    )

    # when
    loader._determine_tf_api_endpoints(module_params)

    # then
    responses.assert_call_count(f"https://{module_params.tf_host_name}/.well-known/terraform.json", 1)
    assert module_params.tf_host_name == "example.registry.com"
    assert module_params.tf_modules_endpoint == "https://example.registry.com/api/registry/v1/modules/"
    assert module_params.tf_modules_versions_endpoint == "https://example.registry.com/api/registry/v1/modules/terraform-aws-modules/example/versions"

@responses.activate
def test_load_module():
    # given
    loader = RegistryLoader()
    module_params = ModuleParams("", "", "terraform-aws-modules/example", "", "", "")
    module_params.tf_modules_endpoint = "https://example.registry.com/api/registry/v1/modules/"
    module_params.best_version = "1.0.0"
    with mock.patch.dict("os.environ", {"TF_HOST_NAME": "example.registry.com"}):
        loader.discover(module_params)
    responses.add(
        method=responses.GET,
        url="https://example.registry.com/api/registry/v1/modules/terraform-aws-modules/example/1.0.0/download",
        status=200,
    )

    # when
    loader._load_module(module_params)

    # then
    responses.assert_call_count("https://example.registry.com/api/registry/v1/modules/terraform-aws-modules/example/1.0.0/download", 1)

@pytest.mark.parametrize(
    "download_url, expected_result",
    [
        ("https://example.com/download?archive=tgz", "tgz"),
        ("https://example.com/download?archive=zip", "zip"),
        ("https://example.com/download/module.zip", "zip"),
        ("https://example.com/download/module.zip?sig=foo", "zip"),
        ("https://example.com/download/module/archive", None),
    ]
)
def test_get_archive_extension(download_url, expected_result):
    archive_extension = RegistryLoader._get_archive_extension(download_url)
    assert archive_extension == expected_result

@pytest.mark.parametrize(
    "constraint,versions,expected",
    [
        (">= 1.0.0", ["2.0.0-alpha1", "1.5.0", "1.0.0"], "1.5.0"),
        (">= 0.24.0, < 0.25.0", ["0.25.0-rc.1", "0.24.1", "0.24.0"], "0.24.1"),
        ("> 1.0.0", ["1.1.0-beta2", "1.0.1", "1.0.0"], "1.0.1"),
        ("< 2.0.0", ["2.0.0-rc1", "1.9.0"], "1.9.0"),
        ("<= 1.4.0", ["1.5.0-alpha1", "1.4.0", "1.3.0"], "1.4.0"),
        ("~> 1.2.0", ["1.3.0-rc1", "1.2.5", "1.2.0"], "1.2.5"),
        ("!= 1.5.0", ["2.0.0-alpha1", "1.5.0", "1.0.0"], "1.0.0"),
        ("=1.2.0-rc1", ["1.2.0", "1.2.0-rc1", "1.1.0"], "1.2.0-rc1"),
        ("1.2.0-alpha1", ["1.3.0", "1.2.0-alpha1", "1.2.0"], "1.2.0-alpha1"),
        (">= 1.0.0", ["2.0.0-alpha1", "1.0.0-beta2"], "latest"),
        ("latest", ["2.0.0-alpha1", "1.5.0", "1.0.0"], "2.0.0-alpha1"),
    ],
    ids=[
        "gte_skips_higher_prerelease",
        "bounded_range_skips_next_rc",
        "gt_skips_prerelease",
        "lt_skips_prerelease_below_upper_bound",
        "lte_skips_prerelease",
        "pessimistic_skips_prerelease",
        "not_equal_skips_prerelease",
        "exact_prerelease_pin",
        "bare_prerelease_pin",
        "only_prereleases_fall_back_to_latest",
        "latest_keeps_newest_cached_version",
    ],
)
def test_find_best_version_prerelease_matches_only_exact_constraint(
    constraint: str, versions: list[str], expected: str
) -> None:
    # given: cache order matches RegistryLoader._cache_available_versions
    loader = RegistryLoader()
    endpoint = "https://registry.terraform.io/v1/modules/org/mod/aws/versions?" + constraint + "|" + ",".join(versions)
    RegistryLoader.modules_versions_cache[endpoint] = order_versions_in_descending_order(list(versions))
    module_params = ModuleParams("", "", "org/mod/aws", constraint, "", "")
    module_params.tf_modules_versions_endpoint = endpoint

    # when
    try:
        best_version = loader._find_best_version(module_params)
    finally:
        RegistryLoader.modules_versions_cache.pop(endpoint, None)

    # then
    assert best_version == expected


@pytest.mark.parametrize(
    "tf_host_name, module_download_url, expected_result",
    [
        ("example.com", "https://example.com/download?archive=tgz", "https://example.com/download?archive=tgz"),
        ("example.com", "https://example.com/abc", "https://example.com/abc"),
        ("example.com", "/api/registry/v1/modules/namespace/version/download?archive=tgz", "https://example.com/api/registry/v1/modules/namespace/version/download?archive=tgz"),
    ]
)
def test_normalize_module_download_url(tf_host_name, module_download_url, expected_result):
    # given
    loader = RegistryLoader()
    module_params = ModuleParams("", "", "example.com/terraform-aws-modules/example", "", "", "")
    with mock.patch.dict("os.environ", {"TF_HOST_NAME": tf_host_name}):
        loader.discover(module_params)

    # when
    normalized_url = loader._normalize_module_download_url(module_params, module_download_url)

    # then
    assert normalized_url == expected_result

@pytest.mark.parametrize(
    "source_url",
    [
        ("git::https://example.com/repo.git"),
        ("git@github.com:org/repo"),
        ("github.com/org/repo"),
        ("bitbucket.org/org/repo"),
    ]
)
def test_is_matching_loader_git_sources(source_url):
    #given
    loader = RegistryLoader()
    module_params = ModuleParams("", "", source_url, "", "", "")
    loader.discover(module_params)

    # then
    assert not loader._is_matching_loader(module_params)


def test_load_module_returns_inner_module_path_when_dest_dir_exists(tmp_path):
    """
    When dest_dir already exists (e.g. a previous module from the same base source
    was already downloaded) and inner_module is set, _load_module should return
    the inner module subdirectory, not just the base dest_dir.

    This is the scenario that caused only the first set of inner modules to be
    scanned on Linux, while subsequent inner modules from the same base source
    were silently skipped.
    """
    # given
    loader = RegistryLoader()
    base_dir = tmp_path / "base_module"
    inner_module_a = base_dir / "modules" / "asg"
    inner_module_b = base_dir / "modules" / "ssm_document"

    # Simulate a previously downloaded module: create the base dir and both inner module dirs
    inner_module_a.mkdir(parents=True)
    inner_module_b.mkdir(parents=True)

    # First module: modules/asg
    module_params_a = ModuleParams(
        root_dir=str(tmp_path),
        current_dir=str(tmp_path),
        source="example.com/org/repo//modules/asg",
        source_version="1.0.0",
        dest_dir=str(base_dir),
        external_modules_folder_name=".external_modules",
        inner_module="modules/asg",
    )
    module_params_a.best_version = "1.0.0"

    # Second module: modules/ssm_document (different inner module, same base)
    module_params_b = ModuleParams(
        root_dir=str(tmp_path),
        current_dir=str(tmp_path),
        source="example.com/org/repo//modules/ssm_document",
        source_version="1.0.0",
        dest_dir=str(base_dir),
        external_modules_folder_name=".external_modules",
        inner_module="modules/ssm_document",
    )
    module_params_b.best_version = "1.0.0"

    # when
    content_a = loader._load_module(module_params_a)
    content_b = loader._load_module(module_params_b)

    # then - both should return their respective inner module paths
    assert content_a.loaded()
    assert content_a.path() == str(inner_module_a)

    assert content_b.loaded()
    assert content_b.path() == str(inner_module_b)

    # and they should be different paths
    assert content_a.path() != content_b.path()


def test_load_module_returns_dest_dir_when_no_inner_module(tmp_path):
    """
    When dest_dir already exists and there is no inner_module,
    _load_module should return dest_dir as before (no regression).
    """
    # given
    loader = RegistryLoader()
    base_dir = tmp_path / "base_module"
    base_dir.mkdir(parents=True)

    module_params = ModuleParams(
        root_dir=str(tmp_path),
        current_dir=str(tmp_path),
        source="example.com/org/repo",
        source_version="1.0.0",
        dest_dir=str(base_dir),
        external_modules_folder_name=".external_modules",
    )
    module_params.best_version = "1.0.0"

    # when
    content = loader._load_module(module_params)

    # then
    assert content.loaded()
    assert content.path() == str(base_dir)


ALLOWED_MODULE_PREFIXES_ENV = "CHECKOV_TERRAFORM_ALLOWED_MODULE_PREFIXES"
REGISTRY_HOST = "example.registry.com"
REGISTRY_DOWNLOAD_URL = f"https://{REGISTRY_HOST}/api/registry/v1/modules/terraform-aws-modules/example/1.0.0/download"
REGISTRY_GETTER_PATH = "checkov.terraform.module_loading.loaders.registry_loader.RegistryGetter"


def _load_registry_module(download_location: str, env: dict):
    """Run _load_module with a registry response whose X-Terraform-Get header is download_location."""
    responses.add(
        method=responses.GET,
        url=REGISTRY_DOWNLOAD_URL,
        status=204,
        headers={"X-Terraform-Get": download_location},
    )
    loader = RegistryLoader()
    # RegistryGetter is mocked, so nothing is written; the folder must not exist, otherwise _load_module returns early
    dest_dir = os.path.abspath("checkov_registry_loader_test_dest_not_existing")
    module_params = ModuleParams("", "", "terraform-aws-modules/example", "", dest_dir, "")
    module_params.tf_modules_endpoint = f"https://{REGISTRY_HOST}/api/registry/v1/modules/"
    module_params.best_version = "1.0.0"
    with mock.patch.dict("os.environ", {"TF_HOST_NAME": REGISTRY_HOST}):
        loader.discover(module_params)
    with mock.patch.dict("os.environ", env):
        if ALLOWED_MODULE_PREFIXES_ENV not in env:
            os.environ.pop(ALLOWED_MODULE_PREFIXES_ENV, None)
        return loader._load_module(module_params)


@pytest.mark.parametrize("env", [{}, {ALLOWED_MODULE_PREFIXES_ENV: ""}, {ALLOWED_MODULE_PREFIXES_ENV: "  "}],
                         ids=["not_set", "empty", "whitespace"])
@responses.activate
@mock.patch(REGISTRY_GETTER_PATH, autospec=True)
def test_registry_download_allowed_prefixes_not_configured_keeps_current_behaviour(registry_getter, env: dict) -> None:
    content = _load_registry_module("http://127.0.0.1:9999/module.tar.gz", env)

    registry_getter.assert_called_once()
    assert content.loaded()


@pytest.mark.parametrize(
    "download_location",
    [
        "http://127.0.0.1:9999/module.tar.gz",
        "http://192.0.2.1/latest/meta-data/?archive=tar.gz",
        "https://other.example.com/module.zip",
        "https://example.registry.com.other.example.com/module.zip",
        "https://example.registry.com@other.example.com/module.zip",
        "https://other.example.com/module.zip?@example.registry.com/",
        "https://example.registry.com:8443/module.zip",
    ],
    ids=["loopback", "ip_address", "other_host", "lookalike_host", "user_info_host", "query_with_at_sign",
         "other_port"],
)
@responses.activate
@mock.patch(REGISTRY_GETTER_PATH, autospec=True)
def test_registry_download_not_in_allowed_prefixes_is_skipped(registry_getter, download_location: str) -> None:
    env = {ALLOWED_MODULE_PREFIXES_ENV: f"https://{REGISTRY_HOST}/, https://github.com/"}

    content = _load_registry_module(download_location, env)

    registry_getter.assert_not_called()
    assert not content.loaded()
    assert content.failed_url


@pytest.mark.parametrize(
    "download_location, allowed",
    [
        ("/api/registry/v1/modules/terraform-aws-modules/example/1.0.0/archive.tar.gz", f"https://{REGISTRY_HOST}/"),
        (f"https://{REGISTRY_HOST}/files/module.zip", f"https://{REGISTRY_HOST}/"),
        ("https://github.com/org/repo/archive/v1.0.0.tar.gz", f"https://{REGISTRY_HOST}/,https://github.com/"),
        ("https://GitHub.com/org/repo/archive/v1.0.0.zip", "https://github.com/"),
        (f"https://{REGISTRY_HOST}:443/files/module.zip", f"https://{REGISTRY_HOST}"),
    ],
    ids=["relative_to_registry", "same_registry_host", "second_prefix", "case_insensitive", "default_port"],
)
@responses.activate
@mock.patch(REGISTRY_GETTER_PATH, autospec=True)
def test_registry_download_in_allowed_prefixes_is_loaded(registry_getter, download_location: str, allowed: str) -> None:
    content = _load_registry_module(download_location, {ALLOWED_MODULE_PREFIXES_ENV: allowed})

    registry_getter.assert_called_once()
    assert content.loaded()
