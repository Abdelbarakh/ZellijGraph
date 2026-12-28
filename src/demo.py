"""Synthetic industrial knowledge graph; no real person or company records."""
from src.models import Triple

_DEMO = (
    ("Production line", "contains", "Vision station", "Demo · Process map §1"),
    ("Production line", "produces", "Precision sleeve", "Demo · Process map §1"),
    ("Vision station", "captures", "Inspection image", "Demo · Work instruction §2"),
    ("Inspection image", "evaluated by", "Defect model", "Demo · Work instruction §2"),
    ("Defect model", "detects", "Surface anomaly", "Demo · Model card §3"),
    ("Surface anomaly", "triggers", "Quality review", "Demo · Escalation plan §4"),
    ("Quality review", "creates", "Audit record", "Demo · Escalation plan §4"),
    ("Quality review", "uses", "Control plan", "Demo · Quality manual §5"),
    ("Control plan", "defines", "Inspection criteria", "Demo · Quality manual §5"),
    ("Inspection criteria", "applies to", "Precision sleeve", "Demo · Quality manual §5"),
    ("Audit record", "stored in", "Knowledge base", "Demo · Data flow §6"),
    ("Knowledge base", "supports", "Quality review", "Demo · Data flow §6"),
)


def sample_triples() -> list[Triple]:
    return [Triple.validated(*row) for row in _DEMO]
