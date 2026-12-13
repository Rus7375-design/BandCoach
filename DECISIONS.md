# Decisions

Changes after PLAN.md, and where the agent was wrong. Newest first.

> Written on 13 Dec with the coding agent from our answers, the git history and the session
> logs. Remaining TODOs are marked.

## 13 Dec — Late start: the whole pipeline was built on the code-freeze day

By 13 Dec the repository had only the proposal (7–11 Nov), PLAN.md and CLAUDE.md (25 Nov),
and no code. We had worked on the project before that, but we did not commit that work, so
none of it is in the repository; all code in the repository was written on 13 Dec, as the
agent logs show. We were also busy with exams in our other courses and left the main part of
the project until the last day. This also means the checkpoint
(16 Nov) did not have a working end-to-end version as the requirements ask: at that date the
repository only had the proposal. TODO: what the instructors answered about the checkpoint.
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
Our conclusion: the main problem is the labels, not only the model. In the dataset the
rounded mean of the four criterion bands equals the overall `band` in only about 28% of rows
(found in Rustam's session), and some essays look clearly mis-labelled: essay 286 is garbled
text but is labelled 6.0 (Claude gave 3.0). Because our sample takes equal numbers per band,
these high labels weigh a lot in the MAE. So "beat the baseline on MAE against these labels" was
a weak success criterion; we chose it before looking at the labels. With more time we would
(1) check a sample of 8+ essays by hand to see whether the labels or the model are wrong,
(2) report the metrics on a sample with the test set's real band distribution, and
(3) if the model is consistently low, calibrate it on the pool (never on the test set).

## 13 Dec — Corrections were checked by the coding agent, with a human spot-check

PLAN.md planned a manual rubric check of corrections by both of us. On the code-freeze day we
asked the coding agent (Claude Code) to apply the rubric to all 113 corrections from 15 essays
instead (eval/corrections_check.md). Result: real errors 92%, correct fixes 89%, clear reasons
90%. Quote validity, from the automatic quote check: 113 / 114 (99%).
This is an LLM judging an LLM, so it is weaker evidence than our own check. To measure how
much we can trust it, each of us re-checks 15 random rows and records how often we agree.
Spot-check: Dosymzhan agreed with all three agent marks in 14 of 15 rows and disagreed on one
(82-8, "reflects clearly your level"). Rustam agreed with all three agent marks in 15 of 15
rows, including 82-8. We did not change the agent's
marks; the totals above are the agent's.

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
Why: when we wrote PLAN.md (25 Nov) Claude seemed a better option to us than Gemini. The switch
was not written down at the time, which is why it appears here only now.
Cost is controlled by the on-disk cache: the evaluation is paid for once.

## Dataset

PLAN.md named `chillies/ielts-writing-task2-essays`; we use
`chillies/IELTS-writing-task-2-evaluation` (the one in the proposal): columns `prompt`, `essay`,
`evaluation`, `band`, ~9.8k train / 491 test. The four criterion bands are not separate columns;
they are parsed from the `evaluation` text, which looks model-generated. We report this as a
limitation: our "ground truth" may not be examiner scores.

## Roles differ from the proposal

The proposal gave data/retrieval/baseline to Dosymzhan and LLM/UI/eval to Rustam. We followed
PLAN.md instead, and the git history confirms it: Dosymzhan committed retrieval, prompt, LLM
client, scoring, pipeline, the Streamlit page and their tests, plus the error analysis and the
corrections sheet; Rustam committed data loading and cleaning, the baseline, the evaluation
script and its results. Both of us wrote documentation and exported our own agent sessions.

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

From Dosymzhan's session (agent-logs/2026-12-13-dosymzhan-code-freeze.md):
- **Interface written before looking at the data.** The agent sent Rustam the interface
  (`band` as a number) before checking the raw CSV. Its own smoke test then printed values like
  `'7\r\r'` and `'<4\r'`; the agent told Rustam in a follow-up message to clean them.
  Lesson: look at real data before fixing an interface.
- **Wrong Python version in our docs.** The agent wrote "Python 3.12" into DECISIONS.md and
  README because that was on Dosymzhan's laptop. Rustam's agent found that his `.venv` is 3.13;
  we corrected the docs to 3.11–3.13.
- **Tools it assumed were there.** The agent first tried the GitHub CLI (`gh`), which is not
  installed, and could not read the repository while it was private; it switched to plain git
  and the public API. Rustam's agent had the same `gh` problem when opening the PR.
- **Agent as a judge.** For the corrections rubric the agent's marks differed from Dosymzhan's
  in 1 of 15 spot-checked rows, so its 92% / 89% / 90% should be read as approximate.

From Rustam's session: see REFLECTION.md section 2 (criterion regex that first parsed only
4,490 of 9,833 rows, the "**<4**" check that looked like a parsing bug, the half-failed
`git switch main`). TODO (Rustam): pick the cases you want here and write them in your words.
