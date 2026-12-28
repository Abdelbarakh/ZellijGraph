"""Build a deterministic, bounded Plotly graph with escaped labels."""
from html import escape

import networkx as nx
import plotly.graph_objects as go

from src.store import GraphView


def graph_figure(view: GraphView, theme: str | None = None) -> go.Figure:
    graph = nx.Graph()
    graph.add_nodes_from(view.entities)
    graph.add_edges_from((edge.subject, edge.object) for edge in view.edges)
    positions = nx.spring_layout(graph, seed=29, k=1.5 / max(1, len(graph)) ** 0.5)
    # Fill the available atlas rather than leaving a horizontal chain in a large empty canvas.
    if len(positions) > 2:
        for axis in (0, 1):
            coordinates = [point[axis] for point in positions.values()]
            low, high = min(coordinates), max(coordinates)
            if high - low > 0.15:
                for point in positions.values():
                    point[axis] = 2 * (point[axis] - low) / (high - low) - 1
    x_edges: list[float | None] = []
    y_edges: list[float | None] = []
    mid_x: list[float] = []
    mid_y: list[float] = []
    edge_info: list[str] = []
    for edge in view.edges:
        x1, y1 = positions[edge.subject]
        x2, y2 = positions[edge.object]
        x_edges.extend((float(x1), float(x2), None))
        y_edges.extend((float(y1), float(y2), None))
        mid_x.append(float((x1 + x2) / 2))
        mid_y.append(float((y1 + y2) / 2))
        edge_info.append(
            f"{escape(view.entities[edge.subject])} → <b>{escape(edge.predicate)}</b> → "
            f"{escape(view.entities[edge.object])}<br>" + "<br>".join(escape(s) for s in edge.provenances)
        )
    colors = ["#00A8B5" if view.distances.get(node) == 0 else "#8264F9" for node in graph]
    sizes = [28 if view.distances.get(node) == 0 else min(24, 15 + graph.degree(node) * 2) for node in graph]
    labels = [escape(view.entities[node]) for node in graph]
    visible_labels = [escape(name if len(name) <= 17 else name[:15] + "…") for name in (view.entities[node] for node in graph)]
    textfont = {"size": 12}
    if theme in {"dark", "light"}:
        textfont["color"] = "#E6E0FF" if theme == "dark" else "#34275B"
    hover = [f"<b>{label}</b><br>{graph.degree(node)} connected entities" for label, node in zip(labels, graph)]
    nodes = go.Scatter(
        x=[float(positions[n][0]) for n in graph], y=[float(positions[n][1]) for n in graph],
        mode="markers+text", text=visible_labels, textposition=["top center" if i % 2 == 0 else "bottom center" for i in range(len(labels))], hovertext=hover, hoverinfo="text",
        textfont=textfont,
        marker={"size": sizes, "color": colors, "symbol": "diamond", "line": {"width": 1.8, "color": "#D0C6FF"}},
        name="Entities", showlegend=False,
    )
    figure = go.Figure(data=[
        go.Scatter(x=x_edges, y=y_edges, mode="lines", line={"width": 2.2, "color": "#8582AA"},
                   hoverinfo="skip", showlegend=False),
        go.Scatter(x=mid_x, y=mid_y, mode="markers", marker={"size": 12, "color": "#9FA2B9", "opacity": 0.06},
                   hovertext=edge_info, hoverinfo="text", showlegend=False),
        nodes,
    ])
    figure.update_layout(
        height=430, margin={"l": 20, "r": 20, "t": 32, "b": 12}, dragmode="pan",
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        xaxis={"showgrid": False, "showticklabels": False, "zeroline": False, "range": [-1.4, 1.4]},
        yaxis={"showgrid": False, "showticklabels": False, "zeroline": False, "range": [-1.4, 1.4]},
        hoverlabel={"font_size": 12},
    )
    return figure
