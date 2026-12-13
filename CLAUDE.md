# Instructions for the coding agent

## Project
BandCoach: a student pastes an IELTS Writing Task 2 question and essay and gets an estimated band
score (overall + 4 criteria) and specific corrections. The scoring uses LLM calls with few-shot
retrieval from scored sample essays. Full plan: see PLAN.md — read it before larger changes.

## Stack
- Python 3.11 or 3.12, Streamlit, pytest
- LLM: Anthropic Claude via the official `anthropic` Python SDK; key in `ANTHROPIC_API_KEY`,
  model name in `LLM_MODEL`
- Retrieval: sentence-transformers `all-MiniLM-L6-v2`, numpy cosine similarity
- Baseline: scikit-learn Ridge on text features

## Layout
```
app.py                 Streamlit UI
bandcoach/
  data.py              load dataset, train/test split
  retrieval.py         embed essays, top-k similar scored essays
  prompt.py            build the prompt with few-shot examples
  llm.py               LLM client, caching, retry
  scoring.py           JSON validation, IELTS band rounding, quote check
  pipeline.py          retrieval -> prompt -> LLM -> validation (used by app and eval)
  baseline.py          text features + Ridge regression
eval/
  run_eval.py          compares baseline / zero-shot / few-shot, writes eval/results.md
  analyze.py           error analysis of eval/predictions.csv
  corrections_sample.py  sheet for the manual corrections check
tests/                 pytest tests
data/                  datasets (large raw files are git-ignored)
agent-logs/            exported agent sessions
```

## Commands
- Install: `pip install -r requirements.txt`
- Run app: `streamlit run app.py`
- Tests: `pytest -q`
- Evaluation: `python eval/run_eval.py --n 100`

## Rules
- Never hard-code API keys or tokens. Read them from environment variables (`.env`, loaded with
  python-dotenv). Never print them or commit `.env`.
- Test essays must never be in the retrieval pool. Keep the split in `bandcoach/data.py` and
  do not change it silently.
- The LLM must return JSON. Always validate it in `scoring.py`; bands are 0–9 in steps of 0.5.
- Tests must not call the real LLM API: mock `llm.py`.
- Cache LLM responses on disk (keyed by prompt hash) so evaluation reruns do not spend requests.
- Make small, focused changes. For anything that touches more than 2–3 files, write a short plan
  first and wait for approval.
- Add or update a test for every new piece of logic.
- If something in this file or in PLAN.md seems wrong, say so instead of working around it.
