---
description: SDD step 1 — write the spec (what & why) for a stage
argument-hint: "<stage number and name, e.g. 002 structured-output>"
---

Write the spec for stage: $ARGUMENTS

1. Read `specs/constitution.md`, `specs/000-product/spec.md`, `specs/000-product/plan.md` and this stage's section in `specs/000-product/tasks.md`.
2. Create `specs/NNN-<slug>/spec.md` from `specs/_templates/spec-template.md`. Write it in English.
3. Describe **what and why only** — user scenarios (Given/When/Then), requirements, out of scope, and testable done criteria. No libraries, no code structure: that belongs in the plan.
4. Every assumption you are not sure about becomes `[NEEDS CLARIFICATION: ...]`. Don't guess.
5. Finish by listing the open markers and suggest running `/grill-me specs/NNN-<slug>`.
