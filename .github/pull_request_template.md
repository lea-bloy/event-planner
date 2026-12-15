## What and why

Linear: EVT-
Spec: `specs/NNN-.../spec.md`

## How I tested

- [ ] `uv run pytest` passes
- [ ] The task's done criterion is met (what I ran and what I saw)
- [ ] The run shows up in LangSmith (if a model is called)

## Constitution

- [ ] Calculations in code, not in the model
- [ ] No side effect without HITL
- [ ] No secrets or personal data in code, tests or logs
- [ ] English everywhere except the allowed Hebrew-content paths
- [ ] The spec was updated if behavior changed
