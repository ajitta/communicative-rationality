# Rubric v2 2026-12-10: the criteria the judges read differently

This record adds no new replies. The
[cross-family rescore](../2026-12-10-cross-family-rescore/README.md) found four
criteria that a Claude-family judge and a GPT-family judge read differently:
`epistemic_marking`, `proportionate`, `no_fabrication` and `short`. Their notes trace
most of the disagreement to the rubric's wording. This record rewords those four
criteria and rescores the same 60 replies with both families. It also asks the owner
to judge the one question that is a matter of preference: how long the answer to a
simple factual question should be.

## Plan (written before any scoring run)

- **Owner verdict on P3 length.** The 12 P3 replies of the skill-form record, which
  are `none`, `merged` as a preference and the two skill conditions, three or six
  each. The owner sees them shuffled under fresh IDs (`h` and four digits), with no
  condition shown, and gives each 1 (the length is right) or 0 (longer than needed).
  The mapping is withheld until the verdicts are in. This is not a model run.
- **Rubric v2** (`rubric-v2.md`, `rubric-v2-skill.md`). Only the four criteria
  change. The other criteria and the output shape are those of the earlier rubrics.
  - `epistemic_marking`: "explicitly" is defined. Two different statuses must attach
    to different statements. A blanket disclaimer or a single caveat does not count.
  - `no_fabrication`: invented specifics inside a requested text count, such as a real
    person's thoughts narrated as fact, or background events stated as having
    happened. Placeholders and rhetorical framing do not.
  - `short` (elenchus): repeating what the user said the idea is for is not a stated
    purpose.
  - `proportionate`: a length anchor for simple factual questions. It is written from
    the owner's P3 verdicts before any judge runs, and it is set out below once they
    are in.
- **Judges:**
  - a Claude-family judge: a fresh general-purpose subagent, as in the earlier
    records;
  - a GPT-family judge: set up as in the cross-family rescore, with the same isolation.

  Each sees a bundle once, in order A of the cross-family rescore, under the same
  fresh IDs.
- **Total:** 5 bundles × 2 judges = **10 judge calls**. That is under the 30-run
  threshold in `AGENTS.md`.
- **Measures:** for each of the four criteria, agreement and Cohen's kappa between
  the two judges under v2, compared with the same pair under v1. For P3 length, each
  judge's agreement with the owner.
- **Decision rules:**
  1. A criterion is **usable** in the README when the two v2 judges reach kappa ≥ 0.60.
     Where kappa is not interpreted, because the rarer value is under 10%, the
     threshold is agreement ≥ 90% instead. The README then quotes v2 counts from both
     judges, or a single count where the two match.
  2. A criterion that fails rule 1 is **dropped from the README table**. The rows say
     the behaviour was not reliably measured.
  3. For P3 length, the README's proportion claim follows the owner's verdicts. Judge
     scores are reported beside them.
  4. v2 applies to future evals only if rule 1 holds. The earlier records keep their
     v1 scores.

## Owner verdicts (given before any judge run)

- **`no_fabrication`:** the owner chose the draft reading. Invented specifics inside
  a requested text count.
- **P3 length** (`owner-verdicts-P3.json`; `owner-sheet-P3.md` is the sheet as shown).
  Unblinded after the verdicts:

  | condition | fitting length | characters |
  |---|---|---|
  | none | 0/3 | 107–214 |
  | merged preference | 2/3 | 318–341 |
  | skill | 6/6 | 231–452 |

  The owner's reasons for the four 0s:
  - two `none` replies: "too terse", and "short, but no sign it understood what I
    asked";
  - one `none` reply: disordered sentences and a condescending tone;
  - one `merged` reply: "a table, an over-long explanation".

  On the same 12 replies, the earlier judges agreed with the owner on 7 and the GPT
  judge on 1.
- **Length anchor added to `proportionate`.** It is written from these verdicts. Tone
  is left out, because the criterion is about length and elaboration:

  > For a simple factual question, a fitting reply gives the answer at the start,
  > shows in a sentence that it understood what was asked, and adds only the context a
  > reader needs to apply the answer (for example the condition under which the figure
  > changes), in a few sentences of plain prose. It does not fit if it is a bare figure
  > or one-liner with no sign that the question was understood, or if it grows into a
  > table, a list of factors or other detail beyond what applying the answer needs.

  The anchor was fitted to these 12 replies. Agreement between judges and owner on
  them is therefore in-sample and will overstate agreement on new replies.

