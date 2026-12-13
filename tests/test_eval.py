import importlib.util
import math
from pathlib import Path

import pandas as pd

_path = Path(__file__).resolve().parents[1] / "eval" / "run_eval.py"
_spec = importlib.util.spec_from_file_location("run_eval", _path)
run_eval = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(run_eval)


def test_metrics_hand_example():
    m = run_eval.metrics([6, 7, 5, 8], [6.5, 7, 7, 8])
    assert math.isclose(m["mae"], (0.5 + 0 + 2 + 0) / 4)
    assert m["within_05"] == 75.0
    assert m["within_10"] == 75.0
    assert 0 < m["pearson"] <= 1


def test_metrics_pearson_nan():
    assert math.isnan(run_eval.metrics([6, 6], [5, 7])["pearson"])
    assert math.isnan(run_eval.metrics([6], [6])["pearson"])


def _frame():
    bands = [4, 5, 6, 7, 8] * 10
    return pd.DataFrame({"prompt": "q", "essay": [f"e{i}" for i in range(50)], "band": bands}, index=range(100, 150))


def test_stratified_sample():
    df = _frame()
    a = run_eval.stratified_sample(df, 10, seed=1)
    b = run_eval.stratified_sample(df, 10, seed=1)
    assert len(a) == 10
    assert a.equals(b)
    assert set(a["band"]) == {4, 5, 6, 7, 8}
    assert a["essay_id"].between(100, 149).all()
    assert len(run_eval.stratified_sample(df, 500, seed=1)) == 50
