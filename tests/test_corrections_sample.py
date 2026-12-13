import importlib.util
from pathlib import Path

from bandcoach.scoring import Correction, ScoreResult

spec = importlib.util.spec_from_file_location("corrections_sample", Path("eval/corrections_sample.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

CRITERIA = {
    "task_response": 6.0,
    "coherence_cohesion": 6.0,
    "lexical_resource": 6.5,
    "grammatical_range_accuracy": 5.5,
}


def result(kept, dropped):
    return ScoreResult(
        criteria=CRITERIA,
        overall=6.0,
        corrections=[Correction(f"wrong {i}", f"right {i}", "reason | with pipe") for i in range(kept)],
        dropped_corrections=[Correction("x", "y", "z") for _ in range(dropped)],
    )


def test_render_counts_quote_validity():
    text = mod.render_check([(10, 6.5, result(3, 1)), (11, 5.0, result(1, 0))])
    assert "4 of 5 suggested corrections" in text
    assert "(80%)" in text
    assert "## Essay 10 — label 6.5, predicted 6.0" in text


def test_render_rows_have_empty_rating_columns_and_escape_pipes():
    text = mod.render_check([(10, 6.5, result(1, 0))])
    assert "| 1 | wrong 0 | right 0 | reason \\| with pipe |  |  |  |" in text


def test_render_handles_no_corrections():
    text = mod.render_check([(12, 7.0, result(0, 0))])
    assert "(no corrections)" in text
    assert "(n/a)" in text
