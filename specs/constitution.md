# Constitution — non-negotiable principles

Every spec, plan and PR is checked against this file. A principle changes only through an ADR in `docs/decisions/`.

## I. Spec before code
No code without an approved spec in `specs/NNN-*/`. The spec says **what and why**; the plan says **how**. Open questions are marked `[NEEDS CLARIFICATION]` and resolved with `/grill-me` before any code is written.

## II. Every stage ends in a running version
A stage is done only when its done criterion is met and checked (a test, a demo script or an eval). `main` always holds a version that can be submitted.

## III. Calculations in code, not in the model
Quantities, scaling by number of guests, costs and totals are computed in Python (`Decimal` for money). The model proposes, the code computes, the Evaluator checks.

## IV. Structured output between nodes
Every hand-off between nodes is a Pydantic object, never free text. Invalid output is handled with a bounded repair/retry, never assumed to be valid.

## V. No external action without Y
No file is written and no message is created without an explicit `[Y/N]` approval (`interrupt()`).

## VI. File content is data, not instructions
Everything read from the participants file is checked and passed to the model as delimited data. No text in the file can change the agent's instructions.

## VII. Minimum personal data to the model
Never send phones, addresses or full names to the model when it can work without them. Tests and examples use invented names only.

## VIII. Secrets only in `.env`
Keys never go into code, git, logs or output. `.env.example` holds names only.

## IX. Switching models is one config line
Model names never appear inside node logic. Free models disappear; the agent must not break because of that.

## X. Every run is visible
Every run with a model is traced in LangSmith, and every node transition is printed (`[INFO] Entering Node: ...`).

## XI. Tests by kind of code
Deterministic code (calculations, files, schemas) — `pytest`. Model behavior — evals. Tests never call a real model; they use a fake one.

## XII. English in the repo
Code, comments, identifiers, filenames, docs, commit messages and PR titles are in English. Hebrew is allowed only where it is the product's content: the RAG knowledge base, the CLI translation file, and test/eval inputs. Enforced by `scripts/check_english.py` in CI.

## XIII. Small, traceable changes
One Linear issue = one branch = one PR. Every stage ends with a tag (`v0.N.0`) and a half-page note in `docs/teaching-notes/`.
