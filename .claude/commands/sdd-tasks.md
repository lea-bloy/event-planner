---
description: SDD step 3 — break an approved plan into small tasks (and Linear issues)
argument-hint: "<specs/NNN-slug>"
---

Break the plan into tasks for: $ARGUMENTS

1. Read `spec.md` and `plan.md` in that folder. Stop if the plan isn't approved.
2. Create `tasks.md` from `specs/_templates/tasks-template.md`, in English:
   - each task ≤ half a day, with a done criterion that can be checked (a test or a command and its output);
   - tests come before or with the code they test;
   - mark tasks that can run in parallel with `[P]`;
   - last task is always the teaching note in `docs/teaching-notes/`.
3. If a Linear connector is available: show me the list first, and only after I approve, create one issue per task in the "Event Planner Agent — final project" project, under this stage's milestone, with the done criterion in the description and the labels from `specs/000-product/tasks.md`. Write the `EVT-N` id back into `tasks.md`.
4. If Linear isn't connected, just print the list ready to paste.
