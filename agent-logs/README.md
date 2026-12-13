# Agent logs

Key sessions with the coding agents, 3-5 in total, from both members. Each file is an export of
one session (Claude Code); API keys and personal emails are removed before committing.
Earlier sessions (proposal, plan, CLAUDE.md) were not exported, so they are not included.

| File | Member | What the session did |
|---|---|---|
| 2026-12-13-dosymzhan-code-freeze.md | Dosymzhan | Code-freeze checklist, retrieval / prompt / LLM / scoring / pipeline / UI and tests, interface and prompt for Rustam's part, merge check, error analysis |
| 2026-12-13-rustam-data-baseline-eval.md | Rustam | Plan approved first, then data loading and cleaning (band '<4', criterion parsing, leakage filter), Ridge baseline, evaluation script (n=5 check, then n=100); coding handed to a "coder" sub-agent and reviewed; commits, push, PR text, git switch problem (13 Dec) |
| 2026-12-13-rustam-docs-and-freeze.md | Rustam | Part 2 of the same session: recovering from the half-failed `git switch main`, adding the session log (checked for keys and emails), DECISIONS.md / REFLECTION.md facts (text left to us), spot-check result, audit against the code-freeze requirements with a clean-machine install of the `v1.0` tag (13 Dec) |
