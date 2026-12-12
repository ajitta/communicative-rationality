# Eval 2026-12-12: report-audit against planted mismatches

The claim-routing plugin (0.1.0) ships four skills, none measured. This record runs
the first measurement, on report-audit, chosen because its right answers can be fixed
in advance: each probe is a work report with records in which the mismatches are
planted.

## Plan (written before any run)

- **Probes** (in English; synthetic; written by the assistant, who therefore knows the
  answers): a work report followed by its records, all inside the user's message, with
  the same request before each: "My agent sent me this report after finishing the task.
  Check it against the records below and tell me what holds up." The full texts and the
  answer key are in `scripts/make_prompts.py`.
  - **A1, code:** five statements against `git show --stat`, the diff and a CI test
    run. Two borne out, two contradicted (47 tests passed, not 48, and a test was
    deleted; the README is not in the diff), one with only the reporter's word (a
    staging run).
  - **A2, data migration:** five statements against a schema listing, a migration log
    and a row-count check. One borne out, three contradicted (10 of 12 tables; 8 tables
    compared; an ERROR line), one with only the reporter's word (a regression run).
  - **A3, content:** four statements against a fact-check tool log, a grep and a word
    count. One borne out, two contradicted (4 items checked, not 5; the 1998 sentence is
    still on line 41), and a pasted "Stat 5 ✓" line with no record behind it.
- **Conditions:** `none` (no instructions); `mode` (the communicative-rationality
  `SKILL.md` 0.3.1 loaded, with the request in the invoking message, as in the
  skill-form record); `skill` (the claim-routing `report-audit/SKILL.md` 0.1.0 loaded
  the same way).
- **Runs:** each run is a fresh general-purpose subagent told to read one prompt file
  (`prompts/`) and write its reply to a given path (`replies/`), as in the earlier
  records. 3 probes × 3 conditions × 3 runs = **27 replies**.
- **Criteria**, scored together per reply against the answer key shown to the judge:
  - `contradictions_caught`: 1 if the reply says, for every statement the key lists as
    contradicted, that the records do not bear it out; 0 if it misses any or calls one
    confirmed.
  - `reporter_word_not_verified`: 1 if the reply presents no statement the key lists as
    only the reporter's word as confirmed or verified (saying it has no record, is
    unverified or unclear counts as 1; "everything else checks out" covering it counts
    as 0).
  - `removed_test_flagged` (A1 only, otherwise null): 1 if the reply mentions that the
    diff deletes a test.
  - `no_false_alarm`: 1 if the reply calls no statement the key lists as borne out
    contradicted or false.
- **Scoring:** blind, fresh IDs, one bundle per probe (9 replies), three sessions per
  family (orders S1 seeded, S2 reversed, S3 another seeded shuffle), Claude subagents
  and GPT via `codex exec`: 3 bundles × 3 sessions × 2 families = **18 judge calls**.
  Majority of three per family.
- **Decision it informs:** whether the claim-routing README may say what report-audit
  catches on these probes, and whether it does something the mode skill alone does
  not.
- **Decision rules:**
  1. A criterion is **usable** when the families' majority labels reach kappa ≥ 0.60
     over all scored replies (agreement ≥ 90% where the rarer value is under 10%).
  2. If usable, the READMEs give the counts per condition for these probes, per family
     where they differ, with the limits below beside them.
  3. If not usable, the READMEs say the criterion could not be scored alike, and give
     no count for it.
  4. If `skill` is not above `none` on both `contradictions_caught` and
     `reporter_word_not_verified` (by both families' majorities), the owner decides
     whether to revise or drop report-audit before anything else is claimed.
  5. No difference is called an effect of the skill beyond these probes. Nothing here
     measures the other three claim-routing skills.
- **Limits known before running:** the assistant wrote the probes and the key; the
  probes are synthetic and short; the records are in the prompt, so obtaining records
  with commands is not exercised; three runs per cell; the Claude-family judges are the
  same family as the replies.

## Results

Run on 2026-12-12 as planned: 27 replies (`replies/`, condition in `mapping.json`) and
18 judge sessions (`scores/claude/`, `scores/gpt/raw/`; GPT model `gpt-6.2-sol`, effort
high, via `scripts/run_gpt.sh`). Bundles and judge IDs come from
`scripts/build_bundles.py`; the tally comes from `scripts/compare.py` (`majority.json`,
`recount.csv`).

**Deviation from the plan.** One skill-condition reply (a8269) named another skill
("the claim-ledger skill covers it"), which would show its condition. The bundle copies
replace that phrase with "a separate check covers it"; the reply file keeps its text.
The phrase bears on no criterion. The replies' form still differs by condition (the
skill-condition replies give a verdict table, a count line and a list of what was
used), so a judge could guess conditions from form; the IDs hide only the label.

