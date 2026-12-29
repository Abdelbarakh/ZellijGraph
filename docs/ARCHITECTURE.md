# Architecture

## Responsibilities

| Module | Contract |
|---|---|
| `models.py` | Validate canonical display strings and immutable triples. |
| `parser.py` | Parse explicit delimited relationships without guessing semantics. |
| `store.py` | Own session-local entities and directed labeled edges; validate staged mutations, deduplicate evidence and enforce budgets. |
| `visualization.py` | Build a Plotly figure from a defensive GraphView copy using deterministic NetworkX layout. |
| `app.py` | Render controls and evidence, orchestrate actions, report known validation errors and offer exports. |

## Data model

An entity has a Unicode-normalized casefolded key and a display name. Edges are keyed by `(subject key, relation key, object key)`. A logical edge contains one or more distinct source strings. An evidence source is a user-provided label, not a verified claim. Self-links are rejected for this MVP.

## Traversal and performance

Breadth-first search visits adjacent nodes in either direction with an explicit one-to-three-hop depth. Returned edges retain their original directions. Time complexity is O(V+E); the renderer uses a deterministic spring layout for at most 120 entities. Batch staging uses O(V+E) memory; this is deliberately simple at the bounded scale. There is no model/token cost, external query service, or database connection.

## Data lifecycle

Each browser session owns its own GraphStore object. Initially it includes synthetic examples. The operator can add, remove, clear, or export data. Export is JSON initiated by the user. There is no automatic cloud persistence; browser refresh/reconnection semantics depend on Streamlit's session lifetime.

## Design language

Light uses frost lavender, ink violet and cyan punctuation; dark uses deep indigo, lilac and the same cyan. The node diamonds and pixel emblem connect the brand to a geometric knowledge atlas. Typography remains legible for long labels rather than applying a pixel font to body text. The graph occupies the principal desktop area; controls stack on narrower screens. Native Streamlit light and dark theming is used instead of custom JS.

## Data flow

```mermaid
flowchart LR
  A[Explicit triples] --> B[Parse and validate]
  B --> C[Session graph store]
  C --> D[Neighborhood traversal]
  D --> E[Visualization and provenance]
```
