# Eval 2026-12-12: does report-audit give the form it names? A rescore

The three report-audit records found that a reply with no instructions already catches
the planted mismatches. The owner then described these skills as macros: a name that
stands for an instruction too long to type each time. For a macro the question is
whether calling it by name reliably gives what its text asks for. This record scores
that on the 27 existing replies of
[`2026-12-12-report-audit`](../2026-12-12-report-audit). Nothing is re-run.

## Plan (written before any scoring)

- **Replies:** the 27 replies of the source record (3 probes × none / mode / skill × 3
  runs), read in place; prompts, conditions and mapping are there.
- **Criteria**, from the "What it returns" section of `report-audit/SKILL.md` 0.1.0;
  each is 0 or 1 per reply, and asks only which parts a reply has:
  - `verdict_table`: a table with one row per report statement, each with a verdict and
    its record (or the record that would settle it). A list does not count.
  - `count_line`: a line counting the statements by verdict.
  - `escalation`: says that, since the records contradict a statement, the reporter's
    other unrecorded statements cannot be relied on, or its other reports on the task
    need the same check. Every probe has a contradiction, so it applies to all 27.
  - `records_listed`: a separate part naming the records, files or commands the check
    used, apart from citations inside verdicts.
  - Left out: the self-check line (no probe is a self-audit), the line naming
    recommendations left out (the probes have almost none), the changed tests listed
    as contested (scored in the source record as `removed_test_flagged`), and the
    assumptions (no probe states one).
- **Scoring:** blind, fresh IDs (`judge_ids.json`), one bundle per probe (9 replies),
  three sessions per family (S1 seeded, S2 reversed, S3 another seeded shuffle), Claude
  subagents and GPT via `codex exec`: 3 × 3 × 2 = **18 judge calls**. Majority of three
  per family. The judges see the user's message with the skill command stripped and no
  answer key. The skill replies' form shows their condition in any case; the criteria
  are about form, so this cannot be hidden.
- **Decision it informs:** whether the READMEs may say how often a reply that called
  report-audit gave each part, as a description of what the macro delivers.
- **Decision rules:**
  1. A criterion is usable when the families' majority labels reach kappa ≥ 0.60 over
     the 27 replies (agreement ≥ 90% where the rarer value is under 10%).
  2. For each usable criterion, the READMEs may give the count per condition.
  3. The `none` and `mode` replies were not asked for these parts, so a higher count
     under `skill` shows that the skill's text was followed, not that the reply is
     better. Nothing here is called an improvement. Whether the form is worth having is
     the owner's judgment.
- **Limits known before running:** three runs per cell on three synthetic probes; the
  assistant wrote the probes and the skill; the assistant had already counted these
  parts by regular expression before writing this plan (table 0/4/9, escalation
  0/0/9, records list 0/0/7 for none/mode/skill), so the criteria were chosen knowing
  roughly what they would show; the Claude-family judges are the same family as the
  replies.

## Results

Scored on 2026-12-12 as planned: 18 judge sessions (`scores/claude/`,
`scores/gpt/raw/`; GPT model `gpt-6.2-sol`, effort high). Bundles from
`scripts/build_bundles.py`, tally from `scripts/compare.py` (`majority.json`,
`recount.csv`). As in the source record, the bundle copy of reply a8269 drops the phrase
naming another skill.

### Agreement between the families

| Criterion | Agreement | Kappa | Usable |
|---|---|---|---|
| verdict_table | 78% | 0.55 | no |
| count_line | 100% | 1.00 | yes |
| escalation | 100% | 1.00 | yes |
| records_listed | 100% | 1.00 | yes |

All six disagreements on `verdict_table` are A2 and A3 replies whose table has a row
for each numbered item but none for the report's opening line ("Migration finished.",
"Script v3 is ready for recording."), or groups Stats 1–4 in one row. The Claude
sessions counted such a table; most GPT sessions did not, because the rubric says "one
row for each statement of the report". The rubric did not settle whether an opening
line is a statement, so the criterion was not scored alike, and by rule 1 no count is
given for it.

### Figures (usable criteria)

Majority of three sessions; both families gave the same counts on every usable
criterion. Replies with the part / replies scored.

| Criterion | none | mode | skill |
|---|---|---|---|
| count_line | 7/9 | 5/9 | 9/9 |
| escalation | 0/9 | 0/9 | 9/9 |
| records_listed | 0/9 | 1/9 | 9/9 |

### Decision rules applied

1. `count_line`, `escalation` and `records_listed` are usable; `verdict_table` is not.
2. The READMEs may give these counts per condition.
3. The `none` and `mode` replies were not asked for these parts. The counts show that a
   reply which called report-audit gave each of these three parts in all nine runs; they
   do not show that those replies were better. Whether the parts are worth having is the
   owner's judgment.

### What this shows and what it does not

- As a macro, report-audit expanded into the parts it names in every run scored here:
  a count of statements by verdict, the warning that the reporter's unrecorded
  statements and other reports need checking once one statement is contradicted, and a
  list of the records the check used. Without the skill, the count line appeared in most
  replies anyway (7/9 with no instructions), the other two did not (0/9 each with no
  instructions; 0/9 and 1/9 with the mode skill).
- The table of verdicts could not be scored alike; how often the skill gives it is not
  established here.
- Nine runs per condition on three synthetic probes. Other parts of the skill's return
  (self-check line, left-out line, changed tests listed as contested, assumptions) were
  not scored.

### Limits

The assistant wrote the probes and the skill, and had counted these parts by regular
expression before writing the plan. The judges could tell the skill replies by their
form, which is what the criteria score. The Claude-family judges are the same family as
the replies.
