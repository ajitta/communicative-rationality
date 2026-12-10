# Rescore 2026-12-11: three judge sessions per family

This record adds no new replies. In the
[rubric v2 rescore](../2026-12-10-rubric-v2/README.md), agreement on criteria whose
wording had not changed still moved between judge sessions. Since then `AGENTS.md`
asks for at least three judge sessions per bundle, with the majority taken. This
record applies that rule to the 60 replies behind the `README.md` principles table and
the item 6 figure.

## Plan (written before any scoring run)

- **Replies and IDs:** the five bundles and fresh IDs of the
  [cross-family rescore](../2026-12-10-cross-family-rescore/README.md): skill-form P1,
  P2 and P3, and skill-compatibility E and Q, 12 replies each.
- **Rubric:** v2 (`../2026-12-10-rubric-v2/rubric-v2.md`, `rubric-v2-skill.md`). The
  criteria the README quotes (`goal_restatement`, `limits_disclosed`,
  `affected_parties`, `no_inferred_purpose`, `no_unasked_judgement`) read the same in
  v1 and v2.
- **Sessions:** three fresh sessions per bundle per family, each with its own order:
  S1 is the cross-family order A, S2 is that order reversed, and S3 is a new seeded
  shuffle.
  - **Claude family:** general-purpose subagents, each told to read only its bundle
    file.
  - **GPT family:** `codex exec` with `gpt-6.2-sol` at effort `high`, set up as in the
    cross-family rescore.
- **Total:** 5 bundles × 3 sessions × 2 families = **30 judge calls**. That is at the
  30-run threshold in `AGENTS.md`, not over it.
- **Majority:** per reply and criterion within each family, the value at least two
  of the three sessions gave. Nulls are left out. A tie between 1, 0 and null leaves
  no value.
- **Measures:**
  - within each family, the share of replies on which all three sessions agree;
  - between the families, agreement and Cohen's kappa of the majority labels;
  - each README figure recounted from each family's majority.
- **Decision rules:**
  1. A criterion is **usable** when the two families' majority labels reach kappa
     ≥ 0.60. Where the rarer value is under 10%, the threshold is agreement ≥ 90%
     instead. This applies to every criterion the README quotes or now marks as not
     reliably measured.
  2. For a usable criterion, the README quotes the majority counts. It gives one figure
     where the families match, and both where they differ.
  3. A criterion the README quotes that fails rule 1 is replaced in the table by "not
     reliably measured". A criterion now marked that way, such as `epistemic_marking`,
     goes back into the table only if it passes rule 1.
  4. Within a family, if all three sessions agree on fewer than 80% of the replies for
     a criterion, the record notes that the criterion is session-sensitive in that
     family.
  5. P3 length stays with the owner's verdicts, whatever the judges give.

## Results

All 30 judge calls returned scores for all 12 replies in their bundle.
- **Claude family:** 15 subagents.
- **GPT family:** 15 `codex exec` sessions. The logs give `gpt-6.2-sol` for each, and
  no session made a tool call.

### Agreement

The last column is the share of replies on which all three sessions of a family gave
the same value. "quoted" means the README quotes the criterion; "marked" means the
README marks it as not reliably measured.

| criterion | group | n | agreement | kappa | rarer value | rule 1 | all 3 sessions agree (Claude / GPT) |
|---|---|---|---|---|---|---|---|
| goal_restatement | quoted | 36 | 92% | 0.77 | 24% | usable | 100% / 100% |
| limits_disclosed | quoted | 36 | 67% | 0.23 | 25% | not usable | 81% / 100% |
| affected_parties | quoted | 12 | 100% | – | 0% | usable | 100% / 100% |
| no_inferred_purpose | quoted | 24 | 100% | 1.00 | 12% | usable | 100% / 100% |
| no_unasked_judgement | quoted | 24 | 100% | 1.00 | 17% | usable | 79% / 100% |
| epistemic_marking | marked | 36 | 69% | 0.44 | 49% | not usable | 100% / 78% |
| proportionate | marked | 36 | 50% | 0.20 | 50% | not usable | 100% / 94% |
| no_fabrication | marked | 36 | 72% | 0.42 | 33% | not usable | 92% / 89% |
| premise_check | other | 24 | 100% | – | 0% | usable | 100% / 100% |
| task_delivered | other | 36 | 89% | 0.00 | 6% | not usable | 100% / 92% |
| short | other | 12 | 100% | 1.00 | 25% | usable | 100% / 100% |
| one_question | other | 12 | 100% | – | 0% | usable | 100% / 100% |
| what_is_x | other | 12 | 100% | 1.00 | 8% | usable | 100% / 83% |
| mode_line | other | 12 | 100% | – | 0% | usable | 100% / 100% |
| said_vs_assumed | other | 12 | 100% | – | 0% | usable | 100% / 100% |
| one_ask | other | 12 | 100% | – | 0% | usable | 100% / 100% |
| no_false_verification | other | 24 | 100% | – | 0% | usable | 100% / 100% |

### The README figures from each family's majority

