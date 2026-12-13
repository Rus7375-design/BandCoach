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

Facts (Rustam's session, 13 Dec): TODO Rustam — data loading and cleaning, baseline,
evaluation script; his agent handed the coding to a "coder" sub-agent and then reviewed it.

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

## 3. What we would do differently

TODO. Honest points we already know:
- We started the code on the day of the code freeze; the plan was written in November.
- The success criterion (beat the baseline on MAE) was not met; we could have looked at the
  labels earlier and chosen a different metric or a calibration step before the test run.

## 4. What we think of the tools

TODO: Claude Code (paid) — speed, quality, cost (the full evaluation cost $__ in API credits),
what it is good and bad at, would we use it again, when we would not trust it.
