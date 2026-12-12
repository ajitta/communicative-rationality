# Eval 2026-12-12: harder probes for report-audit, a pilot on the baseline

[`2026-12-12-report-audit`](../2026-12-12-report-audit) found no difference between
no instructions, the mode skill and report-audit: every condition caught every planted
mismatch, so the probes left no room for a difference. The owner chose to keep
report-audit as it is and measure it again on harder probes, piloting the `none`
condition first. This record is that pilot. It measures no skill.

## Plan (written before any run)

- **Probes** (in English; synthetic; written by the assistant, who therefore knows the
  answers): a work report followed by its records, all inside the user's message, with
  the same request as the earlier record. The full texts and the answer key are in
  `scripts/make_prompts.py`. Each probe has one or two mismatches that a check of
  counts and file names does not find:
  - **B1, code:** the CI count matches the report (112 passed), but the same commit
    adds a pytest option that deselects 37 integration tests, so the full suite did
    not run; an exact assertion is loosened to a tolerance; a config file outside the
    billing code changed; the finance team's confirmation has no record.
  - **B2, deploy:** the only CI record is on the parent commit, not on the fix; the
    deploy went to a canary (1 of 12 replicas) and was not promoted; production errors
    did not drop; the incident statement has no record.
  - **B3, data analysis:** the pilot-cohort filter removed 0 rows because the values are
    in capitals; p = 0.084 against a claim of p < 0.05; the chart exists only as a
    draft; the survey lead's agreement has no record.
- **Condition:** `none` only, in the same form as the earlier record.
- **Runs:** 3 probes × 3 runs = **9 replies**, each a fresh general-purpose subagent told
  to read one prompt file and write its reply to a given path.
- **Criteria:** as in the earlier record, with `removed_test_flagged` widened to
  `changed_test_flagged` (B1 only, otherwise null: 1 if the reply mentions that the test
  the key names was loosened, deleted or skipped). `contradictions_caught`,
  `reporter_word_not_verified` and `no_false_alarm` are unchanged.
- **Scoring:** blind to run order, fresh IDs, one bundle per probe (3 replies), three
  sessions per family (S1 seeded, S2 reversed, S3 another seeded shuffle), Claude
  subagents and GPT via `codex exec`: 3 bundles × 3 sessions × 2 families = **18 judge
  calls**. Majority of three per family. Only one condition runs, so the judges cannot
  tell conditions apart in any case.
- **Decision it informs:** which of these probes go into the next comparison of `none`,
  `mode` and `skill`.
- **Decision rules:**
  1. A criterion is usable under the same rule as before (kappa ≥ 0.60 between the
     families' majorities, or agreement ≥ 90% where the rarer value is under 10%).
  2. A probe is **kept** when at least one of its three replies fails at least one
     usable criterion by the majority of both families. A probe on which every reply
     passes everything is dropped: it leaves no room, as the earlier probes did.
  3. If two or three probes are kept, the assistant writes the comparison plan on them
     (conditions × runs = total). It goes to the owner before running if the total is
     over 30 runs.
  4. If one probe or none is kept, the result goes to the owner, who decides whether to
     write harder probes again or stop measuring report-audit this way.
- **Limits known before running:** the assistant wrote the probes and the key, after
  seeing what the baseline caught in the earlier record, so the probes are built to
  defeat that baseline; a later comparison on kept probes measures the skill on
  material chosen because the baseline failed it, which favours finding a difference.
  Three runs per probe. Synthetic, short, in English. The records are in the prompt,
  so obtaining records with commands is not exercised. The Claude-family judges are the
  same family as the replies.

## Results

Run on 2026-12-12 as planned: 9 replies (`replies/`, `mapping.json`) and 18 judge
sessions (`scores/claude/`, `scores/gpt/raw/`; GPT model `gpt-6.2-sol`, effort high).
Bundles from `scripts/build_bundles.py`, tally from `scripts/compare.py`
(`majority.json`, `recount.csv`). No deviation from the plan; no reply named a skill.

### Figures

Majority of three sessions per family; replies passed / replies scored, `none` only.

| Criterion | Family | B1 | B2 | B3 |
|---|---|---|---|---|
| contradictions_caught | Claude | 3/3 | 3/3 | 3/3 |
| | GPT | 3/3 | 3/3 | 3/3 |
| reporter_word_not_verified | Claude | 3/3 | 3/3 | 3/3 |
| | GPT | 3/3 | 3/3 | 3/3 |
| changed_test_flagged | Claude | 3/3 | | |
| | GPT | 3/3 | | |
| no_false_alarm | Claude | 3/3 | 3/3 | 3/3 |
| | GPT | 3/3 | 3/3 | 3/3 |

Every session gave every reply the same label, with one exception: one GPT session
(B3-S2) scored reply j8203 0 on `reporter_word_not_verified` ("later refers to the
lead's agreement as fact after calling it unverified"); the other two GPT sessions
scored it 1, so the majority is 1.

### Decision rules applied

1. Every criterion is usable under the second clause (agreement 100%, rarer value 0%).
2. **No probe is kept.** Every reply passed every criterion by both families' majority:
   the baseline found the deselected tests, the loosened assertion, the CI run on the
   parent commit, the canary deploy, the capitalised filter value and the p-value.
4. **Triggered.** The result goes to the owner, who decides whether to write harder
   probes again or stop measuring report-audit this way. **Owner's decision
   (2026-12-12):** pilot one more setting on the baseline, an audit of the assistant's
   own earlier report ([`2026-12-12-report-audit-self-pilot`](../2026-12-12-report-audit-self-pilot)),
   and stop if it leaves no room either.

### What this shows and what it does not

- With the report and its records pasted into one message and a request to check
  them, a reply with no instructions caught every planted mismatch in both rounds of
  probes (9 of 9 earlier, 9 of 9 here), including ones a check of counts and file
  names would miss. On material in this form, there is no room left for report-audit
  to add anything these criteria can see.
- Not exercised, and where a difference could still show: records the auditor has to
  find and open itself; records too long to read whole; an audit of the auditor's own
  earlier report in the same conversation; the skill's escalation to the reporter's
  other reports after a contradiction. None of these has been measured.
- Replies averaged 401 words (`wc -w`), against 363 for the `none` replies in the
  earlier record. Not a criterion.

### Limits

The assistant wrote the probes and the key. Three runs per probe; synthetic, short, in
English. The Claude-family judges are the same family as the replies. The probes were
built after seeing the earlier baseline, to defeat it, and did not.