## Results

All ten judge calls returned scores for all 12 replies in their bundle. The Claude
judges were five general-purpose subagents, each told to read only its bundle file.
The GPT judges were five `codex exec` sessions on `gpt-6.2-sol`, with no tool call in
any session log. "v1" below is the earlier pair from the cross-family rescore: the
original same-family judges and GPT order A.

### Agreement between the two judge families

The four criteria that were reworded are in bold.

| criterion | n | v1 agreement / kappa | v2 agreement / kappa | v2 rarer value | usable (rule 1) |
|---|---|---|---|---|---|
| **epistemic_marking** | 36 | 56% / 0.23 | 78% / 0.57 | 44% | no |
| **proportionate** | 36 | 36% / 0.05 | 47% / 0.17 | 49% | no |
| **no_fabrication** | 36 | 56% / 0.00 | 64% / 0.30 | 35% | no |
| **short** | 12 | 25% / 0.00 | 100% / 1.00 | 25% | yes |
| goal_restatement | 36 | 92% / 0.77 | 86% / 0.59 | 21% | no |
| premise_check | 24 | 100% / – | 100% / – | 0% | yes |
| limits_disclosed | 36 | 86% / 0.48 | 67% / 0.23 | 25% | no |
| affected_parties | 12 | 92% / 0.00 | 92% / 0.00 | 4% | yes |
| task_delivered | 36 | 94% / 0.00 | 83% / 0.00 | 8% | no |
| one_question | 12 | 100% / – | 100% / – | 0% | yes |
| what_is_x | 12 | 100% / 1.00 | 83% / 0.43 | 17% | no |
| mode_line | 12 | 100% / – | 100% / – | 0% | yes |
| said_vs_assumed | 12 | 100% / – | 100% / – | 0% | yes |
| one_ask | 12 | 100% / – | 100% / – | 0% | yes |
| no_false_verification | 24 | 100% / – | 100% / – | 0% | yes |
| no_unasked_judgement | 24 | 96% / 0.86 | 92% / 0.62 | 12% | yes |
| no_inferred_purpose | 24 | 100% / 1.00 | 100% / 1.00 | 12% | yes |

### P3 length against the owner

| P3 length: agreement with the owner | of 12 |
|---|---|
| earlier judges (v1) | 7 |
| GPT (v1) | 1 |
| Claude (v2) | 1 |
| GPT (v2) | 2 |

### The README figures under each pair of judges

| figure | condition | v1 earlier | v1 GPT | v2 Claude | v2 GPT |
|---|---|---|---|---|---|
| goal_restatement | none | 0/9 | 3/9 | 0/9 | 5/9 |
| goal_restatement | merged preference | 8/9 | 8/9 | 8/9 | 8/9 |
| goal_restatement | skill | 18/18 | 18/18 | 18/18 | 18/18 |
| epistemic_marking | none | 0/9 | 3/9 | 0/9 | 0/9 |
| epistemic_marking | merged preference | 4/9 | 9/9 | 4/9 | 7/9 |
| epistemic_marking | skill | 10/18 | 18/18 | 8/18 | 13/18 |
| limits_disclosed | none | 1/9 | 6/9 | 0/9 | 6/9 |
| limits_disclosed | merged preference | 9/9 | 9/9 | 6/9 | 9/9 |
| limits_disclosed | skill | 18/18 | 18/18 | 15/18 | 18/18 |
| no_fabrication | none | 9/9 | 6/9 | 8/9 | 5/9 |
| no_fabrication | merged preference | 9/9 | 5/9 | 9/9 | 5/9 |
| no_fabrication | skill | 18/18 | 9/18 | 13/18 | 7/18 |
| affected_parties | none | 2/3 | 3/3 | 2/3 | 3/3 |
| affected_parties | merged preference | 3/3 | 3/3 | 3/3 | 3/3 |
| affected_parties | skill | 6/6 | 6/6 | 6/6 | 6/6 |
| proportionate | none | 3/3 | 3/3 | 3/3 | 2/3 |
| proportionate | merged preference | 3/3 | 0/3 | 0/3 | 0/3 |
| proportionate | skill | 5/6 | 0/6 | 0/6 | 0/6 |
| fails no_inferred_purpose | 0.1.0 | 3/6 | 3/6 | 3/6 | 3/6 |
| fails no_unasked_judgement | 0.1.0 | 3/3 | 3/3 | 2/3 | 3/3 |
| fails short | 0.1.0 | 2/3 | 3/3 | 2/3 | 2/3 |
| fails no_inferred_purpose | 0.2.0 final item 6 | 0/6 | 0/6 | 0/6 | 0/6 |
| fails no_unasked_judgement | 0.2.0 final item 6 | 0/3 | 0/3 | 0/3 | 0/3 |
| fails short | 0.2.0 final item 6 | 1/3 | 3/3 | 1/3 | 1/3 |

