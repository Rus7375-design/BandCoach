import numpy as np
import pandas as pd
import pytest

from bandcoach.prompt import build_prompt
from bandcoach.retrieval import Retriever, select_diverse

VOCAB = ["school", "health", "money", "city", "travel"]


def fake_embed(texts):
    """Bag-of-words over a tiny vocabulary: deterministic and fast, no model download."""
    return np.array([[t.lower().count(w) + 0.01 for w in VOCAB] for t in texts], dtype=float)


def make_pool():
    return pd.DataFrame(
        {
            "prompt": ["q1", "q2", "q3", "q4"],
            "essay": ["school school school", "school school health", "money money", "city travel"],
            "band": [6.0, 6.0, 7.0, 5.0],
            "tr": [6.0, 6.0, 7.0, 5.0],
            "cc": [6.0, 6.0, 7.0, 5.0],
            "lr": [6.0, 6.0, 7.0, 5.0],
            "gra": [6.0, 6.0, 7.0, 5.0],
        }
    )


def test_zero_shot_prompt_has_no_examples():
    system, user = build_prompt("Q?", "My essay.")
    assert "JSON" in system
    assert "Example" not in user
    assert "My essay." in user


def test_few_shot_prompt_contains_examples_and_scores():
    examples = make_pool().to_dict("records")[:2]
    _, user = build_prompt("Q?", "My essay.", examples)
    assert "### Example 1" in user and "### Example 2" in user
    assert "school school school" in user
    assert "overall 6.0" in user
    assert user.rstrip().endswith("My essay.")


def test_example_with_missing_criterion_shows_na():
    ex = {"prompt": "q", "essay": "e", "band": 6.0, "tr": float("nan")}
    _, user = build_prompt("Q?", "E", [ex])
    assert "task_response n/a" in user


def test_top_k_returns_most_similar_first():
    r = Retriever(make_pool(), embed_fn=fake_embed, use_cache=False)
    top = r.top_k("school school", k=2, diverse=False)
    assert [t["prompt"] for t in top] == ["q1", "q2"]
    assert top[0]["similarity"] >= top[1]["similarity"]


def test_top_k_prefers_different_bands():
    r = Retriever(make_pool(), embed_fn=fake_embed, use_cache=False)
    top = r.top_k("school school", k=3, diverse=True)
    assert len(top) == 3
    assert len({t["band"] for t in top}) == 3


def test_select_diverse_fills_up_when_bands_repeat():
    assert select_diverse([0, 1, 2], [6.0, 6.0, 6.0], 2) == [0, 1]
    assert select_diverse([0, 1, 2], [6.0, 6.0, 7.0], 2) == [0, 2]


def test_pool_must_have_required_columns():
    with pytest.raises(ValueError):
        Retriever(pd.DataFrame({"essay": ["x"]}), embed_fn=fake_embed, use_cache=False)
