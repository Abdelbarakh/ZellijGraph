<p align="center"><img src="assets/logo.png" width="108" alt="ZellijGraph emblem"></p>
<h1 align="center">ZellijGraph</h1>
<p align="center">A visual, provenance-first knowledge graph workbench.</p>
<p align="center">
  <a href="https://github.com/Abdelbarakh/ZellijGraph/actions/workflows/tests.yml"><img src="https://github.com/Abdelbarakh/ZellijGraph/actions/workflows/tests.yml/badge.svg" alt="Tests"></a>
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/NetworkX-graph_engine-7254D9" alt="NetworkX">
  <img src="https://img.shields.io/badge/Plotly-interactive_graph-3C4B70?logo=plotly" alt="Plotly">
  <img src="https://img.shields.io/badge/License-MIT-146659" alt="MIT">
</p>

<!-- zellij-ci-status -->
> **Working research preview — CI status (29 Dec 2026).** [Application tests passed](https://github.com/Abdelbarakh/ZellijGraph/actions/runs/52431954500); the [live browser demo](https://abdelbarakh.github.io/ZellijGraph/app/) is available. The **Engineering quality** badge is red because its dependency audit reports **one upstream Pillow 13.0.0 advisory** ([CVE-2026-137940](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9)), not because the application tests or coverage job failed. No patched release was listed at review time. [Exact failing job and technical explanation](docs/ENGINEERING.md#current-ci-status).
<!-- /zellij-ci-status -->

<!-- zellij-language-nav -->
**English** · [العربية](docs/README_ar.md) · [Deutsch](docs/README_de.md) · [Français](docs/README_fr.md) · [हिन्दी](docs/README_hi.md) · [Español](docs/README_es.md) · [Português (Brasil)](docs/README_pt-BR.md) · [简体中文](docs/README_zh-CN.md) · [日本語](docs/README_ja.md) · [한국어](docs/README_ko.md) · [Türkçe](docs/README_tr.md)
<!-- /zellij-language-nav -->

**Case study:** [Engineering case study](docs/CASE_STUDY.md) · [Portfolio overview](https://abdelbarakh.github.io/case-studies/zellijgraph/)

ZellijGraph converts explicit entity relationships into an interactive, navigable graph. Focus on an entity, explore its neighborhood, and inspect where each relationship came from. A lightweight Python prototype that runs without paid APIs, an external graph database, a model download, or a GPU.


**Zellij Studio · [Project website](https://abdelbarakh.github.io/ZellijGraph/)** · [Share feedback](https://github.com/Abdelbarakh/ZellijGraph/issues)


<!-- technical-navigation:start -->
**Engineering & technical documentation:** [Engineering quality](docs/ENGINEERING.md) · [Architecture & data flow](docs/ARCHITECTURE.md) · [Inline workflow diagram](#architecture) · [Engineering case study](docs/CASE_STUDY.md) · [Threat model](docs/THREAT_MODEL.md) · [CI & build status](https://github.com/Abdelbarakh/ZellijGraph/actions) · [Tests & verification](#testing)
<!-- technical-navigation:end -->

<!-- platform-access:start -->
## Downloads & quick install

[![Windows: Source](docs/platform-badges/windows.svg)](#quick-start) [![Linux: Source](https://img.shields.io/badge/Linux-Source-555555?style=for-the-badge&logo=linux&logoColor=white)](#quick-start) [![macOS: Source](https://img.shields.io/badge/macOS-Source-555555?style=for-the-badge&logo=apple&logoColor=white)](#quick-start) [![Android: Browser](https://img.shields.io/badge/Android-Browser-21834F?style=for-the-badge&logo=android&logoColor=white)](https://abdelbarakh.github.io/ZellijGraph/app/) [![iOS: Browser](https://img.shields.io/badge/iOS-Browser-555555?style=for-the-badge&logo=apple&logoColor=white)](https://abdelbarakh.github.io/ZellijGraph/app/) [![Web: Open](https://img.shields.io/badge/Web-Open-165DAB?style=for-the-badge&logo=googlechrome&logoColor=white)](https://abdelbarakh.github.io/ZellijGraph/app/)

- **Desktop:** [Run from source](#quick-start) with Python; Windows, Linux and macOS are source-based targets, not published native installers. Compatibility and test coverage vary by OS.
- **Mobile / Web:** [Open the browser edition](https://abdelbarakh.github.io/ZellijGraph/app/) on Android, iPhone/iPad or desktop. The browser edition is not a native APK or iOS app; see the project limitations below.

![Google Play: Not listed](https://img.shields.io/badge/Google%20Play-Not%20listed-666666?style=for-the-badge&logo=googleplay&logoColor=white) ![App Store: Not listed](https://img.shields.io/badge/App%20Store-Not%20listed-666666?style=for-the-badge&logo=appstore&logoColor=white)

No verified store listing is linked. Store badges indicate availability status, not download buttons.
<!-- platform-access:end -->

## Features

- Enter one relationship or import explicit `subject | relation | object` triples.
- Case-insensitive entity and relationship deduplication while retaining original display spelling.
- Multiple source records per relationship, with provenance visible in the evidence table.
- Interactive Plotly network with a deterministic NetworkX layout, hover details, zoom and pan.
- Explore incoming and outgoing connections up to three hops; inspect directed edges.
- Export JSON, remove relationships, clear the session graph and reload synthetic examples.
- Responsive violet/cyan interface with custom light and dark color palettes. Switch via Streamlit’s top-right menu.

## Screenshots

Actual browser captures of the synthetic sample graph, in custom light and dark themes.

| Light | Dark |
|---|---|
| ![Light mode desktop](assets/screenshots/desktop-light.png) | ![Dark mode desktop](assets/screenshots/desktop-dark.png) |
| <img src="assets/screenshots/mobile-light.png" width="300" alt="Light mode phone"> | <img src="assets/screenshots/mobile-dark.png" width="300" alt="Dark mode phone"> |

## Quick start

Python 3.12 is the tested runtime.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

### Linux or macOS

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
```

Open the printed local URL. On Streamlit Community Cloud, select `main` and `app.py` when deploying. No secret values are required. The initial graph is synthetic; it can be cleared before adding public or authorized data.

## Try it

1. Explore the sample production-line graph and select **Vision station** in **Focus entity**.
2. Change connection depth to `2` or `3` and inspect the evidence table.
3. Add a relationship with Subject `Inspection image`, Relation `reviewed by`, Object `Quality team`, Source `Example report · Page 1`.
4. Import multiple relationships using an explicit source label:

```text
Quality team | follows | Control plan
Control plan | defines | Inspection procedure
Inspection procedure | applies to | Product
```

5. Download the graph as JSON. Export includes user-entered source labels and is initiated by the user.

## Architecture

```mermaid
flowchart LR
    A[Streamlit workbench] --> B[Manual input / triple parser]
    B --> C[Validated immutable Triple]
    C --> D[GraphStore : session memory]
    A --> E[Neighborhood query]
    D --> E
    E --> F[GraphView]
    F --> G[NetworkX layout]
    G --> H[Plotly network]
    F --> I[Evidence table]
    D --> J[JSON export]
```

This modular monolith separates UI, validation, graph storage, parser, and visualization. The bounded in-memory graph stores directed labeled edges and their evidence; NetworkX computes the visualization and the application uses breadth-first search for neighborhoods. See [architecture](docs/ARCHITECTURE.md) and [threat model](docs/THREAT_MODEL.md).

### Repository tree

```text
ZellijGraph/
├── app.py                     # Responsive Streamlit dashboard
├── assets/logo.png            # Original pixel emblem
├── src/
│   ├── models.py              # Typed triples, evidence and bounds
│   ├── parser.py              # Explicit triple parser
│   ├── store.py               # Atomic graph mutations and traversal
│   ├── visualization.py       # NetworkX + Plotly figure
│   └── demo.py                # Synthetic industrial graph
├── tests/
├── scripts/capture_demo.py    # Browser preview capture
├── .github/workflows/         # CI and screenshot workflows
├── .streamlit/config.toml     # Light/dark palettes
└── docs/                      # Architecture and threat model
```

## Use cases

| Domain | Example |
|---|---|
| Industrial quality | Trace the connection between a sensor, defect, control plan and audit record |
| Research | Record a concept, a claim and its cited paper section |
| Security engineering | Map systems, control dependencies and policy ownership |
| Knowledge management | Browse explicit links between procedures, teams and documents |

## Testing

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m ruff check .
```

Local verification: 31 automated tests passed; Ruff and dependency checks passed. Chromium captured both themes on desktop (1440×1240) and phone (430×932), and verified the expected background colors. Tests exercise graph mutations, normalization, evidence retention, graph limits, atomicity, parser validation, traversal, independent state, export, HTML escaping and Streamlit interaction. `scripts/capture_demo.py` takes desktop and mobile images in both color schemes; its GitHub Actions workflow runs Chromium and publishes actual captures as an artifact when successful.

## Security and limitations

- The graph is local to the current Streamlit session; it is not a permanent database and there is no user login. The session may be reset, and public hosts should not receive private data.
- The parser accepts explicitly delimited triples. It does **not** infer facts from prose, call an LLM, perform semantic reasoning, verify source labels, or implement GraphRAG retrieval.
- Inputs, entities, edges and provenance records are bounded; mutations validate and stage before committing. User text is escaped for chart labels.
- The visualization uses undirected geometry because it displays a relationship network; directed relationships remain explicit in edge hover and the evidence table. Multiple edges can share geometry.
- A small local graph is the scope; multiuser persistence, authentication, graph-database scale, and richer extraction are future work.

[Security policy](SECURITY.md) · [MIT License](LICENSE)

## Website and browser edition

**[Launch the interactive browser edition](https://abdelbarakh.github.io/ZellijGraph/app/)** — no installation or account required. This is a separate, browser-native implementation of the project's core workflow. It does not run the Python backend; the original full application is unchanged. See the browser page for feature differences.

[Public project showcase](https://abdelbarakh.github.io/ZellijGraph/) presents actual screenshots and installation instructions. GitHub Pages serves static content only; run the Python application locally as documented above.


## Preview releases

[Public pre-releases and source archives](https://github.com/Abdelbarakh/ZellijGraph/releases) · [Release notes](docs/RELEASE_PREVIEW.md). The animated screenshot preview, when published, is attached to the pre-release; the browser application remains available from the live demo link above.

## Engineering & contribution

[![Engineering quality](https://github.com/Abdelbarakh/ZellijGraph/actions/workflows/engineering-quality.yml/badge.svg)](https://github.com/Abdelbarakh/ZellijGraph/actions/workflows/engineering-quality.yml)

[Architecture](docs/ARCHITECTURE.md) · [Engineering checks](docs/ENGINEERING.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

The workflow badge reflects the aggregate result, including dependency auditing. See [current CI status and known advisory](docs/ENGINEERING.md#current-ci-status) for the exact failing job and verified passing checks. This remains a research preview.


## Portfolio review

[Portfolio case study](https://abdelbarakh.github.io/case-studies/zellijgraph/) · [QA snapshot and limitations](docs/CASE_STUDY.md#portfolio-qa-snapshot--29-december-2026) · [Current CI and deployments](https://github.com/Abdelbarakh/ZellijGraph/actions)
