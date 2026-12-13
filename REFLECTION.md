# Reflection

> Drafted with the coding agent (Claude Code) from our two session logs in `agent-logs/`, the
> git history and our answers, on 13 Dec. Rustam can adjust the parts about his session.

## 1. What we delegated, and what we kept

We delegated almost all of the coding. Both of us used Claude Code (paid), each in our own
session, on 13 Dec.

**Dosymzhan's session.** The agent read the course requirements and our documents and turned
them into a checklist for the code freeze. It found that the repository had no code at all,
cloned it, set up the environment, and wrote the LLM side of the product: retrieval, the prompt,
the Claude client with a disk cache, JSON validation with IELTS rounding and the quote check,
the pipeline, the Streamlit page and 45 tests. It also wrote the interface for Rustam's part and
the exact prompt Rustam gave his own agent, then checked the merged result, analysed the
evaluation errors and applied our corrections rubric.

**Rustam's session.** The agent first read CLAUDE.md, PLAN.md and Dosymzhan's code and waited for
approval of a short plan, as our CLAUDE.md requires. It looked at the raw dataset before writing
code, prototyped the criterion parser on real data, then handed the coding of data.py,
baseline.py, run_eval.py and their tests to a "coder" sub-agent with a full spec, and reviewed
that code itself (pytest, sanity checks on the parsed criteria). It ran the evaluation on 5
essays, showed the output, and ran 100 only after Rustam agreed.

**What we kept for ourselves:** the decisions (the plan, splitting the work, merging, what to
report), everything that costs money or touches accounts (the API key, buying credits, approving
the full evaluation run), opening and merging the pull request, and the final check of
corrections against the agent's marks. CLAUDE.md made some of this automatic: the agent had to
show a plan before touching more than 2–3 files and never to call the real API in tests.

## 2. Where the agent failed or needed correction

- **It fixed an interface before looking at the data.** Dosymzhan's agent sent Rustam an
  interface that treated `band` as a number. Its own test run then printed values like `'7\r\r'`
  and `'<4\r'`, and it had to send a correction. Both agents found the dirty labels themselves,
  not us; but one of them found them only after promising a format.
- **First versions were incomplete, and only measuring showed it.** The first criterion parser
  read all four bands in 4,490 of 9,833 rows. The agent noticed only because it counted coverage
  on the real data; the fixed version parses 9,731. Without that check the bug would have gone
  into the evaluation silently.
- **A false alarm.** Rustam's agent wrote a check that read "**<4**" as 4 and reported 777 rows
  as badly parsed. Printing the rows showed the parser was right and the dataset itself is
  inconsistent (criteria 2–3 with an overall band of 5). The agent can be wrong about its own
  checks too, so we look at examples, not only at numbers.
- **Assumptions about our machines.** Both agents expected the GitHub CLI, which is not
  installed. Dosymzhan's agent wrote "Python 3.12" into our docs; Rustam has 3.13. Rustam's agent
  once wrote a helper file outside the project and a `git switch` failed half-way because a
  folder was locked; nothing was lost because everything was already pushed.
- **The LLM in the product.** Claude's corrections are mostly good (by our rubric about 90%), but
  on a garbled essay it invents what the writer meant, and some fixes change the meaning
  ("pricy of music", probably *piracy*, became "pricy music"). The quote check catches invented
  quotes (1 of 114), but it cannot catch a wrong fix of a real quote.
- **The agent judging the agent.** We let the coding agent apply our corrections rubric; in our
  spot-check its marks matched Dosymzhan's in 14 of 15 rows. Useful, but not the same as our own
  check, and we say so in the results.

## 3. What we would do differently

- **Start the code early and commit as we go.** We did some work before 13 Dec but never
  committed it, so the repository shows nothing until the last day, and the checkpoint had no
  working version. Small daily commits would have avoided both problems.
- **Look at the data before choosing the success criterion.** We wrote "beat the baseline on
  MAE" in November. The labels turned out to be inconsistent (the criteria agree with the overall
  band in only about 28% of rows), and our system tied the baseline on MAE while winning on the
  other three metrics. One hour with the raw data would have shown this before we fixed the goal.
- **Check by hand, not only by agent.** The corrections rubric and a few 8+ essays should have
  been checked by us; there was no time left for it.
- **Keep the documents in step.** Proposal, PLAN.md and the code disagreed (Gemini or Claude,
  dataset name, roles, Python version). DECISIONS.md fixed this afterwards; it is better to
  record a change when it is made.

## 4. What we think of the tools

On this project Claude Code was very fast: in one day two people got a working pipeline,
66 tests, an evaluation of three systems and the documentation. It worked best when the task was
specified precisely (our CLAUDE.md rules, a fixed interface, "run on 5 first") and when it could
check itself against real data or tests. It was weakest exactly where nothing checked it: an
assumption about data it had not looked at, a doc line about a machine it had not seen, its own
sanity check. Its explanations are confident even when they are wrong, so we treat its output as
a draft we have to verify, and we have to be able to explain every line ourselves.

Cost: Claude Code is a paid subscription. The product's own API use (Claude Haiku 5.5) was small:
about 230 calls in total, well under $1 of our $5 credit, because every answer is cached on disk.
A cheap model was enough for scoring, and the cache made it safe to rerun the evaluation.

We would use an agentic tool again, but we would use it every week from the start instead of on
the last day: the tool is fast, but it does not replace the time needed to look at the data and
review its work.
