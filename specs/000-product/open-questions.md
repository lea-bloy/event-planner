# Open questions — the `/grill-me` queue

Each question has a recommendation. `/grill-me` goes through them one at a time, in order, and records the decision in `spec.md` under Clarifications. What blocks stage 1 comes first.

| # | Question | Blocks stage | Recommendation | Status |
| --- | --- | --- | --- | --- |
| Q14 | Which GitHub account is used for submission? | 0 | Decided 2026-12-15: personal account `leF2881`, repo under the `lea-bloy` organization, monorepo | closed |
| Q16 | Repo language? | 0 | Decided 2026-12-15: everything in English, enforced in CI; Hebrew only in the knowledge base, CLI translation file and test/eval inputs | closed |
| Q1 | What exact folder layout does the course require, and does the monorepo (`apps/agent`) fit it? | 1 | Paste the course requirement; if it needs a root layout, submit `apps/agent` as its own repo | open |
| Q13 | Hebrew usually shows reversed in the Windows terminal. How do we handle it? | 1 | Test in stage 1 in Windows Terminal; if reversed, `python-bidi` in the display layer only | open |
| Q15 | What is the submission date, and how many hours a week are available? | 0 | Sets the Linear cycle length (two weeks recommended) | open |
| Q2 | Stage 2 lists 5 event types, v1 defines 8. How many does the classifier support? | 2 | An enum of all 8 from day one; per-type templates in RAG | open |
| Q3 | Which columns are in the participants file? (name, household, adults, kids, restrictions?) | 2 | `household`, `adults`, `kids`, `notes`; no phone | open |
| Q4 | Are family names sent to the model? | 2 | Replace with aliases (H1, H2...) before the model and map back in code. Helps both privacy and injection defense | open |
| Q5 | Budget: total or per head? Currency? | 2 | Total in ILS; cost per head is computed | open |
| Q6 | Kosher rules (dairy/meat/pareve) in the course project, or only in the app? | 2 | In the project: a field on the event + an Evaluator rule. This is the differentiator | open |
| Q8 | What is the "table layout" Excel sheet — a seating chart or dishes per table? | 4 | Dishes per table, not seating people | open |
| Q9 | Embeddings: API or a local model? | 5 | API embeddings with a prebuilt index shipped in the exe; a local model adds hundreds of MB | open |
| Q10 | How does the MCP server run when everything is packed in the exe? | 6 | Same exe with a subcommand `agent.exe mcp-server`, launched over stdio | open |
| Q7 | Reminder messages: where and in what format? | 7 | One text file with a message per participant, ready to paste into WhatsApp. No sending | open |
| Q11 | Which 3–4 models in the evals, who is the judge, and is there a paid key from the course? | 9 | Ask the lecturer; a judge from a different model family than all candidates | open |
| Q12 | `creator_name` and contact details: real name? Submit to the Safe-Agents catalog too? | 10 | Decide by stage 10; not blocking | open |
