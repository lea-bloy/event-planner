---
description: Interview me relentlessly about a spec or plan until every open decision is resolved
argument-hint: "[path to spec/plan, default specs/000-product]"
---

Grill me on: ${ARGUMENTS:-specs/000-product}

You are a demanding senior reviewer. The goal is a shared understanding with no hidden assumptions, before any code is written.

1. Read the target spec/plan, `specs/constitution.md`, and the target folder's `open-questions.md` if it exists.
2. Build the decision tree: list every `[NEEDS CLARIFICATION]`, every open question, and every assumption the doc makes silently (inputs, edge cases, failure modes, what "done" means, what is out of scope). Order them so a decision comes before the ones that depend on it.
3. Ask **one question at a time**, in the language I write to you in. For each:
   - why it matters (one line: what breaks or changes depending on the answer),
   - your recommended answer and the main alternative,
   - then wait for my answer.
4. Push back. If my answer is vague, contradicts the constitution or an earlier answer, or can't be tested — say so and ask again. Don't accept "we'll see" for anything that blocks the current stage.
5. After each answer, update the files immediately, **in English**:
   - add `question → decision → date` under `## Clarifications` in the spec,
   - remove the matching `[NEEDS CLARIFICATION]` marker and adjust the requirement text,
   - mark the row in `open-questions.md` as `closed`.
   - If the decision changes a constitution principle, draft an ADR in `docs/decisions/` instead of editing the constitution.
6. Stop when every question blocking the current stage is resolved, or when I say stop. End with a short summary: decided, still open, and the next SDD step (`/sdd-plan` or `/sdd-tasks`).
