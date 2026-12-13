import importlib.util
from pathlib import Path

import pandas as pd
import pytest

spec = importlib.util.spec_from_file_location("analyze", Path("eval/analyze.py"))
analyze_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(analyze_mod)


def preds():
    return pd.DataFrame(
        {
            "essay_id": [1, 2, 3, 4],
            "label": [4.0, 5.5, 7.0, 8.0],
            "baseline": [5.0, 5.5, 6.0, 6.0],
            "zero_shot": [4.0, 5.0, 6.0, 6.0],
            "few_shot": [4.0, 5.5, 6.5, 7.0],
        }
    )


def test_label_group():
    assert analyze_mod.label_group(3.5) == "4.5 and below"
    assert analyze_mod.label_group(6.0) == "5.0-6.0"
    assert analyze_mod.label_group(9.0) == "6.5 and above"
    with pytest.raises(ValueError):
        analyze_mod.label_group(9.5)


def test_bias_sign_and_shares():
    bias, _ = analyze_mod.analyze(preds())
    assert bias.loc["zero_shot", "mean signed error"] == pytest.approx(-0.875)
    assert bias.loc["baseline", "share predicted too high"] == pytest.approx(0.25)
    assert bias.loc["few_shot", "share predicted too low"] == pytest.approx(0.5)


def test_mae_by_group():
    _, by_group = analyze_mod.analyze(preds())
    assert list(by_group.index) == ["4.5 and below", "5.0-6.0", "6.5 and above"]
    assert by_group.loc["6.5 and above", "zero_shot"] == pytest.approx(1.5)
    assert by_group.loc["6.5 and above", "n"] == 2


def test_markdown_has_tables():
    text = analyze_mod.to_markdown(*analyze_mod.analyze(preds()))
    assert "| zero_shot | -0.88 |" in text
    assert "## MAE by label range" in text
