# Event Planner Agent

[![CI](https://github.com/lea-bloy/event-planner/actions/workflows/ci.yml/badge.svg)](https://github.com/lea-bloy/event-planner/actions/workflows/ci.yml)
[![English check](https://github.com/lea-bloy/event-planner/actions/workflows/english-check.yml/badge.svg)](https://github.com/lea-bloy/event-planner/actions/workflows/english-check.yml)

Give a few details about an event (type, number of guests, a participants file, a budget) and get a complete plan: menu, quantities, who brings what, cost summary, a styled Excel file and reminder messages. Correct it in one line: "the Levis aren't coming".

The agent talks to its users in Hebrew; everything in this repository is in English.

> **Status:** stage 0 — specs and infrastructure. Code is built stage by stage following [specs/000-product/tasks.md](specs/000-product/tasks.md).

## Repository layout

| Folder | What | Status |
| --- | --- | --- |
| [`apps/agent/`](apps/agent/) | LangGraph agent in the terminal — **the final course project** | in progress |
| [`apps/server/`](apps/server/) | FastAPI wrapper around the graph | bonus, after v1.0.0 |
| [`apps/client/`](apps/client/) | React PWA for mobile | bonus, after the server |
| [`db/`](db/) | Schema and migrations | bonus, with the server |
| [`specs/`](specs/) | Constitution, spec, plan and tasks per stage | |
| [`docs/`](docs/) | Decisions (ADRs), teaching notes, workflow | |
| [`scripts/`](scripts/) | Repo tooling | |

In VS Code: open `personal-study-event-planner.code-workspace` (File → Open Workspace from File). Each part shows up as its own folder.

## Spec-Driven Development

| File | Contents |
| --- | --- |
| [specs/constitution.md](specs/constitution.md) | Non-negotiable principles |
| [specs/000-product/spec.md](specs/000-product/spec.md) | What and why, at product level |
| [specs/000-product/plan.md](specs/000-product/plan.md) | Architecture and the graph diagram |
| [specs/000-product/tasks.md](specs/000-product/tasks.md) | 10 stages and their tasks |
| [specs/000-product/open-questions.md](specs/000-product/open-questions.md) | Decisions still open |
| [docs/workflow.md](docs/workflow.md) | How we work with GitHub and Linear |

## Running the agent

Requires [uv](https://docs.astral.sh/uv/) (it installs Python 3.12 on its own).

```bash
cd apps/agent
cp .env.example .env    # then fill in the keys
uv sync
uv run agent
uv run pytest -q
```

## English check

```bash
python3 scripts/check_english.py
```

Fails on Hebrew anywhere outside the allowed paths listed in the script. Runs on every push and PR, including commit messages and the PR title.

## Evals

Added in stage 9 under `apps/agent/evals/`.

## Known limitations

Updated before submission.
