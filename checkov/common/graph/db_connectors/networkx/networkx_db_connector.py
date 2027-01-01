from __future__ import annotations

from typing import TYPE_CHECKING, TypeVar

import networkx as nx

from checkov.common.graph.db_connectors.db_connector import DBConnector
from checkov.common.graph.graph_builder import CustomAttributes

if TYPE_CHECKING:
    from checkov.common.graph.graph_builder.graph_components.blocks import Block  # noqa
    from checkov.common.graph.graph_builder.local_graph import LocalGraph

_Block = TypeVar("_Block", bound="Block")


class NetworkxConnector(DBConnector[nx.DiGraph]):
    def __init__(self) -> None:
        self.graph = nx.DiGraph()

    def save_graph(self, local_graph: LocalGraph[_Block], add_bulk_edges: bool = False) -> nx.DiGraph:
        return self.networkx_from_local_graph(local_graph)

    def get_reader_endpoint(self) -> nx.DiGraph:
        return self.graph

    def get_writer_endpoint(self) -> nx.DiGraph:
        return self.graph

    def networkx_from_local_graph(self, local_graph: LocalGraph[_Block]) -> nx.DiGraph:
        self.graph = nx.DiGraph()
        vertices_attributes = [v.get_attribute_dict() for v in local_graph.vertices]
        vertices_to_add = [(attr[CustomAttributes.HASH], attr) for attr in vertices_attributes]
        self.graph.add_nodes_from(vertices_to_add)
        for e in local_graph.edges:
            src = vertices_attributes[e.origin][CustomAttributes.HASH]
            dst = vertices_attributes[e.dest][CustomAttributes.HASH]
            # DiGraph collapses parallel edges. Keep all labels without changing the last label.
            previous = self.graph.get_edge_data(src, dst)
            if previous is None:
                self.graph.add_edge(src, dst, label=e.label)
            else:
                previous.setdefault("labels", [previous["label"]]).append(e.label)
                previous["label"] = e.label

        return self.graph

    def disconnect(self) -> None:
        # not used, but is an abstractmethod
        return None
