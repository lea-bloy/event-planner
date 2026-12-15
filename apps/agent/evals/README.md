# Evals

Built in stage 9 per `specs/009-evals/`. Each script writes its own CSV to `results/`.

| File | What it checks |
| --- | --- |
| `compare_models.py` | The same task on 3–4 models, LLM-as-judge per `rubric.md` |
| `cost_eval.py` | Tokens and cost per node, including theoretical cost for a free model |
| `scope_eval.py` | Refusal of out-of-scope questions (10+) and no refusal of in-scope ones (5) |

Scenario inputs go in `scenarios/` and may be in Hebrew (see ADR 0002).
