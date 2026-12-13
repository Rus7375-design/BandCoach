"""Prepare the manual check of corrections (PLAN.md section 3).

Scores n test essays with the few-shot system and writes eval/corrections_check.md:
one table per essay with every correction and three empty columns for us to fill in by hand:
  Real error?  — is the quoted fragment really wrong?
  Fix correct? — is the corrected version right?
  Reason clear? — would a student understand the reason?
It also reports the quote check: how many suggested corrections were dropped because the
quoted text was not in the essay (the "quote validity" metric from the proposal).

Usage: python eval/corrections_sample.py --n 15
Costs about n API calls (cached on disk; a rerun is free). Essay texts are not written out,
only the short quoted fragments.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from bandcoach.scoring import CRITERIA, ScoreResult  # noqa: E402

COLUMNS = "| # | Original | Corrected | Reason | Real error? | Fix correct? | Reason clear? |"


def _cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def render_check(items: list[tuple[int, float, ScoreResult]]) -> str:
    """items: (essay_id, label, result) per essay."""
    kept = sum(len(r.corrections) for _, _, r in items)
    dropped = sum(len(r.dropped_corrections) for _, _, r in items)
    total = kept + dropped
    validity = f"{kept / total:.0%}" if total else "n/a"
    lines = [
        "# Manual check of corrections",
        "",
        f"Few-shot corrections for {len(items)} test essays (`python eval/corrections_sample.py`).",
        "",
        f"Quote check: {kept} of {total} suggested corrections quoted the essay correctly "
        f"({validity}); {dropped} were dropped before reaching the user.",
        "",
        "Fill in Y / N in the last three columns, then write the totals below.",
        "",
        "**Result (fill in):** real errors __ / __, correct fixes __ / __, clear reasons __ / __.",
        "Checked by: __",
    ]
    for essay_id, label, r in items:
        bands = ", ".join(f"{c} {r.criteria[c]:.1f}" for c in CRITERIA)
        lines += [
            "",
            f"## Essay {essay_id} — label {label:.1f}, predicted {r.overall:.1f} ({bands})",
            "",
            COLUMNS,
            "|---|---|---|---|---|---|---|",
        ]
        for i, c in enumerate(r.corrections, start=1):
            lines.append(f"| {i} | {_cell(c.original)} | {_cell(c.corrected)} | {_cell(c.reason)} |  |  |  |")
        if not r.corrections:
            lines.append("| – | (no corrections) | | | | | |")
    return "\n".join(lines) + "\n"


def main() -> None:
    from bandcoach.data import load_split
    from bandcoach.llm import LLMError
    from bandcoach.pipeline import grade_essay
    from bandcoach.retrieval import Retriever
    from bandcoach.scoring import ScoringError

    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=15)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--predictions", default="eval/predictions.csv")
    parser.add_argument("--out", default="eval/corrections_check.md")
    args = parser.parse_args()

    pool, test = load_split()
    ids = pd.read_csv(args.predictions)["essay_id"].sample(n=args.n, random_state=args.seed).tolist()
    retriever = Retriever(pool)

    items = []
    for i, essay_id in enumerate(ids, start=1):
        row = test.loc[essay_id]
        try:
            result = grade_essay(row["prompt"], row["essay"], retriever=retriever)
        except (ScoringError, LLMError) as exc:
            print(f"[{i}/{len(ids)}] essay {essay_id}: failed ({exc})")
            continue
        print(f"[{i}/{len(ids)}] essay {essay_id}: {len(result.corrections)} corrections")
        items.append((essay_id, float(row["band"]), result))

    Path(args.out).write_text(render_check(items), encoding="utf-8")
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
