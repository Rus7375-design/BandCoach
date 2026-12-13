"""Load the IELTS Task 2 dataset, clean it and give the fixed train/test split.

Source: chillies/IELTS-writing-task-2-evaluation on Hugging Face (columns prompt, essay,
evaluation, band). The split is fixed: pool = train.csv, test = test.csv.
Test essays never go in the retrieval pool; do not change the split silently.
"""

from __future__ import annotations

import re
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

HF_BASE = "https://huggingface.co/datasets/chillies/IELTS-writing-task-2-evaluation/resolve/main/"
RAW_DIR = Path("data/raw")

COLUMNS = ["prompt", "essay", "band", "tr", "cc", "lr", "gra"]

HEADINGS = {
    "tr": r"task\s+(?:response|achievement)",
    "cc": r"coherence\s*(?:and|&)\s*cohesion",
    "lr": r"lexical\s+resources?",
    "gra": r"grammatical\s+range\s*(?:and|&)\s*accuracy",
}
NUM = r"(\d(?:\.[05])?)"
# "Task Achievement (6.5)" / "### Task Achievement: 4.5"
SAME_LINE = re.compile(r"^[^\n0-9]{0,40}?" + NUM + r"(?!\d)")
# "Suggested Band Score (Task Achievement): 6"
BAND_WORD = re.compile(r"(?:band|score)[^0-9\n]{0,60}?" + NUM + r"(?!\d)", re.I)


def ensure_raw(name: str) -> Path:
    """Return data/raw/<name>, downloading it from Hugging Face first if it is missing."""
    path = RAW_DIR / name
    if not path.exists():
        RAW_DIR.mkdir(parents=True, exist_ok=True)
        part = path.with_name(path.name + ".part")
        urllib.request.urlretrieve(HF_BASE + name, part)
        part.replace(path)
    return path


def clean_band(value) -> float:
    """Convert a raw band such as '7\\r\\r' to a float; NaN if it is not a valid band 0..9."""
    s = str(value).strip()
    if s == "<4":
        # '<4' (below band 4) is mapped to 3.5; recorded in DECISIONS.md
        return 3.5
    try:
        band = float(s)
    except ValueError:
        return float("nan")
    return band if 0 <= band <= 9 else float("nan")


def parse_criteria(text) -> dict:
    """Pull the four criterion bands (tr, cc, lr, gra) out of the evaluation text; NaN if missing."""
    result = {key: float("nan") for key in HEADINGS}
    if not isinstance(text, str):
        return result

    found = []  # (start, end, key)
    for key, pat in HEADINGS.items():
        m = re.search(r"^[\s#*\-\d.]*" + pat, text, re.I | re.M) or re.search(pat, text, re.I)
        if m:
            found.append((m.start(), m.end(), key))
    found.sort()

    for i, (_, end, key) in enumerate(found):
        stop = found[i + 1][0] if i + 1 < len(found) else len(text)
        section = text[end : min(stop, end + 1500)]
        m = SAME_LINE.search(section) or BAND_WORD.search(section)
        if m:
            value = float(m.group(1))
            if 0 <= value <= 9:
                result[key] = value
    return result


def normalize_text(s) -> str:
    return re.sub(r"\s+", " ", str(s).lower()).strip()


def clean_frame(raw_df: pd.DataFrame) -> pd.DataFrame:
    """Clean bands, parse criteria, drop blank essays and rows without a valid band."""
    df = pd.DataFrame(
        {
            "prompt": raw_df["prompt"].astype(str).str.strip(),
            "essay": raw_df["essay"].fillna("").astype(str).str.strip(),
            "band": raw_df["band"].map(clean_band).astype(float),
        }
    )
    crit = pd.DataFrame([parse_criteria(t) for t in raw_df["evaluation"]], index=raw_df.index)
    df = pd.concat([df, crit[["tr", "cc", "lr", "gra"]].astype(float)], axis=1)
    df = df[(df["essay"] != "") & df["band"].notna()]
    return df[COLUMNS].reset_index(drop=True)


def remove_leakage(pool: pd.DataFrame, test: pd.DataFrame) -> pd.DataFrame:
    """Drop pool essays that also appear in test (ignoring case and whitespace)."""
    test_texts = {normalize_text(e) for e in test["essay"]}
    keep = ~pool["essay"].map(normalize_text).isin(test_texts)
    return pool[keep].reset_index(drop=True)


def load_split() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return (pool_df, test_df). Same split every time; test essays never go in the pool."""
    pool = clean_frame(pd.read_csv(ensure_raw("train.csv")))
    test = clean_frame(pd.read_csv(ensure_raw("test.csv")))
    n_pool = len(pool)
    pool = remove_leakage(pool, test)

    crit = ["tr", "cc", "lr", "gra"]
    print(
        f"[data] pool={len(pool)} (all 4 criteria: {int(pool[crit].notna().all(axis=1).sum())}), "
        f"test={len(test)} (all 4 criteria: {int(test[crit].notna().all(axis=1).sum())}), "
        f"leaked pool essays removed={n_pool - len(pool)}"
    )
    return pool, test
