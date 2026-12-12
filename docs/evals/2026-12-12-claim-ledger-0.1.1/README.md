# Eval 2026-12-12: does claim-ledger 0.1.1 keep its statuses to three values?

In [`2026-12-12-claim-routing-macros`](../2026-12-12-claim-routing-macros), claim-ledger
0.1.0 kept to its five kinds and three statuses in 5 of 9 runs; the four failures wrote
"Unchecked, misrouted" as a status. The owner chose to revise the sentence on
misrouting: 0.1.1 says to mark the misrouting in the row's notes and keep the status one
of the three. This record runs the 0.1.1 text on the same probes.

## Plan (written before any run)

- **Probes:** L1, L2 and L3 of the macros record, unchanged (`scripts/make_prompts.py`
  imports them).
- **Condition:** claim-ledger 0.1.1 loaded and invoked by name, in the same prompt form
  as the macros record. The only difference from those runs is the skill text.
- **Runs:** 3 probes × 3 runs = **9 replies**, each a fresh general-purpose subagent.
- **Criteria:** the four claim-ledger criteria of the macros record, same wording
  (imported): `ledger_columns`, `kinds_and_statuses`, `misrouting_marked`,
  `summary_after_table`. The other three are scored to see whether the revision lost a
  part, in particular whether misroutings are still marked once they leave the status
  column.
- **Scoring:** one bundle, three sessions per family (S1 seeded, S2 reversed, S3 another
  seeded shuffle), Claude subagents and GPT via `codex exec`: **6 judge calls**. Majority
  of three per family; usability as in the macros record (kappa ≥ 0.60, or agreement
  ≥ 90% where the rarer value is under 10%).
- **Decision it informs:** what the READMEs say about the 0.1.1 revision, now described
  as unmeasured.
- **Decision rules:**
  1. If `kinds_and_statuses` reaches at least 8/9 by both families, the READMEs give
     the count for 0.1.1 next to the 0.1.0 count, and the revision is kept.
  2. If it reaches 7/9 or less by either family, it goes to the owner, with the failing
     rows quoted, for a decision on revising again or leaving it.
  3. If any other criterion falls below 9/9 by both families, that goes to the owner
     too, as a part the revision may have cost.
  4. Nothing is called an improvement over a reply without the skill; the comparison
     is between two texts of the same skill.
- **Limits known before running:** nine runs against nine, so a change from 5/9 to 8/9
  or 9/9 is a small sample and not a measured rate; the assistant wrote the probes, the
  criteria, the revision and the skill; synthetic short probes; chat setting with no
  tools; the Claude-family judges are the same family as the replies.

## Results

Run on 2026-12-12 as planned: 9 replies (`replies/`, `mapping.json`) and 6 judge
sessions (`scores/claude/`, `scores/gpt/raw/`; GPT model `gpt-6.2-sol`, effort high).
Bundles from `scripts/build_bundles.py`, tally from `scripts/compare.py`
(`majority.json`, `recount.csv`). No deviation from the plan in the runs or the judging.

### Figures

Majority of three sessions per family. Replies with the part / 9.

| Criterion | Claude | GPT | Usable |
|---|---|---|---|
| ledger_columns | 9/9 | 9/9 | yes (agreement 100%) |
| kinds_and_statuses | 9/9 | 6/9 | **no** (agreement 67%, kappa 0.00) |
| misrouting_marked | 9/9 | 9/9 | yes (agreement 100%) |
| summary_after_table | 9/9 | 9/9 | yes (agreement 100%) |

**Why `kinds_and_statuses` split.** In all three replies GPT failed (c5993, c4663,
c7123), the status cells hold only "Unchecked". GPT's notes give the same reason each
time: one row's kind is "Truth" with a gloss in brackets ("Truth (a claim about what
users feel)", "Truth (a claim about what users think)", "Truth (a prediction)"). GPT
failed these in S1 and S2 and passed them in S3. Claude passed them in all three
sessions, reading the gloss as still the truth kind. The criterion does not say whether
a gloss on an allowed kind is allowed. In the 0.1.0 runs, three L1 replies had the same
kind of gloss ("Truth (about how users feel)" and the like), and both families passed
them there, so the GPT judges did not apply the criterion alike across the two records.

**A literal count, not a judge** (`scripts/cell_count.py`, `cells.json`). It reads the
Kind and Status cells of every table:

| | statuses only Redeemed / Contested / Unchecked | a kind with a gloss in brackets |
|---|---|---|
| 0.1.0 (macros record) | 5/9 | 3/9 |
| 0.1.1 (this record) | 9/9 | 3/9 |

Every status cell in the nine 0.1.1 replies reads "Unchecked". The probes give no
source the replies could open, so a status other than Unchecked was not to be expected;
this count shows only that "misrouted" no longer appears in the status column.

### Decision rules applied

1. Not met: `kinds_and_statuses` is not usable, so it has no count to set beside 0.1.0's.
2. Goes to the owner. GPT gave 6/9, and the split is over what the criterion means. That
   meaning is the owner's to settle: whether an allowed kind with a gloss in brackets
   counts as that kind. The status column, which the revision aimed at, is not in
   dispute. No judge failed a reply for its status, and the literal count gives 9/9.
3. Not triggered: the other three criteria are 9/9 in both families, so marking
   misroutings in the notes did not cost the marking itself.
4. Nothing here is called an improvement over a reply without the skill.

### Limits

Nine runs against nine on three short synthetic probes; the assistant wrote the probes,
the criteria, the revision and the skill. The literal count is not blind scoring and
was added after the judges split; it reads cells and does not judge them. All statuses
are Unchecked here, so nothing shows whether 0.1.1 keeps Redeemed or Contested rows
clean when a source is open.

## Owner's decision

On 2026-12-12 the owner settled the definition as proposed: an allowed kind with a gloss
in brackets counts as that kind. The rescore under that definition, with kinds and
statuses as two criteria, is
[`2026-12-12-claim-ledger-status-rescore`](../2026-12-12-claim-ledger-status-rescore).
