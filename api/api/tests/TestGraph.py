import pytest
from unittest.mock import Mock
from api.graph.Graph import Graph

def create_node(node_id):
    node = Mock()
    node.node_id = node_id
    return node

def create_edge(edge_id, source, target):
    edge = Mock()
    edge.edge_id = edge_id
    edge.source = source
    edge.target = target
    return edge


@pytest.fixture
def graph(monkeypatch):
    monkeypatch.setattr(Graph, "next_id", 1)
    return Graph()


def test_graph_initialization(graph):
    assert graph.graph_id == 1
    assert graph.nodes == {}
    assert graph.edges == {}
    assert graph.directed is False


def test_graph_initialization_directed(monkeypatch):
    monkeypatch.setattr(Graph, "next_id", 1)

    graph = Graph(directed=True)

    assert graph.directed is True


def test_graph_ids_are_unique(monkeypatch):
    monkeypatch.setattr(Graph, "next_id", 1)

    graph1 = Graph()
    graph2 = Graph()

    assert graph1.graph_id == 1
    assert graph2.graph_id == 2


def test_get_nodes_returns_copy(graph):
    node = create_node(1)
    graph.add_node(node)

    nodes = graph.get_nodes()

    assert nodes == graph.nodes
    assert nodes is not graph.nodes


def test_get_edges_returns_copy(graph):
    node1 = create_node(1)
    node2 = create_node(2)

    graph.add_node(node1)
    graph.add_node(node2)

    edge = create_edge(1, 1, 2)
    graph.add_edge(edge)

    edges = graph.get_edges()

    assert edges == graph.edges
    assert edges is not graph.edges


def test_modifying_returned_nodes_does_not_modify_graph(graph):
    node = create_node(1)
    graph.add_node(node)

    nodes = graph.get_nodes()
    nodes.clear()

    assert 1 in graph.nodes


def test_modifying_returned_edges_does_not_modify_graph(graph):
    graph.add_node(create_node(1))
    graph.add_node(create_node(2))
    graph.add_edge(create_edge(1, 1, 2))

    edges = graph.get_edges()
    edges.clear()

    assert 1 in graph.edges

def test_add_node_success(graph):
    node = create_node(1)

    graph.add_node(node)

    assert 1 in graph.nodes
    assert graph.nodes[1] is node


def test_add_duplicate_node_raises_error(graph):
    node1 = create_node(1)
    node2 = create_node(1)

    graph.add_node(node1)

    with pytest.raises(ValueError, match="Node already exists"):
        graph.add_node(node2)

    assert len(graph.nodes) == 1

def test_add_edge_success(graph):
    graph.add_node(create_node(1))
    graph.add_node(create_node(2))

    edge = create_edge(1, 1, 2)

    graph.add_edge(edge)

    assert 1 in graph.edges
    assert graph.edges[1] is edge


def test_add_edge_without_source_node_raises_error(graph):
    graph.add_node(create_node(2))

    edge = create_edge(1, 1, 2)

    with pytest.raises(ValueError, match="Both nodes must belong to the graph"):
        graph.add_edge(edge)

    assert len(graph.edges) == 0


def test_add_edge_without_target_node_raises_error(graph):
    graph.add_node(create_node(1))

    edge = create_edge(1, 1, 2)

    with pytest.raises(ValueError, match="Both nodes must belong to the graph"):
        graph.add_edge(edge)

    assert len(graph.edges) == 0


def test_add_edge_with_both_nodes_missing_raises_error(graph):
    edge = create_edge(1, 1, 2)

    with pytest.raises(ValueError):
        graph.add_edge(edge)


def test_add_duplicate_edge_raises_error(graph):
    graph.add_node(create_node(1))
    graph.add_node(create_node(2))

    edge1 = create_edge(1, 1, 2)
    edge2 = create_edge(1, 2, 1)

    graph.add_edge(edge1)

    with pytest.raises(ValueError, match="Edge already exists"):
        graph.add_edge(edge2)

    assert len(graph.edges) == 1

def test_delete_node_success(graph):
    node = create_node(1)
    graph.add_node(node)

    graph.delete_node(1)

    assert 1 not in graph.nodes


def test_delete_nonexistent_node_raises_error(graph):
    with pytest.raises(KeyError, match="Node does not exist"):
        graph.delete_node(1)


