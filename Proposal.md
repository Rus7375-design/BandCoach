# BandCoach: Final Project Proposal

Group: Zhumabidenov Dosymzhan, Serikzhan Rustam
Section: CSS4007-ENG-6

## 1. Problem and User

Students preparing for the IELTS rarely receive quick and detailed feedback on their written work, because tutoring services cost money and the review process may take several days.

Our user is a student preparing for the IELTS Academic Writing Task 2. They submit the task and the essay, and then receive an estimated band score for each criterion, specific corrections and recommendations. BandCoach is a training tool, not an official assessment service, and it is not affiliated with IELTS.


## 2. Ai feature and evaluation

The AI feature is an LLM scorer that uses RAG over a corpus of already scored essays.
1.Embedding search finds scored essays similar to the submitted one.
2.The LLM uses these examples and the public band descriptors to score the four criteria: Task Response, Coherence and Cohesion, Lexical Resource, and Grammatical Range and Accuracy.
3.The LLM writes corrections that quote the essay, and our code checks that each quote really appears in it.

## 3. Agentic tools


## 4. MVP and stretch goals


## 5. Data and external APIs


## 6. Who does what