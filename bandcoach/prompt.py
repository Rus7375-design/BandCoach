"""Build the scoring prompt, with or without few-shot examples."""

from __future__ import annotations

import math

SYSTEM_PROMPT = """You are an experienced IELTS Writing examiner. You score Academic Writing \
Task 2 essays against the four public IELTS band descriptors:

- task_response: does the essay answer every part of the question, with a clear position \
and relevant, extended, supported ideas?
- coherence_cohesion: logical organisation, clear paragraphing, a clear progression of ideas, \
accurate and varied linking that is not mechanical.
- lexical_resource: range and precision of vocabulary, collocation, spelling and word formation.
- grammatical_range_accuracy: range of structures (including complex sentences) and how many \
sentences are error-free; punctuation.

Each criterion gets a band from 0 to 9 in steps of 0.5. Essays under 250 words are penalised \
in task_response.

Then list the most important concrete errors (at most 8). For each one:
- "original": copy the wrong fragment EXACTLY as it appears in the essay (a few words to one \
sentence; do not fix spelling or spacing in the copy);
- "corrected": the fixed version of that fragment;
- "reason": one short sentence a student can understand.

Answer with ONE JSON object and nothing else, in this exact shape:
{"criteria": {"task_response": 6.0, "coherence_cohesion": 6.5, "lexical_resource": 6.0, \
"grammatical_range_accuracy": 5.5}, "overall": 6.0, "corrections": [{"original": "...", \
"corrected": "...", "reason": "..."}]}"""

RETRY_NOTE = (
    "\n\nYour previous answer could not be used because it was not valid JSON in the required "
    "shape, or a band was not a number from 0 to 9 in steps of 0.5. Answer again with only "
    "the JSON object."
)


def _fmt_band(value) -> str:
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return "n/a"
    return f"{float(value):.1f}"


def format_example(i: int, ex: dict) -> str:
    """One scored example essay as text. `ex` has keys prompt, essay, band, tr, cc, lr, gra."""
    return (
        f"### Example {i}\n"
        f"Question: {ex['prompt']}\n\n"
        f"Essay:\n{ex['essay']}\n\n"
        f"Human scores: task_response {_fmt_band(ex.get('tr'))}, "
        f"coherence_cohesion {_fmt_band(ex.get('cc'))}, "
        f"lexical_resource {_fmt_band(ex.get('lr'))}, "
        f"grammatical_range_accuracy {_fmt_band(ex.get('gra'))}, "
        f"overall {_fmt_band(ex.get('band'))}"
    )


def build_prompt(question: str, essay: str, examples: list[dict] | None = None) -> tuple[str, str]:
    """Return (system, user) text. With no examples this is the zero-shot prompt."""
    parts = []
    if examples:
        parts.append(
            "Here are scored essays from our sample set, to calibrate your scale. "
            "Do not copy their scores; score the new essay on its own merits.\n"
        )
        parts.extend(format_example(i, ex) for i, ex in enumerate(examples, start=1))
        parts.append("---\nNow score this new essay.\n")
    parts.append(f"Question: {question.strip()}\n\nEssay:\n{essay.strip()}")
    return SYSTEM_PROMPT, "\n\n".join(parts)
