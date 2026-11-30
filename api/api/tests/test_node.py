import pytest
from api.graph.Node import Node

def test_node_creation():
    node = Node()

    assert node.node_id > 0
    assert node.values == {}


def test_node_ids_are_unique():
    node1 = Node()
    node2 = Node()

    assert node1.node_id != node2.node_id


def test_add_value():
    node = Node()

    node.add_value("name", "Node1")

    assert node.values["name"] == "Node1"


def test_get_existing_value():
    node = Node()
    node.add_value("name", "Node1")

    assert node.get_value("name") == "Node1"


def test_get_non_existing_value():
    node = Node()

    assert node.get_value("unknown") is None


def test_get_values():
    node = Node()
    node.add_value("name", "Node1")
    node.add_value("color", "red")

    values = node.get_values()

    assert values == {
        "name": "Node1",
        "color": "red"
    }


def test_get_values_returns_copy():
    node = Node()
    node.add_value("name", "Node1")

    values = node.get_values()
    values["name"] = "Changed"

    assert node.get_value("name") == "Node1"


def test_update_existing_value():
    node = Node()
    node.add_value("name", "Node1")

    node.update_value("name", "Node2")

    assert node.get_value("name") == "Node2"


def test_update_non_existing_value():
    node = Node()

    with pytest.raises(KeyError):
        node.update_value("unknown", "value")


def test_delete_existing_value():
    node = Node()
    node.add_value("name", "Node1")

    node.delete_value("name")

    assert "name" not in node.values


def test_delete_non_existing_value():
    node = Node()

    with pytest.raises(KeyError):
        node.delete_value("unknown")
