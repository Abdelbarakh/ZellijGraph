"""Deterministic extraction of explicit triples, not general NLP."""
from src.models import MAX_BATCH, MAX_BATCH_CHARS, Triple, ValidationError


def parse_triples(text: str, provenance: str) -> list[Triple]:
    """Parse one 'subject | relation | object' triple per nonblank line."""
    if not isinstance(text, str) or len(text) > MAX_BATCH_CHARS:
        raise ValidationError(f"Batch must be text of at most {MAX_BATCH_CHARS} characters.")
    triples: list[Triple] = []
    for number, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue
        if len(triples) >= MAX_BATCH:
            raise ValidationError(f"Batch may contain at most {MAX_BATCH} relationships.")
        parts = line.split("|")
        if len(parts) != 3:
            raise ValidationError(f"Line {number}: expected subject | relation | object.")
        try:
            triples.append(Triple.validated(*parts, provenance))
        except ValidationError as exc:
            raise ValidationError(f"Line {number}: {exc}") from exc
    if not triples:
        raise ValidationError("Enter at least one relationship.")
    return triples