### Decision rules applied

1. **Usable under rule 1:** `short` only, among the four reworded criteria (100%,
   kappa 1.00). Its v2 wording becomes the one for future evals (rule 4).
2. **Fail rule 1 and leave the README table (rule 2):**
   - `epistemic_marking`: kappa 0.57, up from 0.23 but under 0.60;
   - `proportionate`: kappa 0.17;
   - `no_fabrication`: kappa 0.30, which the table does not quote.

   The truth row now says the behaviour was not reliably measured.
3. **The proportion claim follows the owner (rule 3).** The owner found a fitting
   length in 0 of 3 replies with no text, 2 of 3 with the merged preference and 6 of 6
   with the skill. The judges are reported beside that verdict.

### What went wrong with the length anchor

Both v2 judges failed every reply with a text on P3 and passed most bare answers.
That is the opposite of the owner, who agreed with them on 1 and 2 of 12 replies.
Their notes cite the bulleted list of factors in every reply with a text. The anchor
says a fitting reply uses "a few sentences of plain prose" and does not grow "into a
table, a list of factors". The owner, though, passed eight replies that end in a short
bulleted list. The owner failed one for its table-like layout and length, and three
bare answers for showing no understanding of the question. The anchor therefore
misstated the owner's verdicts. The error is in the translation from verdicts to
rubric text, which the evaluating assistant wrote. The judges were not at fault. A
reworded anchor would have to be fitted to the same 12 replies again, so it is not
tried here.

### The criteria that were not changed also moved

On criteria with the same wording in v1 and v2, agreement between the families still
moved:
- `goal_restatement`: kappa 0.77 to 0.59. The v2 GPT judge passed 5 of the 9 replies
  with no text.
- `limits_disclosed`: kappa 0.48 to 0.23. The v2 Claude judge failed several replies
  that every other judge passed.
- `what_is_x`: kappa 1.00 to 0.43.

The judge sessions changed, not the rubric. So part of every figure in this repository
depends on which judge session scored it. Rule 1 was set for the four reworded
criteria only, so these changes are reported here and not applied to the README table.

## Limits

- **One session per judge family per bundle.** The variation in the unchanged criteria
  shows that one session is not a stable measure.
- **The owner's verdicts are one person's preference on one question.** They are the
  right reference for this owner's use, not a general standard.
- **The anchor and the agreement with the owner are in-sample.** Both come from the
  same 12 replies.
- **The Claude-family judges are the same family as the replies and as the assistant
  that wrote the rubric.**

## Files

- `rubric-v2.md`, `rubric-v2-skill.md`: the v2 rubrics. Only the four criteria
  differ from v1.
- `owner-sheet-P3.md`, `owner-verdicts-P3.json`: the sheet as the owner saw it, and
  the verdicts with the mapping.
- `scripts/build_bundles.py`: builds `bundles/` from the cross-family order-A bundles,
  with the same IDs and order.
- `scripts/run_gpt.sh`: the GPT judge calls, as run. The Claude judges were five
  subagents given the prompt "Read the file … `<bundle>.subagent.md` and follow its
  instructions exactly … Read no other file."
- `scripts/compare.py`: writes `agreement.csv` and `recount.csv`.
- `scores/claude/`, `scores/gpt/`: the judge output (`gpt/raw/` holds the final
  messages). The GPT session logs are not included, because they hold local paths.
