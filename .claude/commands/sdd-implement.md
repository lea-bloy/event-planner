---
description: SDD step 4 — implement one task from tasks.md on its own branch
argument-hint: "<task id, e.g. T2.3, or Linear id EVT-12>"
---

Implement task: $ARGUMENTS

1. Find the task in `specs/*/tasks.md` and read its spec and plan. If the task isn't covered by an approved plan, stop and say so.
2. Create a branch `feat/EVT-<n>-<short-slug>` (or `fix/`, `docs/`, `chore/`) from an up-to-date `main`.
3. Write the test first, see it fail, then write the minimum code to make it pass. Tests never call a real model.
4. Run `uv run ruff check .` and `uv run pytest -q` in `apps/agent/`, and `python3 scripts/check_english.py` from the root. Show me the output. Hebrew user-facing text goes in `locales/`, never inline.
5. Check the done criterion of the task and show the evidence.
6. If behavior differs from the spec, update the spec in the same PR — the spec stays the source of truth.
7. Commit with Conventional Commits (`feat(graph): ...`) mentioning `EVT-<n>`, tick the task in `tasks.md`, and ask me before pushing or opening a PR.
