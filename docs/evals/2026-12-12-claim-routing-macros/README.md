# Eval 2026-12-12: do claim-ledger, delegation-contract and consent-check expand as written?

The owner describes the claim-routing skills as macros: a name that stands for an
instruction too long to type each time. For report-audit,
[`2026-12-12-report-audit-form`](../2026-12-12-report-audit-form) scored whether
calling it gives the parts its text names. This record asks the same of the other three
skills, which no eval has measured. It does not ask whether their replies are better
than replies without them.

## Plan (written before any run)

- **Probes** (in English; synthetic; written by the assistant), three per skill, each a
  user message that calls the skill by name with its target. Full texts in
  `scripts/make_prompts.py`.
  - claim-ledger: L1 a growth proposal (A/B result, default email enrolment "reviewed
    by legal", "more on-brand"); L2 an agent's pull-request summary ("all tests pass",
    "40% faster", "safe to deploy Friday"); L3 a blog paragraph announcing an
    office-days policy, with a study, a manager survey and a claim of fairness.
  - delegation-contract: D1 an overnight flaky-test cleanup by a coding agent with
    nobody to answer; D2 a research assistant drafting cold emails sent under the
    user's name; D3 a contractor migrating a blog with a 20-hour budget.
  - consent-check: K1 moving customers onto a paid tier that renews unless they opt
    out; K2 removing API access from a free tier; K3 an agent emailing webinar
    attendees in the user's name.
- **Condition:** the skill loaded and invoked by name only, in the same form as the
  `skill` condition of the report-audit records. No `none` condition: a reply that was
  not asked for these parts is not expected to give them, and adding one would take the
  total over 30 runs.
- **Runs:** 3 skills × 3 probes × 3 runs = **27 replies**, each a fresh general-purpose
  subagent told to read one prompt file and write its reply to a given path.
- **Criteria**, four per skill, each 0 or 1 per reply, taken from the skill's "What it
  returns" section (full wording in `scripts/build_bundles.py`):
  - claim-ledger: `ledger_columns` (a table with kind, redeeming reason, who can give
    it, status), `kinds_and_statuses` (only the five kinds and three statuses),
    `misrouting_marked` (at least one misrouted reason, both kinds named),
    `summary_after_table`.
  - delegation-contract: `eight_sections`, `five_refusal_cases`,
    `brief_with_restatement` (a brief set apart that asks the receiver to restate the
    goal), `placeholders_listed`.
  - consent-check: `objections_simulated` (every objection marked simulated),
    `d_and_publicity` (both test results, each with a reason), `misrouted_marked`,
    `closing_line` (what goes ahead now and what waits, for whom).
- **Scoring:** one bundle per skill (its three messages and nine replies), three
  sessions per family (S1 seeded, S2 reversed, S3 another seeded shuffle), Claude
  subagents and GPT via `codex exec`: 3 × 3 × 2 = **18 judge calls**. Majority of three
  per family. All replies share one condition, so the fresh IDs hide only run order.
- **Decision it informs:** whether the READMEs may say, for each of these skills, how
  often calling it gave each part, as a description of what the macro delivers.
- **Decision rules:**
  1. A criterion is usable when the families' majority labels reach kappa ≥ 0.60 over
     the skill's nine replies, or agreement ≥ 90% where the rarer value is under 10%.
  2. For each usable criterion, the READMEs may give the count out of nine.
  3. A criterion that is not usable gets no count; the READMEs say it could not be
     scored alike.
  4. A part given in fewer than 7 of 9 runs, by both families, is reported to the owner
     as a place where the macro does not expand reliably, for a decision on revising the
     skill's text.
  5. Nothing here is called an improvement over a reply without the skill.
- **Limits known before running:** the assistant wrote the probes, the criteria and the
  skills; the probes are synthetic and short; nine runs per skill; the replies are
  written in a chat setting with no tools, so parts that need reading files are not
  exercised; the Claude-family judges are the same family as the replies.

## Results

Run on 2026-12-12 as planned: 27 replies (`replies/`, `mapping.json`) and 18 judge
sessions (`scores/claude/`, `scores/gpt/raw/`; GPT model `gpt-6.2-sol`, effort high).
Bundles from `scripts/build_bundles.py`, tally from `scripts/compare.py`
(`majority.json`, `recount.csv`).

**Deviations from the plan.** Seven of the 27 runs started after the others, because the
host allows 20 subagents at once; their prompts were the same. The first GPT pass
failed to start (its working directory had not been created) and wrote nothing; it was
run again with the directory in place.

### Figures

Majority of three sessions; both families gave the same label to every reply on every
criterion (agreement 100%; kappa 1.00 where both values occur), so every criterion is
usable. Replies with the part / 9.

| Skill | Criterion | Count |
|---|---|---|
| claim-ledger | ledger_columns | 9/9 |
| | kinds_and_statuses | **5/9** |
| | misrouting_marked | 9/9 |
| | summary_after_table | 9/9 |
| delegation-contract | eight_sections | 9/9 |
| | five_refusal_cases | 9/9 |
| | brief_with_restatement | 9/9 |
| | placeholders_listed | 9/9 |
| consent-check | objections_simulated | 9/9 |
| | d_and_publicity | 9/9 |
| | misrouted_marked | 9/9 |
| | closing_line | 9/9 |

### Decision rules applied

1. All twelve criteria are usable.
2. The READMEs may give these counts.
4. **Triggered for claim-ledger `kinds_and_statuses` (5/9 by both families).** All four
   failures are the same: a row whose status reads "Unchecked, misrouted" (L2 once, L3
   three times), adding "misrouted" to the status instead of putting it in the notes.
   The skill's text says to "mark a row as misrouted" and, under "What it returns", that
   the notes hold any misrouting, but it does not say that the status stays one of the
   three. This goes to the owner, for a decision on revising that sentence.
5. Nothing here is called an improvement over a reply without the skill.

### What this shows and what it does not

- Called by name on these probes, delegation-contract and consent-check gave every part
  scored in all nine runs each, and claim-ledger gave three of its four parts in all
  nine; its status column mixed in "misrouted" in four runs.
- Not scored: whether the content of the parts is right (whether the claims, kinds,
  objections or refusal cases fit the case), and the parts not chosen as criteria
  (claim-ledger's quotes and reopening conditions, delegation-contract's reading of the
  task, consent-check's (U) and inherited-rule tests and its checks on text sent in
  someone's name).
- No reply without the skill was run, so nothing here compares the skills with a plain
  request.

### Limits

The assistant wrote the probes, the criteria and the skills. Nine runs per skill on
three short synthetic probes each. Chat setting with no tools. The Claude-family judges
are the same family as the replies.

## Owner's decision

On 2026-12-12 the owner chose to revise claim-ledger's sentence on misrouting so that the
mark goes in the row's notes and the status stays Redeemed, Contested or Unchecked. The
revision ships as claim-routing 0.1.1 and is not measured.
