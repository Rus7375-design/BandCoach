# BandCoach: Final Project Proposal

Group: Zhumabidenov Dosymzhan, Serikzhan Rustam
Section: CSS4007-ENG-6

## 1. Problem and User

Students preparing for the IELTS rarely receive quick and detailed feedback on their written work, because tutoring services cost money and the review process may take several days.

Our user is a student preparing for the IELTS Academic Writing Task 2. They submit the task and the essay, and then receive an estimated band score for each criterion, specific corrections and recommendations. BandCoach is a training tool, not an official assessment service, and it is not affiliated with IELTS.

## 2. AI feature and evaluation

The AI feature is an LLM scorer that uses RAG over a corpus of already scored essays.

1. Embedding search finds scored essays similar to the submitted one.
2. The LLM uses these examples and the public band descriptors to score the four criteria: Task Response, Coherence and Cohesion, Lexical Resource, and Grammatical Range and Accuracy.
3. The LLM writes corrections that quote the essay, and our code checks that each quote really appears in it.

We will measure it on 100 scored essays from the dataset's test split, kept out of the retrieval corpus:

| Metric | How it is measured | Compared with |
| --- | --- | --- |
| Band score error | Mean absolute error, and share of scores within 0.5 of the label | Regression on simple text features; the same LLM without retrieval |
| Quote validity | Automatic check that quoted fragments exist in the essay | The same LLM without the quote check |
| Feedback quality | Both members score the feedback on 30 essays with a written rubric | The same LLM without retrieval |

The dataset does not say who assigned the band labels, so the report will state this limit.

## 3. Agentic tools

Our main tool is Claude Code (paid). [Confirm: if Rustam uses a different tool, name it here.] Any switch of tools will be recorded in DECISIONS.md.

## 4. MVP and stretch goals

By the checkpoint on 16 November, a user can paste a Task 2 question and an essay into a simple web page. They then get an overall band, four criterion bands and at least 3 corrections that quote the essay. The MVP also includes the first version of the evaluation script and the text-feature baseline.

Stretch goals:

- **Task 1 support:** scoring and feedback for Academic Writing Task 1 reports.
- **Rewrite check:** the user fixes a paragraph, and the system shows whether each flagged problem was solved.

## 5. Data and external APIs

We do not collect other people's personal data, and BandCoach does not store submitted essays. API keys stay in environment variables.

| Need | Source | Access |
| --- | --- | --- |
| Scored essays | [chillies/IELTS-writing-task-2-evaluation](https://huggingface.co/datasets/chillies/IELTS-writing-task-2-evaluation) on Hugging Face: about 9,800 train and 491 test essays | Publicly downloadable; no licence is stated, so we will confirm with the instructors before publishing any essays in the repository |
| Scoring criteria | Public IELTS Writing band descriptors | Public |
| LLM | Gemini API, a Gemini Flash model; the provider and model are set in `.env` | Free tier with a key from Google AI Studio; limits are shown per project in AI Studio |
| Embeddings | Local open-source sentence-transformers model | Free, runs locally |

Free-tier Gemini requests may be used by Google to improve its products, so the web page will tell users this before they submit an essay.

## 6. Who does what

Every member commits code and keeps their own agent logs. Each member owns one part and must be able to explain it at the defense. Each member writes the tests for their own part.

| Member | Owns |
| --- | --- |
| Zhumabidenov Dosymzhan | Essay data pipeline, embeddings and retrieval; evaluation set and baseline; README |
| Serikzhan Rustam | Gemini scoring and corrections, quote check; web page; evaluation script |
