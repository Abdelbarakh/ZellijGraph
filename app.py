"""ZellijGraph interactive knowledge-graph workbench."""
from pathlib import Path

import streamlit as st

from src.demo import sample_triples
from src.models import Triple, ValidationError
from src.parser import parse_triples
from src.store import GraphStore
from src.visualization import graph_figure

ROOT = Path(__file__).parent
st.set_page_config(page_title="ZellijGraph | Knowledge atlas", page_icon=str(ROOT / "assets/logo.png"), layout="wide")
st.markdown("""
<style>
.block-container {max-width: 1340px; padding-top: 2rem; padding-bottom: 3rem}
h1, h2, h3 {letter-spacing: -.035em}
.st-key-map [data-testid="stPlotlyChart"] {border-radius: 12px;}
.st-key-metrics [data-testid="stMetric"] {min-width: 0}
@media (max-width: 640px) {
  .block-container {padding: 1.8rem 1rem 2rem}
  .st-key-metrics [data-testid="stHorizontalBlock"] {flex-wrap: nowrap; gap: .4rem}
  .st-key-metrics [data-testid="stColumn"] {min-width: 0; width: 0 !important; flex: 1 1 0}
  .st-key-metrics [data-testid="stMetric"] {padding: .5rem}
  .st-key-metrics [data-testid="stMetricValue"] {font-size: 1.4rem}
}
</style>
""", unsafe_allow_html=True)


def set_notice(kind: str, message: str) -> None:
    st.session_state.notice = (kind, message)


def save(triples: list[Triple]) -> None:
    added, duplicates = store.add_many(triples)
    set_notice("success", f"{added} source record(s) added · {duplicates} duplicate(s) skipped.")
    st.rerun()


if "graph_store" not in st.session_state:
    st.session_state.graph_store = GraphStore()
    st.session_state.graph_store.add_many(sample_triples())
store = st.session_state.graph_store

# Small pixel glyph, not a decorative full-screen hero: the graph itself is the main visual.
with st.container(horizontal=True, vertical_alignment="center"):
    st.image(str(ROOT / "assets/logo.png"), width=72)
    with st.container():
        st.title("ZellijGraph")
        st.caption("Map relationships. Follow connections. Keep the evidence.")

if "notice" in st.session_state:
    kind, notice = st.session_state.pop("notice")
    {"success": st.success, "info": st.info}[kind](notice)

nodes, edges, evidence = store.counts
with st.container(key="metrics"):
    for col, label, value in zip(st.columns(3), ("Entities", "Links", "Evidence"), (nodes, edges, evidence)):
        col.metric(label, value, border=True)

map_col, editor = st.columns([7, 4], gap="medium")
with map_col.container(border=True, key="map"):
    st.subheader("Explore the graph")
    entities = store.entities()
    focus = st.selectbox(
        "Focus entity", [None, *entities.values()],
        format_func=lambda value: "Entire graph" if value is None else value,
        key="focus_entity",
    )
    depth = st.slider("Connection depth", min_value=1, max_value=3, value=1, disabled=focus is None)
    view = store.query(focus, depth)
    if view.entities:
        theme = getattr(getattr(st.context, "theme", None), "type", None)
        st.plotly_chart(graph_figure(view, theme=theme), width="stretch", config={"displaylogo": False, "scrollZoom": True})
        st.caption(f"{len(view.entities)} visible entities · {len(view.edges)} visible relationships · hover to inspect; drag to pan")
    else:
        st.info("Your graph is empty. Add a relationship or load the sample graph to begin.")
    with st.expander("Relationship evidence", expanded=True):
        if view.edges:
            rows = [
                {"From": view.entities[e.subject], "Relation": e.predicate,
                 "To": view.entities[e.object], "Sources": " | ".join(e.provenances)}
                for e in view.edges
            ]
            st.dataframe(rows, hide_index=True, width="stretch")
        else:
            st.caption("No relationships to show.")

with editor.container(border=True):
    st.subheader("Add knowledge")
    with st.form("relationship", clear_on_submit=False):
        subject = st.text_input("Subject", placeholder="Vision station", max_chars=80)
        relation = st.text_input("Relation", placeholder="captures", max_chars=60)
        object_ = st.text_input("Object", placeholder="Inspection image", max_chars=80)
        source = st.text_input("Source / provenance", placeholder="Process map · Section 2", max_chars=160)
        submitted = st.form_submit_button("Add relationship", type="primary", width="stretch")
        if submitted:
            try:
                save([Triple.validated(subject, relation, object_, source)])
            except ValidationError as exc:
                st.error(str(exc))
    with st.expander("Import multiple relationships"):
        with st.form("batch", clear_on_submit=False):
            raw = st.text_area("Triples", placeholder="Subject | relation | object\nExample | describes | topic", max_chars=8192, height=126)
            batch_source = st.text_input("Source for this batch", max_chars=160, placeholder="Research notes · Page 1")
            st.caption("One explicit triple per line. This parser does not infer facts from prose.")
            if st.form_submit_button("Import triples", width="stretch"):
                try:
                    save(parse_triples(raw, batch_source))
                except ValidationError as exc:
                    st.error(str(exc))

with editor.container(border=True):
    st.subheader("Manage graph")
    if st.button("Load sample graph", width="stretch"):
        try:
            save(sample_triples())
        except ValidationError as exc:
            st.error(str(exc))
    st.download_button("Export relationships", data=store.export_json(), file_name="zellijgraph-relationships.json", mime="application/json", disabled=edges == 0, width="stretch")
    with st.expander("Remove data"):
        complete = store.query()
        options = [None, *range(len(complete.edges))]
        def edge_label(index: int | None) -> str:
            if index is None:
                return "Choose a relationship"
            e = complete.edges[index]
            return f"{complete.entities[e.subject]} · {e.predicate} · {complete.entities[e.object]}"
        index = st.selectbox("Relationship to remove", options, format_func=edge_label)
        if st.button("Remove relationship", disabled=index is None, width="stretch") and index is not None:
            e = complete.edges[index]
            store.remove_edge(complete.entities[e.subject], e.predicate, complete.entities[e.object])
            st.session_state.pop("focus_entity", None)
            set_notice("info", "Relationship and its source records removed.")
            st.rerun()
        confirmed = st.checkbox("Confirm clearing this session's graph", key="confirm_clear")
        if st.button("Clear graph", disabled=not confirmed or not edges, width="stretch"):
            store.clear()
            st.session_state.pop("focus_entity", None)
            set_notice("info", "Your session graph was cleared.")
            st.rerun()
    st.caption("Session-only storage · No external AI APIs. Avoid confidential data on public hosts.")
