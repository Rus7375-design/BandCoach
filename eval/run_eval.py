"""Compare baseline / zero-shot / few-shot on a stratified sample of the test split.

Run: python eval/run_eval.py --n 100
Writes eval/predictions.csv and eval/results.md. LLM answers are cached on disk.
"""

from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np
import pandas as pd

EVAL_DIR = Path(__file__).resolve().parent
SYSTEMS = [("baseline", "Baseline (Ridge)"), ("zero_shot", "Zero-shot LLM"), ("few_shot", "Few-shot LLM (BandCoach)")]


def stratified_sample(df: pd.DataFrame, n: int, seed: int = 42) -> pd.DataFrame:
    """Take n rows spread across bands (round-robin over shuffled band groups). Deterministic."""
    rng = np.random.RandomState(seed)
    if n >= len(df):
        out = df.sample(frac=1, random_state=rng)
    else:
        groups = []
        for _, g in df.groupby("band"):
            groups.append(list(g.index[rng.permutation(len(g))]))
        chosen = []
        while len(chosen) < n:
            for g in groups:
                if g and len(chosen) < n:
                    chosen.append(g.pop())
        out = df.loc[chosen]
    out = out.copy()
    out["essay_id"] = out.index
    return out.reset_index(drop=True)


def metrics(y_true, y_pred) -> dict:
    """MAE, share within 0.5 / 1.0 band (percent) and Pearson r."""
    t = np.asarray(y_true, dtype=float)
    p = np.asarray(y_pred, dtype=float)
    err = np.abs(t - p)
    if len(t) < 2 or np.std(t) == 0 or np.std(p) == 0:
        pearson = float("nan")
    else:
        pearson = float(np.corrcoef(t, p)[0, 1])
    return {
        "mae": float(err.mean()) if len(t) else float("nan"),
        "within_05": float((err <= 0.5).mean() * 100) if len(t) else float("nan"),
        "within_10": float((err <= 1.0).mean() * 100) if len(t) else float("nan"),
        "pearson": pearson,
    }


def write_results(preds: pd.DataFrame, failures: dict, args, model: str, path: Path) -> None:
    ok = preds.dropna(subset=[s for s, _ in SYSTEMS])
    lines = [
        "# BandCoach evaluation",
        "",
        f"- Date: {date.today().isoformat()}",
        f"- Model: {model}",
        f"- Essays sampled: {len(preds)} (seed {args.seed}), few-shot k = {args.k}",
        "- Failures per system: " + ", ".join(f"{s} = {failures.get(s, 0)}" for s, _ in SYSTEMS),
        f"- Essays where all systems succeeded (used for the table): {len(ok)}",
        "",
        "| System | MAE | ±0.5 | ±1.0 | Pearson r |",
        "|---|---|---|---|---|",
    ]
    for key, label in SYSTEMS:
        m = metrics(ok["label"], ok[key])
        lines.append(
            f"| {label} | {m['mae']:.2f} | {m['within_05']:.1f}% | {m['within_10']:.1f}% | {m['pearson']:.2f} |"
        )
    lines += [
        "",
        "## Notes",
        "",
        "- Labels come from chillies/IELTS-writing-task-2-evaluation on Hugging Face. The source of the "
        "labels is not stated and the evaluation texts look model-generated, so this measures agreement "
        "with those labels, not with certified examiners.",
        "- The label '<4' is mapped to 3.5 (see DECISIONS.md).",
        "- The sample is small, so the numbers are noisy; differences of a few hundredths are not meaningful.",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=100)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--k", type=int, default=3)
    args = parser.parse_args()

    from bandcoach.baseline import BaselineModel
    from bandcoach.data import load_split
    from bandcoach.llm import LLMError, model_name
    from bandcoach.pipeline import grade_essay
    from bandcoach.retrieval import Retriever
    from bandcoach.scoring import ScoringError

    pool, test = load_split()
    sample = stratified_sample(test, args.n, args.seed)
    baseline = BaselineModel().fit_pool(pool)
    retriever = Retriever(pool)
    base_preds = baseline.predict(sample["essay"])

    failures = {s: 0 for s, _ in SYSTEMS}
    rows = []
    for i, row in enumerate(sample.itertuples(index=False), start=1):
        out = {"essay_id": row.essay_id, "label": row.band, "baseline": float(base_preds[i - 1])}
        for key, ret in (("zero_shot", None), ("few_shot", retriever)):
            try:
                out[key] = grade_essay(row.prompt, row.essay, retriever=ret, k=args.k).overall
            except (ScoringError, LLMError) as exc:
                out[key] = float("nan")
                failures[key] += 1
                print(f"  {key} failed: {type(exc).__name__}")
        rows.append(out)
        print(
            f"[{i}/{len(sample)}] label={out['label']} baseline={out['baseline']} "
            f"zero={out['zero_shot']} few={out['few_shot']}"
        )

    preds = pd.DataFrame(rows, columns=["essay_id", "label", "baseline", "zero_shot", "few_shot"])
    preds.to_csv(EVAL_DIR / "predictions.csv", index=False)
    write_results(preds, failures, args, model_name(), EVAL_DIR / "results.md")
    print("Wrote eval/predictions.csv and eval/results.md")


if __name__ == "__main__":
    main()
