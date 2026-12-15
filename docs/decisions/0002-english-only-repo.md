# ADR 0002 — English-only repository

Date: 2026-12-15 · Status: accepted

## Context
The repo is public and run like a software company. The product talks to its users in Hebrew, so Hebrew will want to leak into code, comments, commit messages and docs.

## Decision
- Everything in the repo is in English: code, comments, identifiers, filenames, docs, specs, commit messages, branch names, PR titles.
- Hebrew is allowed only where it is product content:
  - `apps/agent/knowledge/` — the RAG knowledge base
  - `apps/agent/src/event_agent/locales/` — all user-facing CLI text
  - `apps/agent/tests/fixtures/`, `apps/agent/evals/scenarios/` — Hebrew inputs to test the agent
  - `apps/agent/evals/results/` — the agent's Hebrew answers recorded by the evals
- `scripts/check_english.py` enforces this; the `English check` workflow runs it on every push and PR, plus commit messages and the PR title.

## Consequences
- User-facing strings must go through `locales/`, which also makes a future English UI easy.
- Adding a new Hebrew-content folder needs a change to the script's allow-list — a visible, reviewable decision.
