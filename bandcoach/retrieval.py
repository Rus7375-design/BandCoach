"""Find the scored pool essays most similar to a new essay.

Embeddings: sentence-transformers all-MiniLM-L6-v2 (runs locally), cosine similarity in numpy.
The pool must be the TRAIN split only; test essays never go in here (see data.py).
Pool embeddings are cached on disk, keyed by a hash of the pool texts.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Callable

import numpy as np
import pandas as pd

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
EMB_CACHE_DIR = Path("cache/embeddings")

EmbedFn = Callable[[list[str]], np.ndarray]

_st_model = None


def default_embed(texts: list[str]) -> np.ndarray:
    """Embed texts with MiniLM; returns L2-normalised vectors."""
    global _st_model
    if _st_model is None:
        from sentence_transformers import SentenceTransformer

        _st_model = SentenceTransformer(MODEL_NAME)
    return _st_model.encode(
        texts, batch_size=64, normalize_embeddings=True, show_progress_bar=len(texts) > 200
    )


def _normalize_rows(m: np.ndarray) -> np.ndarray:
    m = np.asarray(m, dtype=np.float32)
    norms = np.linalg.norm(m, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    return m / norms


def select_diverse(order: list[int], bands: list[float], k: int) -> list[int]:
    """Pick k indices from `order` (most similar first), preferring different bands.

    First pass takes the most similar essay of each new band; if fewer than k bands
    exist among the candidates, the rest is filled with the next most similar essays.
    """
    chosen: list[int] = []
    seen: set[float] = set()
    for i in order:
        if bands[i] not in seen:
            chosen.append(i)
            seen.add(bands[i])
        if len(chosen) == k:
            return chosen
    for i in order:
        if i not in chosen:
            chosen.append(i)
        if len(chosen) == k:
            break
    return chosen


class Retriever:
    """Top-k similar scored essays from a pool DataFrame.

    The pool needs columns: prompt, essay, band (and optionally tr, cc, lr, gra).
    """

    def __init__(self, pool: pd.DataFrame, embed_fn: EmbedFn | None = None, use_cache: bool = True):
        missing = {"prompt", "essay", "band"} - set(pool.columns)
        if missing:
            raise ValueError(f"pool is missing columns: {sorted(missing)}")
        self.pool = pool.reset_index(drop=True)
        self.embed_fn = embed_fn or default_embed
        self.vectors = self._pool_vectors(use_cache)

    def _pool_vectors(self, use_cache: bool) -> np.ndarray:
        texts = self.pool["essay"].astype(str).tolist()
        digest = hashlib.sha256("\x1f".join(texts).encode("utf-8")).hexdigest()[:16]
        path = EMB_CACHE_DIR / f"pool-{digest}.npy"
        if use_cache and path.exists():
            return np.load(path)
        vectors = _normalize_rows(self.embed_fn(texts))
        if use_cache:
            path.parent.mkdir(parents=True, exist_ok=True)
            np.save(path, vectors)
        return vectors

    def top_k(self, essay: str, k: int = 3, diverse: bool = True, candidates: int = 20) -> list[dict]:
        """Return the k most similar pool essays as dicts (with a 'similarity' field)."""
        query = _normalize_rows(self.embed_fn([essay]))[0]
        sims = self.vectors @ query
        order = np.argsort(-sims)[: max(k, candidates)].tolist()
        if diverse:
            bands = self.pool["band"].tolist()
            picked = select_diverse(order, bands, k)
        else:
            picked = order[:k]
        out = []
        for i in picked:
            row = self.pool.iloc[i].to_dict()
            row["similarity"] = float(sims[i])
            out.append(row)
        return out
