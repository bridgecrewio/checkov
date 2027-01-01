import os
from unittest import TestCase

from checkov.common.graph.db_connectors.networkx.networkx_db_connector import NetworkxConnector
from checkov.common.graph.db_connectors.rustworkx.rustworkx_db_connector import RustworkxConnector
from checkov.terraform.graph_builder.local_graph import TerraformLocalGraph
from checkov.terraform.tf_parser import TFParser

TEST_DIRNAME = os.path.dirname(os.path.realpath(__file__))


class TestGraphConnector(TestCase):
    def test_creating_networkx_graph(self):
        resources_dir = os.path.realpath(os.path.join(TEST_DIRNAME, '../resources/encryption'))
        hcl_config_parser = TFParser()
        module, _ = hcl_config_parser.parse_hcl_module(resources_dir, 'AWS')
        local_graph = TerraformLocalGraph(module)
        local_graph._create_vertices()
        nxc = NetworkxConnector()
        nxc.save_graph(local_graph)

    def test_creating_rustworkx_graph(self):
        resources_dir = os.path.realpath(os.path.join(TEST_DIRNAME, '../resources/encryption'))
        hcl_config_parser = TFParser()
        module, _ = hcl_config_parser.parse_hcl_module(resources_dir, 'AWS')
        local_graph = TerraformLocalGraph(module)
        local_graph._create_vertices()
        igc = RustworkxConnector()
        igc.save_graph(local_graph)


def test_parallel_edge_labels(tmp_path):
    (tmp_path / "main.tf").write_text("""
resource "aws_security_group" "sg" {}
resource "aws_db_proxy" "proxy" {
  vpc_security_group_ids = [aws_security_group.sg.id]
  tags = { Name = aws_security_group.sg.name, Ref = aws_security_group.sg.id }
}
""")
    module, _ = TFParser().parse_hcl_module(str(tmp_path), "AWS")
    local_graph = TerraformLocalGraph(module)
    local_graph.build_graph(render_variables=True)
    labels = [edge.label for edge in local_graph.edges]
    assert set(labels) == {"vpc_security_group_ids", "tags.Name", "tags.Ref"}

    graph = NetworkxConnector().save_graph(local_graph)
    [(_, _, data)] = graph.edges(data=True)
    assert data == {"label": labels[-1], "labels": labels}
    rust_graph = RustworkxConnector().save_graph(local_graph)
    assert [data["label"] for _, _, data in rust_graph.weighted_edge_list()] == labels
