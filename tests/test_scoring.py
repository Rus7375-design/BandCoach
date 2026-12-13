import pytest

from bandcoach.scoring import (
    ScoringError,
    is_valid_band,
    parse_llm_json,
    quote_in_essay,
    round_overall,
    validate_result,
)

ESSAY = "Many people thinks that technology is good. In my opinion, it have many advantages."

GOOD = {
    "criteria": {
        "task_response": 6.0,
        "coherence_cohesion": 6.5,
        "lexical_resource": 6.0,
        "grammatical_range_accuracy": 5.5,
    },
    "overall": 6.0,
    "corrections": [
        {"original": "Many people thinks", "corrected": "Many people think", "reason": "Plural subject."},
        {"original": "this sentence is not in the essay", "corrected": "x", "reason": "invented"},
    ],
}


@pytest.mark.parametrize(
    "bands, expected",
    [
        ([6, 6, 6, 6], 6.0),
        ([6, 6.5, 6, 6.5], 6.5),  # mean 6.25 -> rounds up to 6.5
        ([7, 7, 7, 6], 7.0),  # mean 6.75 -> rounds up to 7.0
        ([6, 6, 6, 6.5], 6.0),  # mean 6.125 -> 6.0
        ([6, 6, 6.5, 7], 6.5),  # mean 6.375 -> 6.5
        ([9, 9, 9, 9], 9.0),
        ([0, 0, 0, 0], 0.0),
    ],
)
def test_round_overall(bands, expected):
    assert round_overall(bands) == expected


@pytest.mark.parametrize("value", [0, 0.5, 6, 6.5, 9, 9.0])
def test_valid_bands(value):
    assert is_valid_band(value)


@pytest.mark.parametrize("value", [-0.5, 9.5, 6.3, "6", None, True, float("nan")])
def test_invalid_bands(value):
    assert not is_valid_band(value)


def test_parse_plain_and_fenced_json():
    assert parse_llm_json('{"a": 1}') == {"a": 1}
    assert parse_llm_json('```json\n{"a": 1}\n```') == {"a": 1}
    assert parse_llm_json('Here you go: {"a": 1} hope it helps') == {"a": 1}


@pytest.mark.parametrize("text", ["", "no json here", "{broken", "[1, 2]"])
def test_parse_rejects_bad_answers(text):
    with pytest.raises(ScoringError):
        parse_llm_json(text)


def test_validate_recomputes_overall_and_checks_quotes():
    result = validate_result(GOOD, ESSAY)
    assert result.overall == 6.0  # mean 6.0
    assert result.model_overall == 6.0
    assert [c.original for c in result.corrections] == ["Many people thinks"]
    assert len(result.dropped_corrections) == 1


def test_validate_ignores_wrong_model_overall():
    data = {**GOOD, "overall": 8.5}
    assert validate_result(data, ESSAY).overall == 6.0


def test_validate_rejects_out_of_range_band():
    data = {**GOOD, "criteria": {**GOOD["criteria"], "lexical_resource": 10}}
    with pytest.raises(ScoringError):
        validate_result(data, ESSAY)


def test_validate_rejects_missing_criterion():
    criteria = dict(GOOD["criteria"])
    del criteria["task_response"]
    with pytest.raises(ScoringError):
        validate_result({**GOOD, "criteria": criteria}, ESSAY)


def test_validate_skips_malformed_corrections():
    data = {**GOOD, "corrections": [{"original": "it have"}, "text", {"original": "it have", "corrected": "it has", "reason": "Agreement."}]}
    result = validate_result(data, ESSAY)
    assert len(result.corrections) == 1


def test_quote_check_ignores_case_spacing_and_curly_quotes():
    essay = "It’s   a  Good idea."
    assert quote_in_essay("it's a good idea", essay)
    assert not quote_in_essay("a bad idea", essay)
    assert not quote_in_essay("   ", essay)
