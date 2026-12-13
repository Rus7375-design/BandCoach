# BandCoach evaluation

- Date: 2026-12-13
- Model: claude-haiku-5-5
- Essays sampled: 100 (seed 42), few-shot k = 3
- Failures per system: baseline = 0, zero_shot = 0, few_shot = 0
- Essays where all systems succeeded (used for the table): 100

| System | MAE | ±0.5 | ±1.0 | Pearson r |
|---|---|---|---|---|
| Baseline (Ridge) | 1.34 | 22.0% | 47.0% | 0.40 |
| Zero-shot LLM | 1.47 | 34.0% | 48.0% | 0.41 |
| Few-shot LLM (BandCoach) | 1.34 | 37.0% | 51.0% | 0.53 |

## Notes

- Labels come from chillies/IELTS-writing-task-2-evaluation on Hugging Face. The source of the labels is not stated and the evaluation texts look model-generated, so this measures agreement with those labels, not with certified examiners.
- The label '<4' is mapped to 3.5 (see DECISIONS.md).
- The sample is small, so the numbers are noisy; differences of a few hundredths are not meaningful.
