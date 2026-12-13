"""Baseline: simple text features + Ridge regression (system 1 in PLAN.md)."""

from __future__ import annotations

import re

import numpy as np
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

FEATURE_NAMES = ["word_count", "avg_sentence_len", "type_token_ratio", "n_paragraphs", "long_word_share"]


def features(essay: str) -> list[float]:
    """Five simple features. Paragraphs: blocks split on blank lines; if that gives
    only one block, split on single newlines instead. Empty essay -> all zeros."""
    essay = essay or ""
    words = re.findall(r"[A-Za-z']+", essay)
    sentences = [s for s in re.split(r"[.!?]+", essay) if s.strip()]
    blocks = [b for b in re.split(r"\n\s*\n", essay) if b.strip()]
    if len(blocks) <= 1:
        blocks = [b for b in essay.split("\n") if b.strip()]

    n = len(words)
    if n == 0:
        return [0.0] * len(FEATURE_NAMES)
    unique = len({w.lower() for w in words})
    long_words = sum(1 for w in words if len(w.replace("'", "")) >= 7)
    return [
        float(n),
        n / max(len(sentences), 1),
        unique / n,
        float(len(blocks)),
        long_words / n,
    ]


def to_band(x):
    """Clip to 0..9 and round to the nearest 0.5."""
    return np.round(np.clip(np.asarray(x, dtype=float), 0, 9) * 2) / 2


class BaselineModel:
    def __init__(self):
        self.model = Pipeline([("scale", StandardScaler()), ("ridge", Ridge(alpha=1.0))])

    def fit(self, essays, bands):
        X = np.array([features(e) for e in essays])
        self.model.fit(X, np.asarray(bands, dtype=float))
        return self

    def predict(self, essays) -> np.ndarray:
        X = np.array([features(e) for e in essays])
        return to_band(self.model.predict(X))

    def fit_pool(self, pool_df):
        return self.fit(pool_df["essay"], pool_df["band"])
