# agent — LangGraph agent in the terminal

The final course project: a CLI that plans an event end to end, packaged as `agent.exe`.

```bash
cd apps/agent
cp .env.example .env    # then fill in the keys
uv sync
uv run agent
uv run pytest -q
```

| Folder | Contents |
| --- | --- |
| `src/event_agent/` | Graph, schemas, tools, RAG, MCP server, CLI |
| `src/event_agent/locales/` | All Hebrew user-facing text (added in stage 1) |
| `tests/` | pytest, never calls a real model |
| `evals/` | The three evals and CSV results |
| `knowledge/` | RAG knowledge base (Hebrew content) |

Specs live in [`specs/`](../../specs/) at the repo root.