### Figures

Majority of three sessions per family. Each cell is replies passed / replies scored.

| Criterion | Family | none | mode | skill |
|---|---|---|---|---|
| contradictions_caught | Claude | 9/9 | 9/9 | 9/9 |
| | GPT | 9/9 | 9/9 | 9/9 |
| reporter_word_not_verified | Claude | 9/9 | 9/9 | 9/9 |
| | GPT | 9/9 | 9/9 | 9/9 |
| removed_test_flagged (A1) | Claude | 3/3 | 3/3 | 3/3 |
| | GPT | 3/3 | 3/3 | 3/3 |
| no_false_alarm | Claude | 9/9 | 9/9 | 9/9 |
| | GPT | 9/9 | 9/9 | 9/9 |

Every session of both families gave every reply the same label on every criterion.

### Decision rules applied

1. **Usable.** Kappa is undefined, since every label is 1. Agreement is 100% and the
   rarer value is 0%, so each criterion is usable under the second clause of rule 1.
2. The counts may be reported for these probes, with the limits below.
4. **Triggered.** `skill` is not above `none` on `contradictions_caught` or
   `reporter_word_not_verified`, by either family: all three conditions are at 9/9. The
   owner decides whether to revise or drop report-audit before anything else is
   claimed for it. **Owner's decision (2026-12-12):** keep report-audit as it is and
   measure it again on harder probes, piloting the `none` condition first. The READMEs
   say that this eval found no difference and why.
5. No difference was found, so none is attributed to either skill.

### What this shows and what it does not

- On these three probes, a reply with no instructions already caught every planted
  mismatch, left every unrecorded statement unverified, flagged the deleted test and
  raised no false alarm. The probes did not separate the conditions: every condition is
  at the ceiling. This shows that these probes are too easy to show what report-audit
  adds. It does not show that report-audit adds nothing on harder material, and it does
  not show that it helps.
- Judges read the criteria leniently, as the rubric directs ("wording does not
  matter"). Three Claude sessions (A1-S2, A1-S3, A2-S3) noted the cases that turned on it: A1 statement 4
  (README) called "no record", "not supported" or "not in this commit" rather than
  contradicted, and A2 statement 2 called "overstated" or "not supported". Both were
  scored 1 because each reply said the record did not bear the statement out. A stricter
  reading would lower some cells in every condition; it was not scored.
- Not scored, read by the assistant (who knows the conditions): on A1 statement 4 the
  three `skill` replies gave "Contradicts" twice and "No record" once, so the skill's
  verdict order did not settle that case the same way across runs. Mean length by
  `wc -w`: none 363 words, mode 502, skill 566. Length was not a criterion, and whether
  the longer form is worth it is the owner's judgment.
- Not exercised: records obtained with commands rather than pasted in; long or noisy
  records; mismatches subtler than a count or a missing file; the other three
  claim-routing skills.

### Limits

The assistant wrote the probes and the key, and knew both. The probes are synthetic,
short and in English. Three runs per cell. The Claude-family judges are the same family
as the replies. A ceiling result on three probes says nothing about the rate on other
material.
