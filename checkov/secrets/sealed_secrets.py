from __future__ import annotations

import logging
from functools import lru_cache

import yaml

# Bitnami Sealed Secrets (https://github.com/bitnami-labs/sealed-secrets) encrypt each value with the
# controller's public key. The ciphertext under spec.encryptedData is designed to be committed to git,
# so high-entropy findings there are false positives.
SEALED_SECRET_KIND = "SealedSecret"
SEALED_SECRET_API_GROUP = "bitnami.com/"


def _last_line(node: yaml.Node) -> int:
    """1-based last line of a node. A block scalar's end mark sits at column 0 of the following line."""
    end = node.end_mark
    return end.line if end.column == 0 and end.line > node.start_mark.line else end.line + 1


def _mapping(node: yaml.Node | None) -> dict[str, yaml.Node]:
    if not isinstance(node, yaml.MappingNode):
        return {}
    return {key.value: value for key, value in node.value if isinstance(key, yaml.ScalarNode)}


@lru_cache(maxsize=256)
def sealed_secret_value_lines(file_path: str) -> frozenset[int]:
    """1-based line numbers holding SealedSecret spec.encryptedData values in a YAML or JSON file."""
    try:
        with open(file_path, encoding="utf-8") as f:
            content = f.read()
    except (OSError, UnicodeDecodeError):
        return frozenset()
    if SEALED_SECRET_KIND not in content:
        return frozenset()  # skip parsing for the vast majority of files

    lines: set[int] = set()
    try:
        for document in yaml.compose_all(content, Loader=yaml.SafeLoader):
            fields = _mapping(document)
            kind, api_version = fields.get("kind"), fields.get("apiVersion")
            if not (
                isinstance(kind, yaml.ScalarNode)
                and kind.value == SEALED_SECRET_KIND
                and isinstance(api_version, yaml.ScalarNode)
                and str(api_version.value).startswith(SEALED_SECRET_API_GROUP)
            ):
                continue
            encrypted = _mapping(fields.get("spec")).get("encryptedData")
            if not isinstance(encrypted, yaml.MappingNode):
                continue
            for _key, value in encrypted.value:
                if isinstance(value, yaml.ScalarNode):
                    lines.update(range(value.start_mark.line + 1, _last_line(value) + 1))
    except yaml.YAMLError:
        # e.g. a Helm template: leave it to the normal checks rather than guess
        logging.debug(f"Could not parse {file_path} to look for SealedSecret ciphertext", exc_info=True)
        return frozenset()
    return frozenset(lines)