def test_delete_node_also_deletes_connected_edges(graph):
    graph.add_node(create_node(1))
    graph.add_node(create_node(2))
    graph.add_node(create_node(3))

    graph.add_edge(create_edge(1, 1, 2))
    graph.add_edge(create_edge(2, 2, 3))
    graph.add_edge(create_edge(3, 1, 3))

    graph.delete_node(2)

    assert 2 not in graph.nodes
    assert 1 not in graph.edges
    assert 2 not in graph.edges
    assert 3 in graph.edges


def test_delete_node_without_edges(graph):
    graph.add_node(create_node(1))

    graph.delete_node(1)

    assert graph.nodes == {}
    assert graph.edges == {}

def test_delete_edge_success(graph):
    graph.add_node(create_node(1))
    graph.add_node(create_node(2))
    graph.add_edge(create_edge(1, 1, 2))

    graph.delete_edge(1)

    assert 1 not in graph.edges


def test_delete_nonexistent_edge_raises_error(graph):
    with pytest.raises(KeyError, match="Edge does not exist"):
        graph.delete_edge(1)

def test_is_directed_returns_false(graph):
    assert graph.is_directed() is False


def test_is_directed_returns_true(monkeypatch):
    monkeypatch.setattr(Graph, "next_id", 1)

    graph = Graph(directed=True)

    assert graph.is_directed() is True

def test_find_existing_node(graph):
    node = create_node(1)
    graph.add_node(node)

    result = graph.find_node(1)

    assert result is node


def test_find_nonexistent_node_returns_none(graph):
    assert graph.find_node(100) is None


def test_directed_graph_without_cycle(monkeypatch):
    monkeypatch.setattr(Graph, "next_id", 1)
    graph = Graph(directed=True)

    for node_id in range(1, 4):
        graph.add_node(create_node(node_id))

    graph.add_edge(create_edge(1, 1, 2))
    graph.add_edge(create_edge(2, 2, 3))

    assert graph.is_cycled() is False


def test_directed_graph_with_cycle(monkeypatch):
    monkeypatch.setattr(Graph, "next_id", 1)
    graph = Graph(directed=True)

    for node_id in range(1, 4):
        graph.add_node(create_node(node_id))

    graph.add_edge(create_edge(1, 1, 2))
    graph.add_edge(create_edge(2, 2, 3))
    graph.add_edge(create_edge(3, 3, 1))

    assert graph.is_cycled() is True


def test_directed_graph_with_self_loop(monkeypatch):
    monkeypatch.setattr(Graph, "next_id", 1)
    graph = Graph(directed=True)

    graph.add_node(create_node(1))
    graph.add_edge(create_edge(1, 1, 1))

    assert graph.is_cycled() is True


def test_undirected_graph_without_cycle(graph):
    for node_id in range(1, 4):
        graph.add_node(create_node(node_id))

    graph.add_edge(create_edge(1, 1, 2))
    graph.add_edge(create_edge(2, 2, 3))

    assert graph.is_cycled() is False


def test_undirected_graph_with_cycle(graph):
    for node_id in range(1, 4):
        graph.add_node(create_node(node_id))

    graph.add_edge(create_edge(1, 1, 2))
    graph.add_edge(create_edge(2, 2, 3))
    graph.add_edge(create_edge(3, 3, 1))

    assert graph.is_cycled() is True


def test_undirected_graph_with_self_loop(graph):
    graph.add_node(create_node(1))
    graph.add_edge(create_edge(1, 1, 1))

    assert graph.is_cycled() is True


def test_empty_graph_is_not_cycled(graph):
    assert graph.is_cycled() is False


def test_graph_with_isolated_nodes_is_not_cycled(graph):
    for node_id in range(1, 5):
        graph.add_node(create_node(node_id))

    assert graph.is_cycled() is False


def test_disconnected_graph_with_cycle(graph):
    for node_id in range(1, 6):
        graph.add_node(create_node(node_id))

    #nema ciklus
    graph.add_edge(create_edge(1, 1, 2))

    #ima ciklus
    graph.add_edge(create_edge(2, 3, 4))
    graph.add_edge(create_edge(3, 4, 5))
    graph.add_edge(create_edge(4, 5, 3))

    assert graph.is_cycled() is True
