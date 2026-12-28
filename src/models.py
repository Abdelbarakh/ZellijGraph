"""Immutable domain objects and strict text normalization."""
import unicodedata
from dataclasses import dataclass

MAX_NAME = 80
MAX_RELATION = 60
MAX_SOURCE = 160
MAX_BATCH = 40
MAX_BATCH_CHARS = 8_192


class ValidationError(ValueError):
    """An input is malformed or would exceed an MVP resource limit."""


def clean_text(value: str, *, label: str, limit: int) -> str:
    if not isinstance(value, str):
        raise ValidationError(f"{label} must be text.")
    if len(value) > limit or any(not c.isprintable() for c in value):
        raise ValidationError(f"{label} must use at most {limit} printable characters.")
    result = " ".join(unicodedata.normalize("NFC", value).split())
    if not result or len(result) > limit:
        raise ValidationError(f"{label} must contain 1–{limit} characters.")
    return result


def key_for(value: str) -> str:
    """Use normalized case-insensitive keys, while retaining display spelling."""
    return unicodedata.normalize("NFC", value.casefold())


@dataclass(frozen=True, slots=True)
class Triple:
    subject: str
    predicate: str
    object: str
    provenance: str

    @classmethod
    def validated(cls, subject: str, predicate: str, object_: str, provenance: str) -> "Triple":
        return cls(
            clean_text(subject, label="Subject", limit=MAX_NAME),
            clean_text(predicate, label="Relation", limit=MAX_RELATION),
            clean_text(object_, label="Object", limit=MAX_NAME),
            clean_text(provenance, label="Source", limit=MAX_SOURCE),
        )


@dataclass(frozen=True, slots=True)
class Evidence:
    """Evidence for a logical edge, with normalized endpoint keys."""
    subject: str
    predicate: str
    object: str
    provenances: tuple[str, ...]
