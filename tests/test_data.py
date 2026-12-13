import io
import math

import pandas as pd

from bandcoach.data import clean_band, clean_frame, normalize_text, parse_criteria, remove_leakage


def test_clean_band_values():
    assert clean_band("7\r\r") == 7.0
    assert clean_band("6.5\r\r\r") == 6.5
    assert clean_band("6\n\n\n\r\r\r") == 6.0
    assert clean_band("<4\r") == 3.5
    assert math.isnan(clean_band("abc"))
    assert math.isnan(clean_band("10"))
    assert math.isnan(clean_band(None))


def test_clean_frame_drops_bad_rows():
    csv = io.StringIO(
        "prompt,essay,evaluation,band\n"
        'Q1,Essay one,"Task Achievement (6.5) x",7\r\r\n'
        "Q2,Essay two,eval,<4\r\n"
        "Q3,,eval,6\n"
        "Q4,Essay four,eval,abc\n"
    )
    df = clean_frame(pd.read_csv(csv))
    assert list(df.columns) == ["prompt", "essay", "band", "tr", "cc", "lr", "gra"]
    assert df["essay"].tolist() == ["Essay one", "Essay two"]
    assert df["band"].tolist() == [7.0, 3.5]
    assert df["tr"].iloc[0] == 6.5


def test_parse_criteria_bold_parentheses():
    text = (
        "**Task Achievement (6.5)** good. **Coherence and Cohesion (7.0)** fine. "
        "**Lexical Resource (6.0)** ok. **Grammatical Range and Accuracy (6.5)** fine."
    )
    assert parse_criteria(text) == {"tr": 6.5, "cc": 7.0, "lr": 6.0, "gra": 6.5}


def test_parse_criteria_markdown_headings():
    text = "### Task Response: 5\nnotes\n### Coherence & Cohesion: 5.5\nmore notes\n"
    c = parse_criteria(text)
    assert c["tr"] == 5.0
    assert c["cc"] == 5.5
    assert math.isnan(c["lr"])
    assert math.isnan(c["gra"])


def test_parse_criteria_band_score_line():
    text = (
        "**Lexical Resource (Vocabulary):**\n- some text\n"
        "- Suggested Band Score (Lexical Resource): 6"
    )
    assert parse_criteria(text)["lr"] == 6.0


def test_parse_criteria_missing_text():
    c = parse_criteria(None)
    assert all(math.isnan(v) for v in c.values())


def test_remove_leakage():
    pool = pd.DataFrame({"essay": ["Hello  World", "Other essay", "Third"], "band": [6, 7, 5]})
    test = pd.DataFrame({"essay": ["hello world\n"], "band": [6]})
    out = remove_leakage(pool, test)
    assert out["essay"].tolist() == ["Other essay", "Third"]
    test_set = {normalize_text(e) for e in test["essay"]}
    assert not any(normalize_text(e) in test_set for e in out["essay"])
