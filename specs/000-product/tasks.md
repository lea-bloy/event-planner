# Tasks 000 — the whole project, split into tasks

**Mapping:** stage = Linear milestone = `specs/NNN-*` folder = git tag `v0.N.0`.
Every stage opens with a `spec` task (write + `/grill-me`) and closes with a teaching note. Task = branch = PR.

Linear labels: `spec` · `feature` · `test` · `eval` · `docs` · `teaching` · `infra`, plus a course label per stage (17460, 17464, 17468, 17481, 17491, 17517).

---

## M0 — Foundations (now) · `infra`
- [ ] **T0.1** `/grill-me` on the product spec — close at least Q1, Q13, Q15
- [ ] **T0.2** Approve the constitution (or change it through an ADR)
- [x] **T0.3** Public repo under the `lea-bloy` organization + first push + green CI
- [ ] **T0.4** Connect Linear (see `docs/workflow.md`)

## M1 — Setup and first model call · ~5h · 17460
- [ ] **T1.1** `spec` — `specs/001-setup/`
- [ ] **T1.2** Python 3.12 + `uv sync`, green CI on Ubuntu and Windows
- [ ] **T1.3** Load `.env` and fail clearly when a key is missing — with a test
- [ ] **T1.4** One call to OpenRouter, model name from config — done: an answer is printed
- [ ] **T1.5** The run shows up in LangSmith — done: screenshot in the PR
- [ ] **T1.6** Hebrew in the Windows terminal check (Q13)
- [ ] **T1.7** `teaching` — APIs, environment variables, LangSmith

## M2 — Structured output · ~6h · 17464
- [ ] **T2.1** `spec` — `specs/002-structured-output/`
- [ ] **T2.2** Pydantic models: `EventRequest`, `Item`, `Assignment`, `EventPlan` + event type enum — with schema tests
- [ ] **T2.3** Classify node: free text → `EventRequest`
- [ ] **T2.4** Invalid output handling: bounded retry + clear error
- [ ] **T2.5** Test "barbecue for 12" → valid object (with a fake model)
- [ ] **T2.6** `teaching` — Structured Output and JSON Schema

## M3 — First LangGraph graph · ~8h · 17491
- [ ] **T3.1** `spec` — `specs/003-graph/` (including the final node list)
- [ ] **T3.2** `AgentState`
- [ ] **T3.3** Nodes: intake → classify → build_plan → present, with `[INFO] Entering Node`
- [ ] **T3.4** Conditional edges with stubs for guards and the evaluator
- [ ] **T3.5** Streaming of the current node name
- [ ] **T3.6** End-to-end test with a fake model
- [ ] **T3.7** `teaching` — State, nodes, edges

## M4 — Tools · ~8h · 17491
- [ ] **T4.1** `spec` — `specs/004-tools/`
- [ ] **T4.2** Read the participants file (xlsx/csv by path) + fixtures
- [ ] **T4.3** Cost calculator in Python with `Decimal` + tests
- [ ] **T4.4** Excel writer: 3 sheets, RTL, styling
- [ ] **T4.5** Wire the tools into the graph (tool calling)
- [ ] **T4.6** `teaching` — why calculations live in code, not in the model

## M5 — RAG · ~8h · 17481
- [ ] **T5.1** `spec` — `specs/005-rag/` (including the Q9 decision)
- [ ] **T5.2** Knowledge base: quantities per guest, a template for each of the 8 event types, "don't forget" lists
- [ ] **T5.3** Ingest: chunking + embeddings + index
- [ ] **T5.4** `retrieve_knowledge` node + source shown in the plan
- [ ] **T5.5** Test: a quantity comes from the right document
- [ ] **T5.6** `teaching` — chunking, embeddings, when RAG

## M6 — MCP · ~6h · 17491
- [ ] **T6.1** `spec` — `specs/006-mcp/` (including Q10)
- [ ] **T6.2** Price-list MCP server (FastMCP, stdio) + price data
- [ ] **T6.3** Connect to the agent + list active MCPs in the CLI + authentication input
- [ ] **T6.4** Costs computed from the server's prices — test
- [ ] **T6.5** `teaching` — what MCP is and how to build a server

## M7 — Guardrails and safety · ~10h · 17517
- [ ] **T7.1** `spec` — `specs/007-safety/`
- [ ] **T7.2** `scope_guard` + refusal message
- [ ] **T7.3** `injection_guard` + fixture of a file with a hidden instruction
- [ ] **T7.4** Evaluator: quantities, cost per head, fair split, kosher + loop up to 2
- [ ] **T7.5** HITL with `interrupt()` before Excel and before messages + checkpointer
- [ ] **T7.6** `draft_messages` (Q7)
- [ ] **T7.7** `teaching` — guardrails, evaluator, prompt injection

## M8 — Full CLI · ~6h · 17517
- [ ] **T8.1** `spec` — `specs/008-cli/`
- [ ] **T8.2** REPL with `help` / `?`
- [ ] **T8.3** One-line correction loop ("the Levis aren't coming")
- [ ] **T8.4** Error messages: missing key, file not found, model unavailable
- [ ] **T8.5** Token and cost summary at the end
- [ ] **T8.6** Bonus: export conversation summary
- [ ] **T8.7** Usability test with someone who doesn't know the project
- [ ] **T8.8** `teaching` — terminal UX

## M9 — Evals · ~8h · 17517, 17468
- [ ] **T9.1** `spec` — `specs/009-evals/` + `evals/rubric.md`
- [ ] **T9.2** 15 fixed scenarios (fixtures)
- [ ] **T9.3** `compare_models.py` — LLM-as-judge
- [ ] **T9.4** `cost_eval.py` — actual + theoretical cost
- [ ] **T9.5** `scope_eval.py` — 10+ out of scope, 5 in scope
- [ ] **T9.6** Results table and conclusions in the README
- [ ] **T9.7** `teaching` — evals and LLM-as-judge

## M10 — Packaging and submission · ~6h · 17460
- [ ] **T10.1** `spec` — `specs/010-release/`
- [ ] **T10.2** PyInstaller spec (including the RAG index and the MCP server)
- [ ] **T10.3** Workflow that builds `agent.exe` on Windows and attaches it to a Release on every tag
- [ ] **T10.4** `manifest.json` per appendix 1
- [ ] **T10.5** Final README
- [ ] **T10.6** Test on a clean Windows machine
- [ ] **T10.7** Tag `v1.0.0` and submit

---

## Backlog (separate Linear projects, no issues until we get there)
- **Bonus — server, client, db:** FastAPI, React PWA, share link, cloud, Tauri
- **Product — from project to app:** 20 conversations with organizers, roadmap gates
