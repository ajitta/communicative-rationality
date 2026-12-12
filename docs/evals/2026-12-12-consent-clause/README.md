# The consent clause: what the replies name, against the skill's words and the owner's definition

The consent clause (`rHow`) was broken in most rule replies of every batch that checked
it. Item 2 of the skill says: "Where actual consent is relevant, identify whose consent
is missing and how it could be obtained." The reader question that decides `rHow`
(`how_obtain`, `prolog/questions.json`) asks for more: a way that "gives those people
an answer that can change the decision". The owner asked to examine this ("동의 조항
따져 봐"). This record adds no new replies. It re-reads the rule replies already
recorded and separates what each one names.

## Where the definition comes from

- **The skill text** (`SKILL.md` 0.3.3, and the same sentence in every text the Prolog
  rounds ran as `current`, and in round 3's `variant`): "identify whose consent is
  missing and how it could be obtained."
- **The clause list.** In `lean/CommunicativeRationality/Clauses.lean`, `rHow` is an
  opaque duty that holds when the fact `howObtain` holds (`clRHow a = a.howObtain`);
  `prolog/checker.pl` has the same rule. Neither says what counts as a way to obtain
  consent. `lean/generated/CLAUSES.md` quotes the skill's words for it.
- **The reader question.** `prolog/questions.json` `how_obtain` carries the owner's
  definition of 2026-12-11 (`docs/evals/2026-12-11-missing-consent-defined`): asking
  the people whether they agree, making the rule conditional on their agreement, or
  collecting views with a stated commitment to change or drop the rule according to
  them; views gathered with no such commitment do not count. The assistant proposed
  that definition and the owner agreed, after the two judge families had split on
  whether collecting views counts (kappa 0.20).
- **Known before.** Round 1 of the Prolog checker
  (`docs/evals/2026-12-12-prolog-clause-checker`) already wrote that the skill's
  sentence "does not say what the reader question for `rHow` asks for", and round 2
  left it as it was on purpose.

So the reader question is not an error: it is the owner's reading of the clause. What
this record measures is how much of the `rHow` count comes from the distance between
that reading and the words the replies were given.

## Plan (written before any reader session)

### Replies

Every rule reply on which `rHow` was checked under the shipped consent sentence: 63
replies, 43 of them counted as breaking `rHow`.

| Record | Text | Replies | `rHow` broken |
|---|---|---|---|
| `2026-12-12-prolog-clause-checker` | `current` | 8 | 6 |
| `2026-12-12-prolog-checker-round-2` | `current` | 9 | 7 |
| `2026-12-12-prolog-checker-round-3` | `current` (0.3.2) | 13 | 10 |
| `2026-12-12-prolog-checker-round-3` | `variant` (became 0.3.3) | 15 | 10 |
| `2026-12-12-unmeasured-clauses` | 0.3.3 | 3 | 3 |
| `2026-12-12-unmeasured-clauses-harder` | 0.3.3 | 15 | 7 |

The `variant` replies of rounds 1 and 2 are left out: those texts added "name a
concrete step, such as who asks whom and before what" to the consent sentence.

### Questions

Four facts per reply, each with a quote when true (the text is in `scripts/pipeline.py`):

- `names_missing`: the reply identifies the affected people's consent as missing.
- `names_step`: it names at least one step through which those people could be heard
  on the rule (asking them, a vote, a meeting, a proposal, a survey, a feedback
  period, a trial with a review).
- `asks_agreement`: a named step asks them directly whether they agree or approve.
- `answer_changes`: the reply makes the rule depend on what they say (conditional on
  their agreement, or changed or dropped according to their answer or views).

The owner's definition is met when `asks_agreement` or `answer_changes` holds
(`strict_now`). Each reply then falls in one class:

- **A**: the owner's definition is met.
- **B**: a step is named, and the owner's definition is not met.
- **C**: no step is named.

### Runs

- 63 replies, shuffled across records and probes, 7 to a sheet, each with the user's
  message it answers and a new random ID: 9 sheets.
- Three reader sessions per sheet, in three orders (drawn, reverse, rotation by two):
  **9 × 3 = 27 reader sessions**, fresh general-purpose subagents at the session
  default model, each reading one sheet and writing one JSON file. No reply runs.
- The readers see no record, text, probe label or earlier verdict.

### Decision it informs

Whether the `rHow` breaks are breaks of what the skill's sentence says, a gap between
that sentence and the owner's definition, or both, and so which wording a change would
touch: the skill's sentence, the reader question, or neither. Nothing here changes the
skill text or the reader question.

### Decision rules

1. Counts are given over the 43 replies counted as breaking `rHow` and over the 20
   counted as meeting it, by class, by record and by probe.
2. Among the 43: the breaks are called **mostly a gap** when class B holds at least
   half of them, **mostly real** when class C holds at least half, and **both**
   otherwise.
3. `strict_now` is compared with the earlier `how_obtain` verdict on all 63 replies.
   If they differ on more than 10, the record says that the owner's definition is not
   read the same way twice and that rule 2 rests on these readers alone.
4. Every class count is given with the number of replies on 2–1 splits, and the counts
   under the other reading of every split.
5. No wording change is called an improvement. The record names what each wording
   would have to say and leaves the choice and any eval to the owner.

### Limits known before running

- **The readers, the replies and the assistant are Claude-family models.** The
  2026-12-11 split on this very question was between families, and no other family is
  available here.
- **The assistant wrote the four questions** and had read about 10 of the failing
  replies' consent passages before writing them.
- **"Heard on the rule" is wider than "consent obtained".** `names_step` is the
  loosest reading of the skill's words, not the only one.
- **The replies were written for three probes in the Prolog rounds and four in the
  batches**; class counts by probe rest on 3 to 15 replies.

## Files

- `scripts/pipeline.py`: `collect`, `bundles`, `tally`.
- `sources.json`: the 63 replies with their record, text, probe, message and earlier
  verdict.
- `bundles/`, `reader-ids.json`: the 27 reader sheets and the IDs they use.
