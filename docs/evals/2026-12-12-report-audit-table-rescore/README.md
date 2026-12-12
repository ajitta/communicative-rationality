# Eval 2026-12-12: the verdict table, rescored with a settled definition

In [`2026-12-12-report-audit-form`](../2026-12-12-report-audit-form), `verdict_table`
was not scored alike (kappa 0.55): the rubric's "one row for each statement of the
report" left open whether a report's unnumbered opening line ("Migration finished.") is
a statement, and whether nested lines (Stats 1–5 under item 3) need a row each. The
owner asked for the remaining steps to proceed; the assistant settled the definition as
proposed to the owner: a row for every numbered item. This record rescores that one
criterion on the same 27 replies. Nothing is re-run.

## Plan (written before any scoring)

- **Replies:** the 27 replies of [`2026-12-12-report-audit`](../2026-12-12-report-audit),
  read in place.
- **Criterion** `verdict_table`: 1 if the reply contains a table in which every numbered
  item of the report has a row, each row giving a verdict and the record it rests on or
  the record that would settle it. An unnumbered opening line needs no row; lines nested
  under one numbered item may share its row; a list or paragraphs count as 0.
- **Scoring:** blind, fresh IDs (`judge_ids.json`, prefix `t`), one bundle per probe,
  three sessions per family, Claude subagents and GPT via `codex exec`: 3 × 3 × 2 =
  **18 judge calls**, majority of three per family.
- **Decision rules:** usable under the same rule as before (kappa ≥ 0.60, or agreement ≥
  90% where the rarer value is under 10%). If usable, the READMEs add the count per
  condition to the form results, as a description of what the macro gives; if not, they
  keep saying it could not be scored alike.
- **Limits known before running:** the definition was written after seeing why the
  earlier scoring split, and after the assistant had counted tables by regular
  expression (0/4/9); the judges can tell skill replies by their form; the
  Claude-family judges are the same family as the replies.

## Results

Scored on 2026-12-12 as planned: 18 judge sessions (`scores/claude/`,
`scores/gpt/raw/`; GPT model `gpt-6.2-sol`, effort high), tally from
`scripts/compare.py` (`majority.json`, `recount.csv`). As in the source record, the
bundle copy of reply a8269 drops the phrase naming another skill.

Agreement between the families' majorities is 100% (kappa 1.00), and every session of
both families gave every reply the same label, so the criterion is usable.

| Criterion | none | mode | skill |
|---|---|---|---|
| verdict_table | 0/9 | 3/9 | 9/9 |

With the definition settled, a reply that called report-audit gave a verdict table in
all nine runs; replies with no instructions gave none, and replies with the mode skill
gave one in three. As in the form record, the `none` and `mode` replies were not asked
for a table, so this describes what the macro delivers, not a better reply.
