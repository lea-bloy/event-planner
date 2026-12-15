# How we work: GitHub and Linear

Each tool holds one thing, and nothing is written twice.

| Tool | Holds | Does **not** hold |
| --- | --- | --- |
| **GitHub** (`lea-bloy` organization) | The source of truth: specs, code, tests, evals, ADRs, teaching notes, CI, Releases | Task status, discussions |
| **Linear** (`lea-bloy` workspace) | What we're doing now and next: stages, tasks, status, schedule | Spec content (only a link to it) |

## The flow of one task

```
Linear: EVT-12 (Todo)
  → git switch -c feat/EVT-12-classify-node      (Linear moves it to In Progress)
  → /sdd-implement T2.3 → commit "feat(graph): classify node (EVT-12)"
  → push + PR                                     (Linear moves it to In Review)
  → green CI → merge                              (Linear moves it to Done)
```

## GitHub — run it like a software company

- The **`lea-bloy` organization** owns the repo; the personal account `leF2881` is its owner.
- **One repo (monorepo):** `lea-bloy/event-planner` with `apps/agent` (the course), `apps/server`, `apps/client`, `db`.
- **`main`** is always green and always submittable. Work happens on branches and merges through PRs (even alone — the PR is the record). `CODEOWNERS` and Dependabot are set up.
- **CI checks:** `CI` (ruff + pytest on Ubuntu and Windows) and `English check` (no Hebrew outside allowed paths, English commit messages and PR titles).
- **Branch names:** `feat/EVT-12-slug`, `fix/`, `docs/`, `chore/`. Linear generates them (Copy git branch name).
- **Commits:** Conventional Commits with the Linear id: `feat(rag): add quantities retriever (EVT-31)`.
- **Tags:** `v0.1.0` at the end of stage 1 … `v1.0.0` for submission. `agent.exe` is built from `v1.0.0`.
- **Commit email:** this repo uses GitHub's private address (`...@users.noreply.github.com`), so the work email never appears in a public repo.

### Two accounts on one machine

`gh` is signed in to both the work account and `leF2881`. The **active** account is the one git uses in every repo:

```bash
gh auth status                      # who is active now
gh auth switch --user leF2881       # before pushing this repo
gh auth switch --user lea-farkash_perso   # back to work
```

## Linear

**Structure:**

- **Team:** `EVT` (ids will be `EVT-1`, `EVT-2`...)
- **Project:** "Event Planner Agent — final project", target date = submission date
- **Milestones:** M0–M10, one per stage, per [specs/000-product/tasks.md](../specs/000-product/tasks.md)
- **Issues:** one per `T` line. Description: the done criterion + a link to the spec on GitHub
- **Labels:** `spec`, `feature`, `test`, `eval`, `docs`, `teaching`, `infra` + course code
- **Cycles:** two weeks. One stage per cycle, two at most
- **Extra projects, no issues yet:** "Bonus — server, client, db", "Product — from project to app"

**Connections:**

- Linear → Settings → Integrations → **GitHub**: pick the `lea-bloy` organization. A branch or PR with `EVT-12` moves the status automatically.
- **Claude:** connect the Linear connector (Claude app settings → Connectors → Linear → Connect, pick `lea-bloy`). After that `/sdd-tasks` creates issues directly.
