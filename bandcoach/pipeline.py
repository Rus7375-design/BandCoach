"""End-to-end scoring: retrieval -> prompt -> LLM -> validation.

`grade_essay` is used by the Streamlit app and by eval/run_eval.py:
- retriever=None  -> zero-shot (system 2 in PLAN.md)
- retriever given -> few-shot with the k most similar scored essays (system 3, our system)
"""

from __future__ import annotations

from typing import Callable

from bandcoach.llm import call_llm
from bandcoach.prompt import RETRY_NOTE, build_prompt
from bandcoach.retrieval import Retriever
from bandcoach.scoring import ScoreResult, ScoringError, parse_llm_json, validate_result

LLMFn = Callable[[str, str], str]


def grade_essay(
    question: str,
    essay: str,
    retriever: Retriever | None = None,
    k: int = 3,
    llm: LLMFn = call_llm,
) -> ScoreResult:
    """Score one essay. Retries once if the answer is not valid JSON; then raises ScoringError."""
    examples = retriever.top_k(essay, k=k) if retriever is not None else []
    system, user = build_prompt(question, essay, examples)

    try:
        result = validate_result(parse_llm_json(llm(system, user)), essay)
    except ScoringError:
        # The retry prompt differs, so it gets its own cache entry.
        result = validate_result(parse_llm_json(llm(system, user + RETRY_NOTE)), essay)

    result.examples_used = examples
    return result
