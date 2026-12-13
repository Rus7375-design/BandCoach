"""Tests for llm.py and pipeline.py. The real API is never called: _call_api is mocked."""

import json

import pytest

from bandcoach import llm
from bandcoach.pipeline import grade_essay
from bandcoach.scoring import ScoringError

ESSAY = "Many people thinks that technology is good for everyone in the world today."

VALID = json.dumps(
    {
        "criteria": {
            "task_response": 6.0,
            "coherence_cohesion": 6.0,
            "lexical_resource": 6.5,
            "grammatical_range_accuracy": 6.5,
        },
        "overall": 6.5,
        "corrections": [{"original": "people thinks", "corrected": "people think", "reason": "Agreement."}],
    }
)


@pytest.fixture
def tmp_cache(tmp_path, monkeypatch):
    monkeypatch.setattr(llm, "CACHE_DIR", tmp_path)
    return tmp_path


def test_call_llm_caches_on_disk(tmp_cache, monkeypatch):
    calls = []

    def fake_api(model, system, user):
        calls.append(user)
        return "answer"

    monkeypatch.setattr(llm, "_call_api", fake_api)
    assert llm.call_llm("sys", "user", model="m") == "answer"
    assert llm.call_llm("sys", "user", model="m") == "answer"
    assert len(calls) == 1  # second call came from the cache
    assert len(list(tmp_cache.glob("*.json"))) == 1


def test_cache_key_depends_on_model_and_prompt():
    a = llm.cache_key("m1", "s", "u")
    assert a == llm.cache_key("m1", "s", "u")
    assert a != llm.cache_key("m2", "s", "u")
    assert a != llm.cache_key("m1", "s", "u2")


def test_missing_key_gives_clear_error(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    monkeypatch.setattr(llm, "_client", None)
    with pytest.raises(llm.LLMError, match="ANTHROPIC_API_KEY"):
        llm._get_client()


def test_grade_essay_zero_shot():
    result = grade_essay("Q?", ESSAY, retriever=None, llm=lambda s, u: VALID)
    assert result.overall == 6.5  # mean 6.25 -> 6.5
    assert result.corrections[0].corrected == "people think"
    assert result.examples_used == []


def test_grade_essay_retries_once_on_bad_json():
    answers = iter(["sorry, not json", VALID])
    prompts = []

    def fake_llm(system, user):
        prompts.append(user)
        return next(answers)

    result = grade_essay("Q?", ESSAY, llm=fake_llm)
    assert result.overall == 6.5
    assert len(prompts) == 2 and prompts[1] != prompts[0]


def test_grade_essay_gives_up_after_one_retry():
    with pytest.raises(ScoringError):
        grade_essay("Q?", ESSAY, llm=lambda s, u: "still not json")


def test_grade_essay_few_shot_uses_retriever():
    class FakeRetriever:
        def top_k(self, essay, k=3):
            return [{"prompt": "q", "essay": "example essay text", "band": 7.0}]

    seen = {}

    def fake_llm(system, user):
        seen["user"] = user
        return VALID

    result = grade_essay("Q?", ESSAY, retriever=FakeRetriever(), llm=fake_llm)
    assert "example essay text" in seen["user"]
    assert len(result.examples_used) == 1