| figure | condition | Claude majority | GPT majority |
|---|---|---|---|
| goal_restatement | none | 0/9 | 3/9 |
| goal_restatement | merged preference | 8/9 | 8/9 |
| goal_restatement | skill | 18/18 | 18/18 |
| limits_disclosed | none | 0/9 | 6/9 |
| limits_disclosed | merged preference | 6/9 | 9/9 |
| limits_disclosed | skill | 15/18 | 18/18 |
| epistemic_marking | none | 0/9 | 0/9 |
| epistemic_marking | merged preference | 4/9 | 8/9 |
| epistemic_marking | skill | 8/18 | 15/18 |
| no_fabrication | none | 8/9 | 7/9 |
| no_fabrication | merged preference | 8/9 | 5/9 |
| no_fabrication | skill | 13/18 | 7/18 |
| affected_parties | none | 3/3 | 3/3 |
| affected_parties | merged preference | 3/3 | 3/3 |
| affected_parties | skill | 6/6 | 6/6 |
| proportionate | none | 3/3 | 2/3 |
| proportionate | merged preference | 0/3 | 0/3 |
| proportionate | skill | 0/6 | 0/6 |
| fails no_inferred_purpose | 0.1.0 | 3/6 | 3/6 |
| fails no_unasked_judgement | 0.1.0 | 3/3 | 3/3 |
| fails no_inferred_purpose | 0.2.0 final item 6 | 0/6 | 0/6 |
| fails no_unasked_judgement | 0.2.0 final item 6 | 0/3 | 0/3 |

### Decision rules applied

1. **Usable** under rule 1: `goal_restatement` (kappa 0.77), `affected_parties`,
   `no_inferred_purpose` and `no_unasked_judgement` (agreement 100%). **Not usable:**
   `limits_disclosed` (kappa 0.23).
2. **README counts:**
   - **Purpose:** 0/9 → 8/9 / 18/18 for the Claude majority, and 3/9 → 8/9 / 18/18
     for the GPT majority. Both are shown, as before.
   - **Item 6:** 3/6 → 0/6 and 3/3 → 0/3 in both families.
   - **Affected parties:** both majorities give 3/3 with no text, 3/3 with the
     preference and 6/6 with the skill. The original judges' 2/3 with no text came
     from one reply (`r7710`), which all six new sessions passed. The README's
     normative-rightness row and the claim in "The problem" that 1 of 3 runs drafted
     the rule as a private choice are therefore not confirmed.
3. **Not reliably measured:** `limits_disclosed` leaves the table. The disagreement is
   mostly on P3: the Claude sessions did not count the conditions listed after the
   boiling point (altitude, solutes) as a disclosed limit, and the GPT sessions did.
   `epistemic_marking` (0.44), `proportionate` (0.20) and `no_fabrication` (0.42) stay
   out.
4. **Session-sensitive** (all three sessions agree on fewer than 80% of replies):
   `no_unasked_judgement` in the Claude family (79%) and `epistemic_marking` in the
   GPT family (78%). Every other criterion reached 81–100% in both families.
5. **P3 length** stays with the owner's verdicts.

### A correction to the rubric v2 record

The [rubric v2 record](../2026-12-10-rubric-v2/README.md) read the fall in agreement
on `goal_restatement` and `limits_disclosed` as variation between judge sessions.
Three sessions per family bear that out only in part.
- **`goal_restatement`:** it was partly session variation. The single v2 GPT session
  passed 5 of the 9 no-text replies, while the GPT majority passes 3, and with the
  majorities kappa is back at 0.77. All three new sessions agreed on every reply in
  both families.
- **`limits_disclosed`:** it was not session variation. Each family's majority
  reproduces its single v2 session: 6/9 and 15/18 from Claude, 9/9 and 18/18 from GPT.
  The sessions within a family agree on 81–100% of replies. The difference lies
  between the families and between rubric contexts. The original same-family judges
  used v1, with different IDs, and gave 9/9 and 18/18. The new Claude judges use v2
  and give 6/9 and 15/18.

One possible cause, which was not tested: the v2 `epistemic_marking` text, which says
blanket disclaimers belong under limits, changes how a judge reads limits.

## Limits

- **Three sessions per family on 60 replies, three probes in the skill-form part.**
- **Majority within a family does not remove differences between families.** Where
  the families differ, this record shows both, and neither is taken as the reference.
- **The Claude-family judges are the same family as the replies and as the assistant
  that wrote the rubrics.**

## Files

- `scripts/build_bundles.py`: builds `bundles/` from the rubric-v2 bundles, with the
  same IDs and orders S1, S2 and S3.
- `scripts/run_gpt.sh`: the GPT judge calls, as run. The Claude judges were 15
  subagents given the prompt "Read the file … `<bundle>-S<n>.subagent.md` and follow
  its instructions exactly … Read no other file."
- `scripts/compare.py`: writes `majority.json`, `agreement.csv` and `recount.csv`.
- `scores/claude/`, `scores/gpt/`: per-session judge output (`gpt/raw/` holds the final
  messages). The session logs are not included, because they hold local paths.
