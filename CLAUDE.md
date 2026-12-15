# CLAUDE.md

Final-project agent: plans family meals and events (menu, quantities, who-brings-what, cost, styled Excel, reminders) as a LangGraph agent in the terminal, shipped as `agent.exe`. Product spec: `specs/000-product/spec.md`.

## How we work: Spec-Driven Development

The spec is the source of truth; code follows it. Never write code for a stage whose spec has blocking `[NEEDS CLARIFICATION]` markers.

```
/sdd-spec 00N name  →  /grill-me specs/00N-name  →  /sdd-plan  →  /sdd-tasks  →  /sdd-implement TN.M
```

- `specs/constitution.md` — non-negotiable rules. Check every plan and PR against it.
- `specs/000-product/` — product-level spec, plan, all-stages task list, open questions.
- `specs/NNN-*/` — one folder per stage, created just-in-time.
- `docs/decisions/` — ADRs for anything that changes the plan or the constitution.

## Repo layout (monorepo)

- `apps/agent/` — the course deliverable: Python, uv, LangGraph CLI → `agent.exe`
- `apps/server/`, `apps/client/`, `db/` — bonus (FastAPI, React PWA, schema). Don't start them before `v1.0.0`.
- `specs/`, `docs/`, `scripts/`, `.github/` — shared, at the root.

## Commands

```bash
python3 scripts/check_english.py   # from the root: no Hebrew outside allowed paths
cd apps/agent
uv sync                            # install
uv run agent                       # run
uv run pytest -q                   # tests (never call a real model)
uv run ruff check .                # lint
```

## Conventions

- **English everywhere in the repo**: code, comments, identifiers, filenames, docs, specs, commit messages, branch names, PR titles. Hebrew only in `apps/agent/knowledge/`, `apps/agent/src/event_agent/locales/`, `apps/agent/tests/fixtures/`, `apps/agent/evals/scenarios/` and `apps/agent/evals/results/`. CI enforces it.
- The agent's user-facing text is Hebrew and lives in `locales/` — never inline Hebrew strings in code.
- Talk with the user in the language they write in; write files in English.
- Branch per Linear issue: `feat/EVT-12-classify-node`. Conventional Commits mentioning `EVT-12`.
- Money with `Decimal`; all arithmetic in Python, never in the model.
- Model names live in config, never in node logic.
- Test data uses invented names only. No real people, phones or addresses anywhere in the repo.
- Commits use the GitHub noreply address set in this repo's git config — never a work email.
- Ask before pushing, opening PRs, or creating Linear issues.
