"""Validate the LLM's JSON answer and compute the overall IELTS band.

The LLM is never trusted blindly:
- the answer must be a JSON object with four criterion bands and a list of corrections;
- every band must be a number from 0 to 9 in steps of 0.5;
- the overall band is recomputed here from the four criteria (official rounding rule),
  the model's own overall band is kept only for comparison;
- a correction is kept only if its quoted "original" text really appears in the essay
  (the quote check from our proposal), so the model cannot invent errors.
"""

from __future__ import annotations

import json
import math
import re
from dataclasses import dataclass, field

CRITERIA = (
    "task_response",
    "coherence_cohesion",
    "lexical_resource",
    "grammatical_range_accuracy",
)

CRITERIA_LABELS = {
    "task_response": "Task Response",
    "coherence_cohesion": "Coherence & Cohesion",
    "lexical_resource": "Lexical Resource",
    "grammatical_range_accuracy": "Grammatical Range & Accuracy",
}


class ScoringError(ValueError):
    """The LLM answer is not valid JSON or does not match the expected schema."""


@dataclass
class Correction:
    original: str
    corrected: str
    reason: str


@dataclass
class ScoreResult:
    criteria: dict[str, float]
    overall: float
    corrections: list[Correction]
    model_overall: float | None = None
    dropped_corrections: list[Correction] = field(default_factory=list)
    examples_used: list[dict] = field(default_factory=list)


def is_valid_band(value) -> bool:
    """True if value is a number in [0, 9] that is a multiple of 0.5."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    if math.isnan(value) or value < 0 or value > 9:
        return False
    return float(value * 2).is_integer()


def round_overall(bands) -> float:
    """Official IELTS rule: average of the criteria, rounded to the nearest 0.5.

    An average ending in .25 rounds up to .5 and one ending in .75 rounds up to the next
    whole band (ties go up), e.g. 6.25 -> 6.5, 6.75 -> 7.0, 6.125 -> 6.0.
    """
    bands = list(bands)
    if not bands:
        raise ValueError("no bands to average")
    mean = sum(bands) / len(bands)
    return math.floor(mean * 2 + 0.5) / 2


def parse_llm_json(text: str) -> dict:
    """Extract and parse the JSON object from the model's text answer."""
    if not text or not text.strip():
        raise ScoringError("empty answer")
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip())
    start, end = cleaned.find("{"), cleaned.rfind("}")
    if start == -1 or end <= start:
        raise ScoringError("no JSON object in the answer")
    try:
        data = json.loads(cleaned[start : end + 1])
    except json.JSONDecodeError as exc:
        raise ScoringError(f"invalid JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise ScoringError("JSON answer is not an object")
    return data


def _normalize(text: str) -> str:
    """Lower-case and collapse whitespace and quote styles, for the quote check."""
    text = text.replace("’", "'").replace("‘", "'")
    text = text.replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", text).strip().lower()


def quote_in_essay(quote: str, essay: str) -> bool:
    """True if the quoted fragment appears in the essay (ignoring case and spacing)."""
    q = _normalize(quote)
    return bool(q) and q in _normalize(essay)


def validate_result(data: dict, essay: str) -> ScoreResult:
    """Check the parsed JSON against the schema and build a ScoreResult."""
    raw_criteria = data.get("criteria")
    if not isinstance(raw_criteria, dict):
        raise ScoringError("'criteria' must be an object")

    criteria: dict[str, float] = {}
    for name in CRITERIA:
        value = raw_criteria.get(name)
        if not is_valid_band(value):
            raise ScoringError(f"criterion '{name}' has an invalid band: {value!r}")
        criteria[name] = float(value)

    model_overall = data.get("overall")
    model_overall = float(model_overall) if is_valid_band(model_overall) else None

    raw_corrections = data.get("corrections", [])
    if not isinstance(raw_corrections, list):
        raise ScoringError("'corrections' must be a list")

    kept: list[Correction] = []
    dropped: list[Correction] = []
    for item in raw_corrections:
        if not isinstance(item, dict):
            continue
        fields = [item.get(k) for k in ("original", "corrected", "reason")]
        if not all(isinstance(f, str) and f.strip() for f in fields):
            continue
        corr = Correction(*(f.strip() for f in fields))
        (kept if quote_in_essay(corr.original, essay) else dropped).append(corr)

    return ScoreResult(
        criteria=criteria,
        overall=round_overall(criteria.values()),
        corrections=kept,
        model_overall=model_overall,
        dropped_corrections=dropped,
    )
