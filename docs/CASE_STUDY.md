# ZellijGraph — engineering case study

**Explore explicit relationships with inspectable source labels.**

[Portfolio case study](https://abdelbarakh.github.io/case-studies/zellijgraph/) · [Browser edition](https://abdelbarakh.github.io/ZellijGraph/app/) · [Source at reviewed revision](https://github.com/Abdelbarakh/ZellijGraph/tree/3f920b6b388de30c2026e01317a848c705f1ed76)

## Problem and requirements

A researcher or systems engineer needs to understand related entities and distinguish asserted relationships from their provenance.

Parse explicit triples, validate and deduplicate, keep original edge direction and source labels, traverse bounded neighborhoods and export data.

## Proposed solution and scope

A session graph store stages mutations and exposes directed relationships; a deterministic layout and traversal make the graph inspectable.

Browser edition provides local graph traversal/export; full Python app uses NetworkX and Plotly. No automatic knowledge extraction or verified truth of user-supplied evidence.

## My contribution — evidence and boundaries

The public repository is maintained under the Abdelbarakh account; reviewed commit history contains commits attributed to that account. The implementation and engineering records linked here are the verifiable portfolio contribution. The exact division of human-written, AI-assisted or other work is not independently established; no claim of sole authorship or enterprise deployment is made. [Commit history](https://github.com/Abdelbarakh/ZellijGraph/commits/main) · [Reviewed source](https://github.com/Abdelbarakh/ZellijGraph/tree/3f920b6b388de30c2026e01317a848c705f1ed76).

## Architecture

**Stack:** Python · Streamlit · NetworkX · Plotly · pytest.

```mermaid
flowchart LR
 A[Explicit triples] --> B[Parse validate]
 B --> C[Session graph store]
 C --> D[Bounded BFS]
 D --> E[Graph and provenance]
```

[Detailed architecture](ARCHITECTURE.md)

## Key engineering decisions and alternatives

- Explicit relationships instead of speculative model-generated links.
- Bounded staged in-memory graph rather than an external graph database.
- BFS traverses in either direction while retaining original directed edges.

These are observable design tradeoffs from the implementation and documentation, not a reconstruction of undocumented historical decision meetings.

## Implementation and technical challenges

`src/models.py` normalizes immutable triples; `src/parser.py` parses delimiters; `src/store.py` stages and deduplicates relationship evidence; `src/visualization.py` creates deterministic NetworkX and Plotly views.

- Explicit triples, evidence labels and case-insensitive deduplication
- One-to-three-hop neighborhood, directed graph and JSON export
- Bounded synthetic graph and manual editing

## Results and reproducibility

31 tests passed; 185/189 src lines covered (97.88%). Browser preview workflow passed. No production graph benchmark or extraction accuracy result.

Evidence: [Engineering workflow run](https://github.com/Abdelbarakh/ZellijGraph/actions/runs/52434863506) · [Application CI run](https://github.com/Abdelbarakh/ZellijGraph/actions/runs/52434863556) · [Engineering details](ENGINEERING.md). These are scoped recorded results, not customer or production outcomes. A passing test does not prove security or complete application coverage. No claimed adoption, revenue or time savings.

To reproduce, clone the repository, use the reviewed revision above and execute from its root in an isolated environment. No private credentials or external sends are required for these checks.

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m streamlit run app.py
```

Use synthetic examples and non-confidential input. Optional network-dependent functionality is outside offline test guarantees.

## Known limitations and security considerations

Evidence labels are user assertions, not independently verified. Limit of 120 entities for layout; session data may disappear; no automatic ingestion. Documented dependency audit remains failing.

[Security policy](../SECURITY.md) · [Engineering checks](ENGINEERING.md)

## Future improvements

Larger graph benchmarks, persistent authenticated store, independent evidence verification and richer traversal. These are proposed improvements, not shipped capabilities.

## Application evidence

![Existing application capture from project repository; synthetic/demo data](../assets/screenshots/desktop-dark.png)

Existing application capture from the repository. It may show the full local edition rather than the separate browser implementation; it is not production evidence.


## Portfolio QA snapshot — 29 December 2026

Reviewed commit [`8d83c04cd311`](https://github.com/Abdelbarakh/ZellijGraph/commit/8d83c04cd31142ff508d22b30ee12bfb41e44bc3). These are observed workflow outcomes for that commit, not a guarantee of current or production reliability.

- [Browser previews](https://github.com/Abdelbarakh/ZellijGraph/actions/runs/52546150750): **success**.
- [Publish project showcase](https://github.com/Abdelbarakh/ZellijGraph/actions/runs/52546150777): **success**.
- [Engineering quality](https://github.com/Abdelbarakh/ZellijGraph/actions/runs/52546150767): **failure**.
- [Tests](https://github.com/Abdelbarakh/ZellijGraph/actions/runs/52546150763): **success**.

The coverage/test jobs passed, but the dependency audit reported one known vulnerability in one package. The audit remains a failing gate; package identity and fixed version must be verified before remediation.

[Portfolio case study](https://abdelbarakh.github.io/case-studies/zellijgraph/) · [Engineering checks](ENGINEERING.md) · [Current Actions](https://github.com/Abdelbarakh/ZellijGraph/actions)
