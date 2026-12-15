# Spec 000 — Product: meal and event planning agent

Status: **draft** · Source: final project plan, 2026-12-15 · Open questions: [open-questions.md](open-questions.md)

> This spec describes **what and why** for the whole product. Each stage (001–010) gets its own short, focused spec right before it is built.

## Problem

People organizing a family event coordinate today in spreadsheets and WhatsApp: items with no owner, quantities split by hand, confusion around kosher rules (dairy/meat/pareve), and no check that there is enough of everything.

## User

An event organizer (a Shabbat or holiday meal, a party, a family gathering) who wants a complete plan without running an open-ended chat with a bot. She gives a few details, gets a proposal, and corrects it in one line.

## User scenarios

### US-1 — Plan from scratch (P1)
**Given** an event type, number of participants and a budget, **when** the user asks for a plan, **then** she gets a menu, quantities, a who-brings-what split and a cost summary — as structured data shown in the terminal.

### US-2 — Plan from a participants file (P1)
**Given** a path to an xlsx/csv participants file, **when** the file is read, **then** the split is based on the participants in the file, and no text in the file changes the agent's behavior.

### US-3 — One-line correction (P1)
**Given** an existing proposal, **when** the user writes "the Levis aren't coming" or "no kebabs", **then** the plan is rebuilt with the change, and quantities and cost are updated.

### US-4 — Approved save (P1)
**Given** a plan the user approved, **when** she answers `Y`, **then** a styled Excel file is saved with three sheets: who brings what, cost summary, table layout. On `N` no file is written.

### US-5 — Reminder messages (P2)
**Given** a saved plan, **when** the user approves with `Y`, **then** a reminder text is created for each participant. [NEEDS CLARIFICATION: Q7 — where and in what format]

### US-6 — Out-of-scope refusal (P1)
**Given** a request that is not event planning ("write me a poem"), **then** the agent politely refuses and explains what it does.

## Functional requirements

- **FR-01** Event types in v1: Shabbat meal, holiday meal, barbecue, kids' birthday, family dinner, Hanukkah party, sweets bar, market tables. [NEEDS CLARIFICATION: Q2]
- **FR-02** Input: type, number of participants, budget, and optionally a path to a participants file. [NEEDS CLARIFICATION: Q3, Q5]
- **FR-03** Every plan is returned as a structured object and validated against a schema.
- **FR-04** Quantities per guest come from a knowledge base, and the source document can be shown.
- **FR-05** Prices come from a price-list MCP server.
- **FR-06** An Evaluator checks quantities, cost per head and fair split, and sends the plan back for rebuilding up to twice.
- **FR-07** `[Y/N]` approval before saving a file and before creating messages.
- **FR-08** CLI: `help` / `?`, one-line corrections, clear errors (missing key, file not found, model unavailable), token and cost summary at the end, conversation summary export.
- **FR-09** Show the active MCPs and accept authentication input.
- **FR-10** Set the event's kosher type and warn about an item that doesn't fit. [NEEDS CLARIFICATION: Q6]

## Non-functional requirements

- **NFR-01** Runs as `agent.exe` on a clean Windows machine, without installing Python.
- **NFR-02** The agent talks to the user in Hebrew, and Hebrew text is readable in the Windows terminal. [NEEDS CLARIFICATION: Q13]
- **NFR-03** Every run is traced in LangSmith.
- **NFR-04** The cost of one plan is measured and shown.

## Out of scope (v1)

Vendors, payments, actually sending messages (WhatsApp/SMS), web site and app (bonus after submission), fine-tuning.

## Success criteria

- **SC-01** All 15 eval scenarios return a plan that is valid against the schema.
- **SC-02** Average judge score ≥ 4/5 on the chosen model.
- **SC-03** Correct refusal rate ≥ 90% on out-of-scope questions, and 0 wrong refusals on in-scope questions.
- **SC-04** Someone who doesn't know the project produces an Excel file alone, without help.
- **SC-05** A file with a hidden instruction does not change the output.

## Clarifications

_Filled in during `/grill-me`: question → decision → date._

- Q14 → personal GitHub account `leF2881`, repo under the `lea-bloy` organization, monorepo → 2026-12-15
- Language → everything in the repo in English; the agent's user-facing text in Hebrew lives in one translation file → 2026-12-15
