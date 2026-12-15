---
description: SDD step 2 — technical plan (how) for an approved spec
argument-hint: "<specs/NNN-slug>"
---

Write the technical plan for: $ARGUMENTS

1. Refuse to continue if the spec still has `[NEEDS CLARIFICATION]` markers that block this stage — list them and suggest `/grill-me`.
2. Read the spec, `specs/constitution.md`, `specs/000-product/plan.md`, and the existing code under `apps/agent/src/`.
3. Create `plan.md` in the same folder from `specs/_templates/plan-template.md`, in English:
   - constitution check table — every relevant principle, how the plan satisfies it;
   - files created/changed, new dependencies (with the reason for each), interfaces and schemas;
   - alternatives considered and why not;
   - how it will be tested (pytest with a fake model; manual demo command).
4. If the plan needs a decision that changes the product plan or the constitution, write an ADR draft in `docs/decisions/` and flag it.
5. Show me a short summary and wait for approval before `/sdd-tasks`.
