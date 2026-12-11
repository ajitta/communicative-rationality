# Record 2026-12-11: one word in item 6

This record has no runs and no scores. It records a text review of item 6 (Skill
compatibility) and the change it led to in 0.3.1: in the sentence on the reply,
"binds" becomes "governs". Nothing else in the Principles changes
(`texts/principles-0.3.1.txt`). The 0.3.1 text has not been run, so every figure for
item 6 in the earlier records is a figure for the 0.3.0 wording.

## Why

The owner asked for item 6 to be restructured under `dia-regula` (dialectic-skills
7.1.1), a standard for text that a model follows, after first restating what item 6 is
for. The assistant read item 6 as follows. While another skill is in use, the reply
should be what that skill alone would give on everything the skill sets, with the
principles filling only what it leaves open and never reporting a check that did not
occur. The problem it addresses is the one measured in
[`2026-12-10-skill-compatibility`](../2026-12-10-skill-compatibility/README.md):
without item 6, replies stated purposes the user had not given and added unasked
labour-law notes. This reading is the assistant's, not the owner's words.

The assistant's own review of the 0.3.0 wording found four breaches of the standard:

- **Structure (a rule with more than two cases is written as sub-items):** five cases
  (what the skill addresses, what it leaves unaddressed, the reply, a place in the
  method, a conflict) and an exception inside one of them ("for the normative
  rightness assessment of item 2, only a question or a condition fits") are chained in
  one paragraph.
- **Rule 1 (one paragraph, one rule):** "Keep the methods of several skills distinct …"
  and "Do not invoke more skills …" sit between the precedence rule and its exception
  ("One rule never yields") and fallback ("If a conflict …"). That these are unrelated
  rules is the assistant's reading.
- **Rule 4 (one name per thing):** "governs" and "binds"; "the requested method", "the
  method" and "another skill's method"; "something these principles call for" and "a
  demand of these principles".
- **Rule 3 (each instruction with its reason):** "Keep the methods of several skills
  distinct and their intermediate results intact." has none.

## Drafts and independent reviews

Two restructured drafts were written and each was reviewed by a fresh general-purpose
subagent (model `claude-opus-5-5`). Each reviewer was given the standard, the 0.3.0
item 6, the draft, the Principles and the two 2026-12-10 item 6 records, and not the
assistant's findings (`reviews/prompt.md`). The reports are kept as returned.

- **Draft 1** (`texts/item6-restructure-v1.txt`, [review 1](reviews/review-1.md)). The
  reviewer found that the lead sentence claimed the skill decides in every case,
  including the case where the principles apply; that as parallel sub-items the cases
  lost the order in which the 0.3.0 text lets the reply limit and the placement
  sentence qualify "these principles apply as usual"; that "decides before" added a
  third verb for one relation; and that the reason added to the last paragraph did not
  fit "keep … distinct", while its "intact" conflicted with the unaddressed case.
- **Draft 2** (`texts/item6-restructure-v2.txt`, [review 2](reviews/review-2.md)) nested
  the reply limit and the placement sentence under the unaddressed case. A new reviewer
  found that "within two limits" counts two while further limits sit in the next
  paragraph; that the reply sub-item restates the addressed case under the unaddressed
  one; that the conflict case overlaps the others; and that the placement sentence,
  which the skill-compatibility record names as the likely cause of the drop in
  labour-law notes, is now conditional, with its parenthetical now plainly listing "an
  open question" as a place, the form the clause6-revised record flagged in the
  rejected proposal.

The two reviewers disagree on how the 0.3.0 parenthetical "(an open question, a later
step, a record)" attaches: review 1 reads it as possibly naming what the principles
call for, review 2 as probably naming places. This record does not settle it.

## Decision

Every restructure tried changed how the measured sentences read, so none was adopted.
The owner chose the assistant's recommendation: keep the 0.3.0 wording and change only
"binds" to "governs". Both reviewers list that pair as a Rule 4 breach that the drafts
fixed, and neither lists the change among the changes of meaning. That is a judgement
on wording, not a measurement.

The other renames were not made. Both reviews treat "the requested method" → "the
skill's method" as a change of meaning (review 1, 3f; review 2, 3f), and review 1 reads
"something these principles call for" → "a demand of these principles" as a possible
narrowing (3h).

## Findings left in the 0.3.1 text

- Structure: the five cases and the item 2 exception are still chained in one
  paragraph.
- Rule 4: "the requested method", "the method" and "another skill's method"; "something
  these principles call for" and "a demand of these principles".
- Rule 3: "Keep the methods of several skills distinct and their intermediate results
  intact." has no reason; "Do not invoke more skills or widen the task only to satisfy
  these principles" has only its condition.
- Rule 1 (the assistant's reading): the paragraph joins the precedence rule with the
  rules on several skills, more skills and agents.
- Rule 2 (the assistant's reading): "addresses", with "its scope" and "interaction
  rules" in its list, can be read widely enough that a skill covers almost any matter.
- Review 1: "conflict" does not say between what.

## What a restructure would need

Any restructure, including a third draft that answers review 2, is a change of meaning.
Before it replaces the 0.3.0 wording it needs runs: at least the Q and Q2 cells of
[`2026-12-10-clause6-revised`](../2026-12-10-clause6-revised/README.md) (6 runs), and
better all 21, scored blind in three judge sessions.

## Limits

- No runs. That "binds" and "governs" mean the same here is a reading of the text.
- Both reviewers and the assistant are the same model family. The reviews are model
  judgements, and their statements about how behaviour could change are predictions.
- `dia-regula` is a standard from another plugin; its rules are not measured in this
  repository.
