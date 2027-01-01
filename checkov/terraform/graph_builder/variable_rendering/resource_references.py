from __future__ import annotations

import re
from typing import TYPE_CHECKING, Any

from checkov.terraform.graph_builder.graph_components.block_types import BlockType
from checkov.terraform.graph_builder.variable_rendering.evaluate_terraform import (
    CHECKOV_RENDER_MAX_LEN, evaluate_terraform, remove_interpolation,
)

if TYPE_CHECKING:
    from checkov.terraform.graph_builder.local_graph import TerraformLocalGraph

# Preserve instance keys on module/resource names. Leave indexing of the
# resulting value and function calls to Checkov's Terraform evaluator.
_REFERENCE = re.compile(
    r'(?<![\w.-])(?:(module|aws_security_group)\.([\w-]+(?:\[(?:"[^"]+"|\d+)\])?)\.([\w-]+)'
    r'|(local|var)\.([\w-]+))(?![\w.-])'
)
_BLOCK_TYPES = {
    "module": BlockType.MODULE,
    "aws_security_group": BlockType.RESOURCE,
    "local": BlockType.LOCALS,
    "var": BlockType.VARIABLE,
}


class ProxyGroupReferences:
    """Track selected vertices without changing the values rendered for other policies."""

    def __init__(self, graph: TerraformLocalGraph) -> None:
        self.graph = graph
        self.groups: dict[str, int] = {}
        self.cache: dict[tuple[int, str], Any] = {}

    def selections(self) -> dict[int, set[int]]:
        if "aws_db_proxy" not in self.graph.get_resources_types_in_graph():
            return {}
        result = {}
        for index in self.graph.vertices_by_block_type.get(BlockType.RESOURCE, []):
            vertex = self.graph.vertices[index]
            if not vertex.name.startswith("aws_db_proxy."):
                continue
            # Direct lists already have the correct labeled edges. Expressions
            # can select a subset even without an intermediate output vertex.
            raw = vertex.attributes.get("vpc_security_group_ids")
            if not isinstance(raw, list) or not raw:
                continue
            indirect = any(
                edge.label == "vpc_security_group_ids" and self.graph.vertices[edge.dest].block_type != BlockType.RESOURCE
                for edge in self.graph.out_edges[index]
            )
            # A conditional list item creates direct edges to both branches,
            # even though only one ID survives rendering.
            conditional_item = isinstance(raw[0], list) and any(
                isinstance(item, str) and item.startswith("${") and "?" in item for item in raw[0]
            )
            if indirect or conditional_item or (isinstance(raw[0], str) and raw[0].startswith("${")):
                result[index] = self._selected(index)
        return result

    def _selected(self, origin: int) -> set[int]:
        value = self._resolve(origin, "vpc_security_group_ids")
        if not isinstance(value, (list, tuple, set)):
            value = [value]
        return {self.groups[item] for item in value if isinstance(item, str) and item in self.groups}

    def _resolve(self, index: int, attribute: str) -> Any:
        key = (index, attribute)
        if key in self.cache:
            return self.cache[key]
        self.cache[key] = None  # Break cycles through locals or outputs.
        vertex = self.graph.vertices[index]
        raw = vertex.attributes.get(attribute)
        if isinstance(raw, list) and len(raw) == 1:
            raw = raw[0]  # Unwrap the HCL attribute, preserving any list inside it.

        def render(value: Any) -> Any:
            if isinstance(value, list):
                return [render(item) for item in value]
            if not isinstance(value, str) or not value.startswith("${") or not value.endswith("}"):
                return value
            if CHECKOV_RENDER_MAX_LEN and len(value) > CHECKOV_RENDER_MAX_LEN:
                return None
            expression = remove_interpolation(value, escape_unrendered=False)
            substituted = _REFERENCE.sub(lambda match: repr(self._reference(index, match)), expression)
            return evaluate_terraform(substituted, keep_interpolations=False)

        self.cache[key] = render(raw)
        return self.cache[key]

    def _reference(self, origin: int, match: re.Match[str]) -> Any:
        from checkov.terraform.graph_builder.local_graph import get_vertex_as_tf_module

        kind, name, field, alias, variable = match.groups()
        block_type = _BLOCK_TYPES[kind or alias]
        block_name = f"{kind}.{name}" if block_type == BlockType.RESOURCE else name or variable
        vertex = self.graph.vertices[origin]
        scopes = self.graph.vertices_by_module_dependency_by_name
        candidates = scopes.get(vertex.source_module_object, {}).get(block_type, {}).get(block_name, [])
        directory = self.graph.get_dirname(vertex.path)
        matches = [i for i in candidates if self.graph.get_dirname(self.graph.vertices[i].path) == directory]
        if len(matches) != 1:
            return None

        target = matches[0]
        if block_type == BlockType.RESOURCE:
            if field != "id":
                return None
            # A symbolic ID retains its identity through list selection and concat.
            token = self.graph.vertices[target].get_hash()
            self.groups[token] = target
            return token
        if block_type == BlockType.MODULE:
            # The caller path alone can point to several instances of one module.
            scope = get_vertex_as_tf_module(self.graph.vertices[target])
            outputs = scopes.get(scope, {}).get(BlockType.OUTPUT, {}).get(field, [])
            return self._resolve(outputs[0], "value") if len(outputs) == 1 else None
        if block_type == BlockType.LOCALS:
            return self._resolve(target, variable)
        for edge in self.graph.out_edges[target]:
            source = self.graph.vertices[edge.dest]
            if source.block_type == BlockType.MODULE and variable in source.attributes:
                return self._resolve(edge.dest, variable)
            if source.block_type == BlockType.TF_VARIABLE:
                return self._resolve(edge.dest, "default")
        return self._resolve(target, "default")
