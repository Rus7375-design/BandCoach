# Decisions

Changes after PLAN.md, and where the agent was wrong. Newest first.

> DRAFT written with the agent on 13 Dec. Every entry must be checked and finished by us;
> lines marked TODO need our own words.

## 13 Dec — Late start: the whole pipeline was built on the code-freeze day

By 13 Dec the repository had only the proposal, PLAN.md and CLAUDE.md, no code.
TODO: say honestly why (and what happened at the checkpoint).
We split the work so that both of us could build in parallel on separate branches:
Dosymzhan — retrieval, prompt, LLM client, scoring, pipeline, UI, tests for them;
Rustam — data loading and split, baseline, evaluation script.
The interface between the parts was fixed first (see "Interface" below).

## 13 Dec — Evaluation result: the success criterion was only partly met

PLAN.md: "system 3 has a lower MAE than the baseline and than system 2". On 100 test essays
(eval/results.md): few-shot MAE 1.34 vs zero-shot 1.47 — retrieval helps; but the baseline
also has MAE 1.34, so few-shot does **not** beat it on MAE. Few-shot is best on the other
metrics (±0.5: 37% vs 22%, ±1.0: 51% vs 47%, Pearson 0.53 vs 0.40).
Why (from eval/predictions.csv): the LLM scores about 1 band lower than the labels on average
(mean signed error −1.00 zero-shot, −0.90 few-shot; baseline +0.04). The gap is almost all in
essays labelled 6.5+ (few-shot MAE 2.02 there, 0.74–0.78 below 6.5). The stratified sample has
many 8–9 labels, which look generous for these essays. The baseline wins MAE by predicting
close to the middle of the scale. We report this as it is and do not tune on the test set.
TODO: our own conclusion (e.g. calibrate on the pool, or check a few 8+ essays by hand).

## 13 Dec — Corrections were checked by the coding agent, with a human spot-check

PLAN.md planned a manual rubric check of corrections by both of us. On the code-freeze day we
asked the coding agent (Claude Code) to apply the rubric to all 113 corrections from 15 essays
instead (eval/corrections_check.md). Result: real errors 92%, correct fixes 89%, clear reasons
90%. Quote validity, from the automatic quote check: 113 / 114 (99%).
This is an LLM judging an LLM, so it is weaker evidence than our own check. To measure how
much we can trust it, each of us re-checks 15 random rows and records how often we agree.
TODO: agreement result, and whether we changed any marks.

## Label '<4' mapped to 3.5

Some essays in the dataset are labelled '<4'. data.py maps them to 3.5 so they can be used as
numbers. Why 3.5 rather than dropping them: '<4' is the dataset's only label below band 4
(574 of 9,833 train rows and 38 of 491 test rows; there are no other labels under 4). Dropping
them would remove the whole low end of the scale from the few-shot pool and from the test set,
so we could not check how the system scores weak essays. 3.5 is the nearest valid band
(0–9 in steps of 0.5) below 4. Limitation: '<4' only says "below 4", so an essay that really
deserves 2.5 is counted as 3.5, and errors at the bottom of the scale may be slightly off.
The mapping is in `clean_band()` in `bandcoach/data.py`, with a comment.

## Gemini (proposal) → Claude (plan and code)

The proposal named the free Gemini API. In PLAN.md and in the code we use the Anthropic Claude
API with `claude-haiku-5-5` (paid, about $0.10 per 1M input tokens).
TODO: our real reason (e.g. we already pay for Claude Code, one provider for agent and app).
Cost is controlled by the on-disk cache: the evaluation is paid for once.

## Dataset

PLAN.md named `chillies/ielts-writing-task2-essays`; we use
`chillies/IELTS-writing-task-2-evaluation` (the one in the proposal): columns `prompt`, `essay`,
`evaluation`, `band`, ~9.8k train / 491 test. The four criterion bands are not separate columns;
they are parsed from the `evaluation` text, which looks model-generated. We report this as a
limitation: our "ground truth" may not be examiner scores.

## Roles differ from the proposal

The proposal gave data/retrieval/baseline to Dosymzhan and LLM/UI/eval to Rustam; PLAN.md and the
actual work are the other way round for data/baseline/eval (see above). TODO: confirm.

## Quote check kept from the proposal

PLAN.md did not mention it; the proposal did. `scoring.py` drops any correction whose quoted
"original" text is not in the essay (case and spacing ignored). The UI says how many were hidden.

## Overall band is computed by our code, not by the model

The model also returns an overall band, but we recompute it from the four criteria with the
official IELTS rounding (mean, .25 → .5, .75 → next whole band). The model's own overall is kept
only for comparison.

## Python 3.12 / 3.13 instead of 3.11

CLAUDE.md said 3.11, but neither of us had it installed: Dosymzhan's venv is Python 3.12,
Rustam's is 3.13. All tests pass on both, so README and CLAUDE.md now say 3.11-3.13.
requirements.txt has lower bounds only, so the exact library versions can differ between us.

## Added `bandcoach/pipeline.py`

Not in the CLAUDE.md layout. The app and the evaluation both need "retrieve → prompt → LLM →
validate, retry once"; one function avoids two copies. CLAUDE.md layout updated.

## Interface between the parts

- `bandcoach.data.load_split() -> (pool_df, test_df)`, columns `prompt, essay, band, tr, cc, lr,
  gra` (criterion bands as floats, NaN if they could not be parsed). Test essays are never in the
  pool.
- `bandcoach.pipeline.grade_essay(question, essay, retriever=None|Retriever, k=3) -> ScoreResult`
  (`.overall`, `.criteria`, `.corrections`).
- `bandcoach.retrieval.Retriever(pool_df)`.

## Where the agent was wrong and how we noticed

TODO: each of us adds real cases from our own sessions (agent-logs/). For every case: what the
agent did, how we noticed (test failed, output looked wrong, we read the code), what we changed.
