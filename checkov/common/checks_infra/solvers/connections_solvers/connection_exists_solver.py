from __future__ import annotations

import itertools
import logging
from typing import Iterable, List, Optional, Dict, Any, Tuple

from rustworkx import PyDiGraph

from checkov.common.graph.checks_infra import debug

try:
    from networkx import edge_dfs, DiGraph
except ImportError:
    logging.info("Not able to import networkx")
    edge_dfs = lambda G : []

from checkov.common.graph.checks_infra.enums import Operators
from checkov.common.checks_infra.solvers.connections_solvers.base_connection_solver import BaseConnectionSolver
from checkov.common.graph.graph_builder import CROSS_VARIABLE_EDGE_PREFIX, CustomAttributes
from checkov.common.typing import LibraryGraph, _RustworkxGraph
from checkov.terraform.graph_builder.graph_components.block_types import BlockType


class ConnectionExistsSolver(BaseConnectionSolver):
    operator = Operators.EXISTS  # noqa: CCE003  # a static attribute

    def __init__(
            self,
            resource_types: List[str],
            connected_resources_types: List[str],
            vertices_under_resource_types: Optional[List[Dict[str, Any]]] = None,
            vertices_under_connected_resources_types: Optional[List[Dict[str, Any]]] = None,
    ) -> None:
        super().__init__(
            resource_types,
            connected_resources_types,
            vertices_under_resource_types,
            vertices_under_connected_resources_types,
        )

        self.connection_labels: dict[str, str] = {}

    def _matches_edge(self, source: dict[str, Any], target: dict[str, Any], edge: dict[str, Any]) -> bool:
        # A constrained resource must originate the reference, not merely be mentioned by its peer.
        if target.get(CustomAttributes.RESOURCE_TYPE) in self.connection_labels:
            return False
        required = self.connection_labels.get(source[CustomAttributes.RESOURCE_TYPE])
        if required is None:
            return True
        return self._has_label(edge, required)

    def _has_label(self, edge: dict[str, Any], required: str) -> bool:
        return any(self._matches_label(label, required) for label in edge.get("labels", (edge.get("label"),)))

    @staticmethod
    def _matches_label(label: str | None, required: str) -> bool:
        if not isinstance(label, str) or not label.startswith(CROSS_VARIABLE_EDGE_PREFIX):
            return label == required
        # Rendered list references can include an index, e.g. [cross-variable] security_groups.0.
        path = label.removeprefix(CROSS_VARIABLE_EDGE_PREFIX)
        return path == required or (path.startswith(required + ".") and path[len(required) + 1:].isdigit())

    def _check_output(
        self,
        origin: dict[str, Any],
        destinations: Iterable[tuple[dict[str, Any], dict[str, Any]]],
        passed: list[dict[str, Any]],
    ) -> None:
        origin_type = origin.get(CustomAttributes.RESOURCE_TYPE)
        required = self.connection_labels.get(origin_type or "")
        for destination, edge in destinations:
            destination_type = destination.get(CustomAttributes.RESOURCE_TYPE)
            if required:
                # An indexed output still has edges to every element. Only count
                # resources whose references survived rendering the selected value.
                reference = destination.get(CustomAttributes.ID)
                if not reference or f"{reference}." not in str(origin.get(required)):
                    continue
                if not self._has_label(edge, "value"):
                    continue
            if destination_type not in self.connection_labels and self.is_associated_edge(origin_type, destination_type):
                passed.extend([origin, destination])
            # Preserve the first-neighbor behavior for existing checks. A constrained
            # reference can consume a list of IDs from a single module output.
            if not required:
                break

    def get_operation(
        self, graph_connector: LibraryGraph
    ) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], List[Dict[str, Any]]]:
        passed, failed, unknown = self._get_operation(graph_connector=graph_connector)

        debug.connection_block(
            resource_types=self.resource_types,
            connected_resource_types=self.connected_resources_types,
            operator=self.operator,
            passed_resources=passed,
            failed_resources=failed,
        )

        return passed, failed, unknown

    def _get_operation(
        self, graph_connector: LibraryGraph
    ) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], List[Dict[str, Any]]]:
        passed: List[Dict[str, Any]] = []
        failed: List[Dict[str, Any]] = []
        unknown: List[Dict[str, Any]] = []
        if not self.vertices_under_resource_types or not self.vertices_under_connected_resources_types:
            failed.extend(self.vertices_under_resource_types)
            failed.extend(self.vertices_under_connected_resources_types)
            return passed, failed, unknown

        if isinstance(graph_connector, DiGraph):
            self.get_networkx_operation(graph_connector=graph_connector, passed=passed, failed=failed, unknown=unknown)
        elif isinstance(graph_connector, PyDiGraph):
            self.get_rustworkx_operation(graph_connector=graph_connector, passed=passed, failed=failed, unknown=unknown)
        else:
            raise Exception(f"Graph type {type(graph_connector)} not supported")

        failed.extend(
            [
                v
                for v in itertools.chain(
                    self.vertices_under_resource_types, self.vertices_under_connected_resources_types
                )
                if v not in itertools.chain(passed, unknown)
            ]
        )

        return passed, failed, unknown

    def _set_connected_node(self, source: Any, target: Any) -> None:
        source.setdefault(CustomAttributes.CONNECTED_NODE, {})[tuple(self.connected_resources_types)] = target

    def get_networkx_operation(
        self,
        graph_connector: DiGraph,
        passed: list[dict[str, Any]],
        failed: list[dict[str, Any]],
        unknown: list[dict[str, Any]],
    ) -> None:
        for u, v in edge_dfs(graph_connector):
            origin_attributes = graph_connector.nodes(data=True)[u]
            opposite_vertices = None
            if origin_attributes in self.vertices_under_resource_types:
                opposite_vertices = self.vertices_under_connected_resources_types
            elif origin_attributes in self.vertices_under_connected_resources_types:
                opposite_vertices = self.vertices_under_resource_types
            if not opposite_vertices:
                continue

            destination_attributes = graph_connector.nodes(data=True)[v]
            if self.connection_labels and not self._matches_edge(
                origin_attributes, destination_attributes, graph_connector[u][v]
            ):
                continue
            if destination_attributes in opposite_vertices:
                self.populate_checks_results(
                    origin_attributes=origin_attributes,
                    destination_attributes=destination_attributes,
                    passed=passed,
                    failed=failed,
                    unknown=unknown,
                )
                self._set_connected_node(destination_attributes, origin_attributes)
                continue
            if origin_attributes.get(CustomAttributes.BLOCK_TYPE) == BlockType.OUTPUT:
                print(1)
            destination_block_type = destination_attributes.get(CustomAttributes.BLOCK_TYPE)
            if destination_block_type == BlockType.OUTPUT:
                self._check_output(
                    origin_attributes,
                    ((graph_connector.nodes[w], data) for _, w, data in graph_connector.edges(v, data=True)),
                    passed,
                )

    def get_rustworkx_operation(
        self,
        graph_connector: _RustworkxGraph,
        passed: list[dict[str, Any]],
        failed: list[dict[str, Any]],
        unknown: list[dict[str, Any]],
    ) -> None:
        for u, v, edge in graph_connector.weighted_edge_list():
            origin_attributes = graph_connector.nodes()[u][1]
            opposite_vertices = None
            if origin_attributes in self.vertices_under_resource_types:
                opposite_vertices = self.vertices_under_connected_resources_types
            elif origin_attributes in self.vertices_under_connected_resources_types:
                opposite_vertices = self.vertices_under_resource_types
            if not opposite_vertices:
                continue

            destination_attributes = graph_connector.nodes()[v][1]
            if self.connection_labels and not self._matches_edge(origin_attributes, destination_attributes, edge):
                continue
            if destination_attributes in opposite_vertices:
                self.populate_checks_results(
                    origin_attributes=origin_attributes,
                    destination_attributes=destination_attributes,
                    passed=passed,
                    failed=failed,
                    unknown=unknown,
                )
                self._set_connected_node(destination_attributes, origin_attributes)
                continue

            destination_block_type = destination_attributes.get(CustomAttributes.BLOCK_TYPE)
            if destination_block_type == BlockType.OUTPUT:
                # adj_direction collapses parallel edges, including value and depends_on.
                if origin_attributes.get(CustomAttributes.RESOURCE_TYPE) in self.connection_labels:
                    outputs: Iterable[tuple[int, dict[str, Any]]] = ((w, data) for _, w, data in graph_connector.out_edges(v))
                else:
                    outputs = iter(graph_connector.adj_direction(v, False).items())
                self._check_output(origin_attributes, ((graph_connector[w][1], data) for w, data in outputs), passed)
