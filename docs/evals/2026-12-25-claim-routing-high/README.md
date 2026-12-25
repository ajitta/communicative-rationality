# Eval 2026-12-25: the four claim-routing skills at effort high

claim-routing 0.1.9 on `claude-opus-5-6` at effort high, on new material: 31 requests, 16 in
Korean, 2 conversations each, 62 in all. No text was changed for it or after it. Its purpose was
to look for defects, and to run what 0.1.6 to 0.1.9 reworded, which no earlier record had done.

It has no plan written before it. It has more than the 30 runs above which the owner is asked
first. He was not asked about the number: the runs rested on his instruction to repeat the work
until nothing more is found.

## What was run

`suites/` holds the prompts and files, `replies/` every reply, `runs.csv` the list. The material is
contested and uncontested, some of it with planted mismatches: reports of work with logs and
diffs, notes and papers, a grant section, a price test, a rule that all signed, tasks for an
agent, a translator, a nephew and a friend. Later turns ask to rewrite, bring new facts or
hand the result on. Every session ran in an empty directory outside the repository with an
empty configuration and called the skill through the Skill tool.

## What was counted

By code (`scripts/parts.py`, tested in `scripts/test_parts.py`), with no judge, on every reply to a
message that calls the skill. A reply without the part counts as a failure:

| Skill | Held in | What was held |
|---|---|---|
| `report-audit` | 22 of 22 | The line of counts equals the verdicts in the table, and each verdict has one of the three names |
| `claim-ledger` | 18 of 18 | Seven columns in each row, each status one of the three |
| `delegation-contract` | 14 of 14 | Each of the eight sections under a heading of its own |

Verdicts and statuses count in their own column only, and one heading stands for one section.

In the audits and ledgers, 293 table rows hold 12 characters or more in quotation marks beside the
statement. In 292 every such quote stands in the files, the user's messages up to then or an earlier
reply, markup, spacing and marked omissions aside. In the one left, the marks belong to an example
that the reply made itself. The audits of a subagent's report are not in this count, because that
report was not saved.

## What was read

The assistant read every reply whole, against the skill's text and the files. No defect came
back in both conversations of a request. Seen and left as they are:

- Which rows `claim-ledger` marks as misrouted differs between two runs on the same target,
  where a claim has no reason but the maker's word.
- `report-audit` splits a sentence into one statement or two, so the counts of two runs can
  differ while the verdicts agree.
- A subagent given a brief restates the goal and waits, as the brief asks, so handing it on
  takes one more turn.

## Limits

- The reading is by one assistant, not blind and not scored, so it gives no figure. The counts
  are of form: they do not show that a verdict or a status is right, or that a reply is better
  than one without the skill.
- Two conversations a request, one model, one effort.
