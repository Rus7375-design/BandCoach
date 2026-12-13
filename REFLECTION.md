# Reflection

> SKELETON. Each section must be written by us in our own words (1–2 pages in total).
> The "Facts" lists are notes from the agent sessions to help us remember; delete them
> once the text is written. Each member writes the parts about their own sessions.

## 1. What we delegated to the agent

Facts (Dosymzhan's session, 13 Dec, Claude Code):
- Reading the course requirements and our files and making a checklist for the code freeze.
- Finding that the repository had no code yet, cloning it, setting up the environment.
- Writing retrieval, prompt, LLM client, scoring (JSON validation, IELTS rounding, quote check),
  pipeline, the Streamlit page and their tests; README and a DECISIONS.md draft.
- Writing the interface for Rustam's part and the prompt Rustam gave his own agent.
- Analysing the evaluation results (bias by label range).

Facts (Rustam's session, 13 Dec, Claude Code, Opus 5.5; log: agent-logs/2026-12-13-rustam-data-baseline-eval.md):
- Reading CLAUDE.md, PLAN.md, DECISIONS.md and Dosymzhan's code, then writing a short plan and
  waiting for approval (CLAUDE.md rule) before any code.
- Setting up the environment: the .venv (Python 3.13) had no packages; the agent installed them.
- Downloading the dataset and looking at the raw data: dirty `band` values ('7\r\r', '<4\r'),
  several formats of criterion bands in the evaluation text.
- Prototyping the criterion regex on the real data and measuring how many rows it parses.
- Handing the code to a "coder" sub-agent (Sonnet-level work, per our CLAUDE.md model split)
  with a full spec: data.py, baseline.py, eval/run_eval.py and three test files. The main agent
  then read the code, ran pytest (59 passed) and sanity-checked the parsed criteria.
- Running the evaluation: first --n 5 (shown to Rustam), then --n 100 after his OK; breaking
  the error down by band range.
- Three commits and the push; writing the PR text (GitHub CLI was not installed, so Rustam
  opened the PR himself); explaining a failed `git switch main`; exporting this session.

What Rustam kept for himself: approving the plan and the n=100 run (API spend), the API key in
.env, opening and merging the PR, the text of DECISIONS.md / REFLECTION.md, the manual
corrections check.

What we kept for ourselves: TODO (decisions, API key and payment, review, ...).

## 2. Where the agent failed or needed correction

Facts to check against the logs:
- The dataset `band` column was dirty ('7\r\r', '<4'); this was found by looking at the raw data,
  not assumed — TODO: was it the agent or us who noticed?
- One correction from Claude had a fix that was right but a confusing reason ("single 'y'
  before the final 'ty'") — the LLM in the product, not the coding agent, but worth noting.
- The first evaluation run looked stuck for ~9 minutes (one-time embedding of 9.8k essays)
  with no visible output.
- TODO: real mistakes of the coding agent that we caught (wrong code, wrong assumption,
  a test it skipped...). Each with: what happened, how we noticed, what we changed.

Facts (Rustam's session, 13 Dec) — to check against the log:
- The dirty `band` values were found by the agent, by counting the raw values in the CSV
  before writing any code (574 '<4' in train, 38 in test; up to 13 trailing '\r'/'\n').
- The first criterion regex parsed all 4 bands in only 4,490 of 9,833 train rows: it missed
  "### Task Achievement: 4.5" and "Suggested Band Score (Coherence and Cohesion): 6".
  The agent noticed by measuring coverage on the real data, changed the regex → 9,731 rows.
- A sanity check showed the IELTS-rounded mean of the parsed criteria equals `band` in only
  ~28% of rows. The agent's own check regex then read "**<4**" as 4 and reported 777 rows
  off by ≥ 1.5, which looked like a parsing bug; printing those rows showed the parsing was
  right and the dataset itself is inconsistent (e.g. criteria 2–3, overall "5").
- The leakage filter removed 605 train essays that are also in test — not expected from the
  dataset card.
- The "coder" sub-agent's code had no bug found in review; it flagged itself that
  eval/results.md refers to a DECISIONS.md entry ('<4' → 3.5) that did not exist yet.
- The stratified sample takes equal numbers per band, so labels 8–9 are over-represented
  compared with the test set; this is where the LLM is furthest off (≈ −2.4 bands).
- The agent planned to open the PR with `gh`, but the GitHub CLI was not installed.
- The agent once wrote a helper file outside the project folder by mistake and deleted it.
- `git switch main` failed half-way ("Deletion of directory 'bandcoach' failed": the folder
  was locked by another program); the working tree was left with deleted files until
  `git switch -f main`. Nothing was lost because everything was committed and pushed.
- Python versions disagree: CLAUDE.md says 3.11, DECISIONS.md 3.12, the .venv used 3.13.

## 3. What we would do differently

TODO. Honest points we already know:
- We started the code on the day of the code freeze; the plan was written in November.
- The success criterion (beat the baseline on MAE) was not met; we could have looked at the
  labels earlier and chosen a different metric or a calibration step before the test run.

## 4. What we think of the tools

TODO: Claude Code (paid) — speed, quality, cost (the full evaluation cost $__ in API credits),
what it is good and bad at, would we use it again, when we would not trust it.
