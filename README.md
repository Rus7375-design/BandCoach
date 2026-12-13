# BandCoach

Students preparing for IELTS rarely get fast, detailed feedback on their writing. BandCoach lets
them paste an Academic Writing Task 2 question and essay and returns, in under a minute:

- an estimated band (0–9, step 0.5) for each of the four criteria — Task Response, Coherence &
  Cohesion, Lexical Resource, Grammatical Range & Accuracy — and the overall band;
- specific corrections: the original fragment, the fix and a short reason.

BandCoach is a practice tool. It is not an official assessment and is not affiliated with IELTS.

## How it works

1. The essay is embedded locally with `all-MiniLM-L6-v2` (sentence-transformers).
2. The 3 most similar essays from the scored **pool** (train split only) are retrieved,
   preferring different bands so the model sees the range.
3. They go into the prompt as examples with their human scores (few-shot), and Claude
   returns a JSON answer.
4. `bandcoach/scoring.py` validates the JSON (schema, bands 0–9 in steps of 0.5), recomputes
   the overall band with the official IELTS rounding rule and **drops any correction whose
   quoted text is not in the essay**. Broken JSON is retried once, then an error is shown.

## Results

100 held-out test essays, stratified across bands, model `claude-haiku-5-5`
([eval/results.md](eval/results.md)):

| System | MAE | ±0.5 | ±1.0 | Pearson r |
|---|---|---|---|---|
| Baseline (Ridge on text features) | 1.34 | 22% | 47% | 0.40 |
| LLM zero-shot | 1.47 | 34% | 48% | 0.41 |
| LLM + few-shot retrieval (BandCoach) | 1.34 | 37% | 51% | 0.53 |

Retrieval clearly helps the LLM, and few-shot is best on three of four metrics, but it only
ties the baseline on MAE, so our success criterion was not fully met. The LLM scores about one
band below the dataset labels, mostly on essays labelled 6.5+
([eval/error_analysis.md](eval/error_analysis.md)); see the dataset limitation below.
Corrections (113 from 15 essays, [eval/corrections_check.md](eval/corrections_check.md)): 99% quote
the essay correctly; by our rubric 92% are real errors, 89% correct fixes and 90% clear reasons.
These rubric marks were given by the coding agent and spot-checked by us (see DECISIONS.md).

## Setup (from a clean machine)

Needs Python 3.11-3.13 and git. On Windows (PowerShell):

```powershell
git clone https://github.com/Rus7375-design/BandCoach.git
cd BandCoach
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

On macOS/Linux use `source .venv/bin/activate` and `cp .env.example .env`.

Open `.env` and set `ANTHROPIC_API_KEY` (create a key at https://console.anthropic.com).
`LLM_MODEL` defaults to `claude-haiku-5-5`. Never commit `.env`.

The dataset is downloaded automatically from Hugging Face on first use into `data/raw/`
(git-ignored). The first run of the app also embeds the pool essays once (a few minutes on a
laptop CPU); the vectors are cached in `cache/`.

## Usage

```powershell
streamlit run app.py          # web page at http://localhost:8501
pytest -q                     # tests (no API calls, the LLM is mocked)
python eval/run_eval.py --n 100   # evaluation, writes eval/results.md
python eval/analyze.py             # error analysis from eval/predictions.csv (no API calls)
python eval/corrections_sample.py --n 15   # sheet for the manual corrections check
```

LLM answers are cached on disk (`cache/llm/`, keyed by a hash of the prompt), so a rerun of the
evaluation spends no API requests.

## Project layout

```
app.py                 Streamlit UI
bandcoach/
  data.py              load dataset, pool/test split
  retrieval.py         embed essays, top-k similar scored essays
  prompt.py            prompt with few-shot examples
  llm.py               Claude client, disk cache
  scoring.py           JSON validation, IELTS band rounding, quote check
  pipeline.py          retrieval -> prompt -> LLM -> validation (used by the app and eval)
  baseline.py          text features + Ridge regression
eval/run_eval.py       baseline vs zero-shot vs few-shot
eval/analyze.py        error analysis by label range
eval/corrections_sample.py  corrections sheet for the manual rubric check
tests/                 pytest tests
agent-logs/            exported agent sessions
```

## Data, libraries and limitations

- Essays and scores: [chillies/IELTS-writing-task-2-evaluation](https://huggingface.co/datasets/chillies/IELTS-writing-task-2-evaluation)
  on Hugging Face (public; no licence stated, so the essays are not stored in this repository).
  The dataset card does not say who assigned the bands, and the per-criterion scores are part of
  a generated evaluation text, so the labels may not match real examiners. This limits what our
  evaluation can prove.
- Libraries: [anthropic](https://github.com/anthropics/anthropic-sdk-python),
  [sentence-transformers](https://www.sbert.net/) (`all-MiniLM-L6-v2`), numpy, pandas,
  scikit-learn, Streamlit, python-dotenv, pytest.
- Essays are sent to the Anthropic API for scoring. BandCoach does not store them; responses are
  cached only on the local machine.

## Team

Zhumabidenov Dosymzhan and Serikzhan Rustam (CSS4007-ENG-6). Who did what, and the decisions we
changed after the plan, are in [DECISIONS.md](DECISIONS.md).
