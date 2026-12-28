import json
from itertools import repeat

import pytest

from src.demo import sample_triples
from src.models import Triple, ValidationError
from src.parser import parse_triples
from src.store import MAX_NODES, GraphStore
from src.visualization import graph_figure


def triple(a, b, relation="connects", source="notes §1"):
    return Triple.validated(a, relation, b, source)


def test_demo_contains_provenance():
    graph = GraphStore()
    graph.add_many(sample_triples())
    assert graph.counts == (11, 12, 12)
    assert all(edge.provenances for edge in graph.query().edges)


def test_empty_graph_and_figure():
    graph = GraphStore()
    assert graph.counts == (0, 0, 0)
    assert len(graph_figure(graph.query()).data[2].x) == 0


def test_deduplicates_names_and_edges_but_keeps_distinct_sources():
    graph = GraphStore()
    assert graph.add_many([triple("Vision Station", "Image")]) == (1, 0)
    assert graph.add_many([triple("vision  station", "image")]) == (0, 1)
    assert graph.add_many([triple("VISION STATION", "Image", source="notes §2")]) == (1, 0)
    assert graph.counts == (2, 1, 2)
    assert set(graph.entities().values()) == {"Vision Station", "Image"}
    assert graph.query().edges[0].provenances == ("notes §1", "notes §2")


def test_bidirectional_neighborhood_with_depth_and_isolated_components():
    graph = GraphStore()
    graph.add_many([triple("A", "B"), triple("C", "B"), triple("C", "D"), triple("X", "Y")])
    assert set(graph.query("b", 1).entities) == {"a", "b", "c"}
    view = graph.query("a", 3)
    assert set(view.entities) == {"a", "b", "c", "d"}
    assert view.distances == {"a": 0, "b": 1, "c": 2, "d": 3}
    assert len(view.edges) == 3


@pytest.mark.parametrize("invalid", ["", "\t", "A" * 81, "a\x00b", "a\nb"])
def test_entity_validation(invalid):
    with pytest.raises(ValidationError):
        triple(invalid, "Target")


@pytest.mark.parametrize("depth", [0, 4, True, 1.5])
def test_depth_validation(depth):
    with pytest.raises(ValidationError):
        GraphStore().query(depth=depth)


def test_unknown_entity():
    with pytest.raises(ValidationError, match="not in this graph"):
        GraphStore().query("unknown")


def test_atomic_validation_of_self_link():
    graph = GraphStore()
    graph.add_many([triple("Old", "Node")])
    with pytest.raises(ValidationError, match="different entities"):
        graph.add_many([triple("New", "Value"), triple("same", "SAME")])
    assert graph.counts == (2, 1, 1)
    assert "new" not in graph.entities()


def test_store_revalidates_bypassed_constructor():
    graph = GraphStore()
    with pytest.raises(ValidationError):
        graph.add_many([Triple("", "p", "x", "source")])
    assert graph.counts == (0, 0, 0)


def test_batch_bound_is_atomic():
    graph = GraphStore()
    with pytest.raises(ValidationError, match="batch"):
        graph.add_many(repeat(triple("A", "B"), 41))
    assert graph.counts == (0, 0, 0)


def test_node_limit_is_atomic():
    graph = GraphStore()
    pairs = [triple(f"Entity {i}", f"Entity {i+1}") for i in range(0, MAX_NODES, 2)]
    for i in range(0, len(pairs), 40):
        graph.add_many(pairs[i:i+40])
    assert graph.counts[0] == MAX_NODES
    with pytest.raises(ValidationError, match="limited"):
        graph.add_many([triple("New", "Another")])
    assert graph.counts[0] == MAX_NODES


def test_parse_explicit_triples():
    rows = parse_triples("A | relates to | B\n\nB | belongs to | C", "Report · Page 2")
    assert len(rows) == 2
    assert rows[0] == Triple("A", "relates to", "B", "Report · Page 2")


@pytest.mark.parametrize("value", ["", "missing separators", "A|B|C|D", "A||C", "A|B|C\nwrong"])
def test_malformed_batch(value):
    with pytest.raises(ValidationError):
        parse_triples(value, "source")


def test_parser_limits():
    with pytest.raises(ValidationError):
        parse_triples("A|B|C\n" * 41, "source")
    with pytest.raises(ValidationError):
        parse_triples("A" * 8193, "source")


def test_removal_prunes_nodes_and_preserves_others():
    graph = GraphStore()
    graph.add_many([triple("A", "B"), triple("B", "C")])
    assert graph.remove_edge("a", "CONNECTS", "B")
    assert not graph.remove_edge("a", "CONNECTS", "B")
    assert set(graph.entities()) == {"b", "c"}
    graph.clear()
    assert graph.counts == (0, 0, 0)


def test_session_stores_are_independent():
    first, second = GraphStore(), GraphStore()
    first.add_many([triple("A", "B")])
    assert second.counts == (0, 0, 0)


def test_export_contains_display_names_and_evidence():
    graph = GraphStore()
    graph.add_many([triple("A", "B"), triple("A", "B", source="page 2")])
    assert json.loads(graph.export_json())["relationships"] == [
        {"subject": "A", "relation": "connects", "object": "B", "sources": ["notes §1", "page 2"]}
    ]


def test_figure_has_escaped_labels_and_deterministic_layout():
    graph = GraphStore()
    graph.add_many([triple("<script>", "Other", "<b>", "<img src=x>")])
    first, second = graph_figure(graph.query()), graph_figure(graph.query())
    assert "&lt;script&gt;" in first.data[2].text
    assert "&lt;img src=x&gt;" in first.data[1].hovertext[0]
    assert tuple(first.data[2].x) == tuple(second.data[2].x)
