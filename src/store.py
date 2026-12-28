"""Bounded, atomic in-memory graph storage and neighborhood queries."""
import json
from collections import deque
from collections.abc import Iterable
from dataclasses import dataclass

from src.models import MAX_BATCH, MAX_NAME, Evidence, Triple, ValidationError, clean_text, key_for

MAX_NODES = 120
MAX_EDGES = 250
MAX_PROVENANCES = 500


@dataclass(frozen=True, slots=True)
class GraphView:
    entities: dict[str, str]
    edges: tuple[Evidence, ...]
    distances: dict[str, int]


class GraphStore:
    """Session-local repository. Mutations validate first and commit as a single unit."""

    def __init__(self) -> None:
        self._entities: dict[str, str] = {}
        self._edges: dict[tuple[str, str, str], Evidence] = {}

    @property
    def counts(self) -> tuple[int, int, int]:
        return len(self._entities), len(self._edges), sum(len(e.provenances) for e in self._edges.values())

    def add_many(self, triples: Iterable[Triple]) -> tuple[int, int]:
        entities = self._entities.copy()
        edges = self._edges.copy()
        added = duplicates = 0
        for index, row in enumerate(triples, start=1):
            if index > MAX_BATCH:
                raise ValidationError(f"A batch may contain at most {MAX_BATCH} relationships.")
            if not isinstance(row, Triple):
                raise ValidationError("Each relationship must be a Triple.")
            value = Triple.validated(row.subject, row.predicate, row.object, row.provenance)
            subject, object_ = key_for(value.subject), key_for(value.object)
            if subject == object_:
                raise ValidationError("A relationship must connect two different entities.")
            key = (subject, key_for(value.predicate), object_)
            old = edges.get(key)
            if old and value.provenance in old.provenances:
                duplicates += 1
                continue
            entities.setdefault(subject, value.subject)
            entities.setdefault(object_, value.object)
            sources = (*old.provenances, value.provenance) if old else (value.provenance,)
            edges[key] = Evidence(subject, old.predicate if old else value.predicate, object_, sources)
            added += 1
        if len(entities) > MAX_NODES or len(edges) > MAX_EDGES:
            raise ValidationError(f"Graph limited to {MAX_NODES} entities and {MAX_EDGES} relationships.")
        if sum(len(edge.provenances) for edge in edges.values()) > MAX_PROVENANCES:
            raise ValidationError(f"Graph limited to {MAX_PROVENANCES} source records.")
        self._entities, self._edges = entities, edges
        return added, duplicates

    def entities(self) -> dict[str, str]:
        return dict(sorted(self._entities.items(), key=lambda pair: pair[1].casefold()))

    def query(self, focus: str | None = None, depth: int = 1) -> GraphView:
        if isinstance(depth, bool) or not isinstance(depth, int) or not 1 <= depth <= 3:
            raise ValidationError("Choose a depth from 1 to 3.")
        if focus is None:
            return GraphView(self.entities(), tuple(self._edges.values()), {})
        focus = key_for(clean_text(focus, label="Entity", limit=MAX_NAME))
        if focus not in self._entities:
            raise ValidationError("Entity is not in this graph.")
        adjacency: dict[str, set[str]] = {node: set() for node in self._entities}
        for edge in self._edges.values():
            adjacency[edge.subject].add(edge.object)
            adjacency[edge.object].add(edge.subject)
        distances = {focus: 0}
        queue = deque([focus])
        while queue:
            node = queue.popleft()
            if distances[node] == depth:
                continue
            for neighbor in sorted(adjacency[node]):
                if neighbor not in distances:
                    distances[neighbor] = distances[node] + 1
                    queue.append(neighbor)
        edges = tuple(e for e in self._edges.values() if e.subject in distances and e.object in distances)
        return GraphView({key: value for key, value in self.entities().items() if key in distances}, edges, distances)

    def remove_edge(self, subject: str, predicate: str, object_: str) -> bool:
        values = Triple.validated(subject, predicate, object_, "removal")
        key = tuple(key_for(part) for part in (values.subject, values.predicate, values.object))
        if key not in self._edges:
            return False
        self._edges.pop(key)
        live = {key for e in self._edges.values() for key in (e.subject, e.object)}
        self._entities = {key: value for key, value in self._entities.items() if key in live}
        return True

    def clear(self) -> None:
        self._entities.clear()
        self._edges.clear()

    def export_json(self) -> str:
        rows = [
            {"subject": self._entities[e.subject], "relation": e.predicate,
             "object": self._entities[e.object], "sources": list(e.provenances)}
            for e in self._edges.values()
        ]
        return json.dumps({"schema_version": 1, "relationships": rows}, ensure_ascii=False, indent=2)
