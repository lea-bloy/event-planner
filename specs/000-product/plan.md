# Plan 000 — Technical architecture

Status: **draft**, depends on decisions in [open-questions.md](open-questions.md).

## Stack

| Component | Choice | Why |
| --- | --- | --- |
| Language | Python 3.12 | Supported by LangGraph and PyInstaller; macOS's 3.9 is too old |
| Environment | `uv` | Fast installs, lockfile, same in CI |
| Graph | LangGraph | Course requirement; `interrupt()` for HITL |
| Model | OpenRouter via `langchain-openai` (`base_url`) | Free and paid models behind one API |
| Schemas | Pydantic v2 | Structured output |
| Excel | `openpyxl` | Styling, RTL, multiple sheets |
| RAG | Decided in stage 5 (Q9) | The exe size depends on it |
| MCP | `mcp` (FastMCP) + `langchain-mcp-adapters` | Small stdio server |
| CLI | `rich` | Tables, colors, prompts |
| Tracing | LangSmith | Course requirement |
| Tests | `pytest`, `ruff` | See constitution XI |
| Packaging | PyInstaller on GitHub Actions (Windows) | A Windows exe can't be built on a Mac |

## Graph

```mermaid
flowchart TD
    A[intake] --> B{scope_guard}
    B -- out of scope --> X[refuse]
    B -- in scope --> C[load_participants]
    C --> D{injection_guard}
    D --> E[classify]
    E --> F[retrieve_knowledge]
    F --> G[build_plan]
    G --> H{evaluator}
    H -- failed, attempt ≤2 --> G
    H -- passed --> I[review]
    I -- one-line correction --> G
    I -- approved --> J{{HITL: save Excel?}}
    J -- Y --> K[save_excel]
    J -- N --> Z[end]
    K --> L{{HITL: create messages?}}
    L -- Y --> M[draft_messages]
    L -- N --> Z
    M --> Z
```

11 nodes, 5 control points (`scope_guard`, `injection_guard`, `evaluator`, the two HITL gates), 2 loops back to `build_plan`. Cost calculation is a Python tool used by `build_plan` and `evaluator`, not a model node. The final node list is fixed in the stage 3 spec.

## State (draft)

```python
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]
    request: EventRequest | None        # type, participants, budget, kosher type
    participants: list[Participant]      # after injection_guard
    knowledge: list[KnowledgeChunk]      # with source
    plan: EventPlan | None               # menu, items, assignments
    costs: CostSummary | None            # computed in code
    eval_attempts: int
    eval_feedback: list[str]
```

## Repo layout

Monorepo: the course project in `apps/agent`, the bonus apps next to it.

```
specs/                constitution, spec+plan+tasks per stage
docs/                 decisions (ADR), teaching notes, workflow
scripts/              repo tooling (check_english.py)
apps/agent/           ← the final project
  src/event_agent/
    graph/            state, nodes, edges
    schemas/          Pydantic models
    tools/            participants, costs, excel
    rag/              ingest, retrieve
    mcp_server/       price-list server
    cli/              REPL, help, errors
    locales/he.*      all Hebrew user-facing text (the only Hebrew in src/)
  knowledge/          knowledge base documents (Hebrew, Markdown)
  evals/              compare_models.py, cost_eval.py, scope_eval.py, rubric.md, results/
  tests/              pytest + fixtures (including a "malicious" file)
apps/server/          FastAPI (bonus)
apps/client/          React PWA (bonus)
db/                   schema and migrations (bonus)
```

> [NEEDS CLARIFICATION: Q1] — if the course requires a specific folder layout at the repo root, `apps/agent` may need to be submitted as its own repo or moved to the root. Check the course requirements before stage 1.

## Risks

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Hebrew shows reversed in the Windows terminal | CLI unreadable | Test in stage 1 in Windows CI (Q13) |
| Huge exe due to local embeddings | Slow download, build fails | Decide in stage 5 (Q9) |
| A free model disappears | Evals break | Model in config, fallback |
| MCP server inside the exe | Process won't start | Same exe with a subcommand (Q10) |
