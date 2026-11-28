import pytest
from unittest.mock import Mock

from api.graph.Edge import Edge


@pytest.fixture
def source():
    node = Mock()
    node.node_id = 1
    return node


@pytest.fixture
def target():
    node = Mock()
    node.node_id = 2
    return node


def test_edge_creation(source, target):
    edge = Edge(source, target)

    assert edge.edge_id > 0
    assert edge.source == source.node_id
    assert edge.target == target.node_id
    assert edge.attributes == {}


def test_edge_ids_are_unique(source, target):
    edge1 = Edge(source, target)
    edge2 = Edge(source, target)

    assert edge1.edge_id != edge2.edge_id


def test_add_attribute(source, target):
    edge = Edge(source, target)

    edge.add_attribute("weight", 10)

    assert edge.attributes["weight"] == 10


def test_get_existing_attribute(source, target):
    edge = Edge(source, target)
    edge.add_attribute("weight", 10)

    assert edge.get_attribute("weight") == 10


def test_get_non_existing_attribute(source, target):
    edge = Edge(source, target)

    assert edge.get_attribute("unknown") is None


def test_update_existing_attribute(source, target):
    edge = Edge(source, target)
    edge.add_attribute("weight", 10)

    edge.update_attribute("weight", 20)

    assert edge.get_attribute("weight") == 20


def test_update_non_existing_attribute(source, target):
    edge = Edge(source, target)

    with pytest.raises(KeyError):
        edge.update_attribute("unknown", 10)


def test_delete_existing_attribute(source, target):
    edge = Edge(source, target)
    edge.add_attribute("weight", 10)

    edge.delete_attribute("weight")

    assert "weight" not in edge.attributes


def test_delete_non_existing_attribute(source, target):
    edge = Edge(source, target)

    with pytest.raises(KeyError):
        edge.delete_attribute("unknown")
