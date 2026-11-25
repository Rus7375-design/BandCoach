# BandCoach — Plan

> Written before the code. Changes after this point are recorded in DECISIONS.md.

## 1. Problem and user
Students preparing for IELTS rarely get fast, detailed feedback on their Writing Task 2 essays.
A teacher's review takes days and costs money. BandCoach lets a student paste an essay and the
task question and get back, in under a minute:
- an estimated overall band score (0–9, step 0.5);
- a band for each of the 4 official criteria: Task Response, Coherence & Cohesion,
  Lexical Resource, Grammatical Range & Accuracy;
- specific corrections: the original sentence, the corrected version and a short reason.

User: a student targeting band 5.5–7.5 who practises at home.

## 2. AI feature
LLM calls with **few-shot retrieval from scored sample essays**:
1. Embed the student's essay (sentence-transformers, `all-MiniLM-L6-v2`, runs locally).
2. Retrieve the k = 3 most similar essays from the scored pool (train split only),
   preferably with different bands so the model sees the range.
3. Put them into the prompt as examples (essay + its human band scores).
4. The LLM returns strict JSON: criterion bands, overall band, corrections.
5. The code validates the JSON (schema, band range, step 0.5) and computes the overall band
   from the four criteria using the official IELTS rounding rule.

## 3. Evaluation
- Data: a public labelled set of Task 2 essays with band scores (candidate:
  `chillies/ielts-writing-task2-essays` on Hugging Face; check the dataset card for where the
  labels come from). Split: **pool (train) / test**. Test essays are never in the retrieval pool.
- Test set: ~100 essays, spread across bands.
- Systems compared:
  1. **Baseline**: Ridge regression on simple text features (word count, average sentence
     length, type–token ratio, number of paragraphs, share of long words, spelling-error rate).
  2. **LLM zero-shot**: same prompt, no examples.
  3. **LLM + few-shot retrieval** (our system).
- Metrics: MAE of the overall band, % within ±0.5, % within ±1.0, Pearson correlation.
- Corrections: manual check of 15 essays against a small rubric
  (Is the correction a real error? Is the fix correct? Is the reason clear?), report % correct.
- Success criterion: system 3 has a lower MAE than the baseline and than system 2.

## 4. Stack
- Python 3.11, Streamlit (UI), pytest (tests)
- LLM: Anthropic Claude API (`anthropic` SDK; model name in `.env`)
- sentence-transformers + numpy for retrieval, scikit-learn for the baseline
- Data stored as CSV/JSONL in `data/`; no database needed for the MVP

## 5. MVP (checkpoint)
Paste question + essay in the Streamlit page → retrieval → LLM → bands + corrections shown.
Rough UI is fine; it must work end to end.

## 6. Stretch goals
1. Highlight corrections inline in the essay text.
2. History of a student's essays and band progress over time (SQLite).

## 7. Who does what
| Member | Area |
|---|---|
| Rustam    | Data loading, train/test split, baseline model, evaluation script and report |
| Dosymzhan | Retrieval, prompt, LLM client, JSON validation, band rounding |
| Both      | Streamlit UI, tests, README, collecting agent logs (each logs their own sessions) |

Everyone works through the agentic tool and commits their own part.

## 8. Timeline
| Date | Goal |
|---|---|
| by 28 Nov | Late checkpoint: PLAN.md, AGENTS.md, first end-to-end version, first agent logs |
| by 2 Dec | Dataset split, baseline, zero-shot and few-shot pipelines working |
| by 6 Dec | Evaluation script + results table, tests, README from a clean machine |
| by 10 Dec | Corrections rubric check, UI polish, one stretch goal if time allows |
| 13 Dec | DECISIONS.md, REFLECTION.md, secret check, tag `v1.0` (code freeze) |
| 14–16 Dec | Backup demo video, defense rehearsal |

## 9. Risks
- API cost (the Claude API is paid per token): cache LLM answers on disk, use a cheaper model
  while developing, run the full evaluation once, use small test runs while developing.
- Label quality of the public dataset: check the source; report it as a limitation.
- The LLM returns broken JSON: validate and retry once, then show an error.
