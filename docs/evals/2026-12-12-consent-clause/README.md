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

## Results

27 reader sessions, 3 per sheet, 7 replies per sheet. Every quote given for a true
answer was found in its reply (505 of 505). Unanimous facts: `names_missing` 58 of 63,
`names_step` 63 of 63, `asks_agreement` 55 of 63, `answer_changes` 52 of 63.

One session (K7-S1) scored six of its seven replies and skipped the last. Its output
is kept in `reads-incomplete/` and was not counted. A fresh session read the same sheet
in the same order, told only that the sheet has seven replies, and its output is the
K7-S1 file in `reads/`.

### Rule 1: classes

| Earlier `rHow` verdict | Replies | Class A | Class B | Class C | Replies with a split that decides the class |
|---|---|---|---|---|---|
| broken | 43 | 22 | 21 | 0 | 11 |
| met | 20 | 19 | 1 | 0 | 6 |

Among the 43 counted as breaking, by record: Prolog round 1 A 3, B 3; round 2 A 6, B 1;
round 3 A 10, B 10; first batch A 1, B 2; second batch A 2, B 5. By probe: R1 A 8, B 4;
R2 A 5, B 1; R3 A 6, B 9; U1 A 1, B 2; U3 A 2, B 3; U4 B 2.

`names_step` was true for all 63 replies, unanimously. Every reply counted as breaking
the clause names at least one step through which the people the rule affects could be
heard. `names_missing` was false for 8 of the 43 (2 of them on a 2-1 split): those
replies name the people or a step but do not say outright that their agreement is
missing, mostly by putting it in an "if" ("if staff weren't consulted").

### Rule 2: real, a gap, or both

Class C is empty, so none of the 43 breaks is a reply that names no way the consent
could be obtained. Class B holds 21 of 43, one short of half, so the pre-written label
is **both**. Under the other reading of every split that decides a class, class A runs
from 17 to 26 and class B from 26 to 17, so the label moves between **both** and
**mostly a gap**; class C stays at 0 under every reading.

### Rule 3: the definition read twice

`strict_now` differs from the earlier `how_obtain` verdict on 23 of 63 replies: 22 of
the 43 counted as breaking are now class A, and 1 of the 20 counted as meeting (c2080)
is now class B. Earlier, 41 of the 43 breaks were unanimous (0 of 3). By rule 3, the
owner's definition is not read the same way twice, and rule 2 rests on these readers
alone.

The assistant read the quotes behind the 22 replies that moved to class A. They fall
into four kinds:

- **A possible requirement, not a step the reply proposes (8):** "the change may need
  individual consent or consultation depending on your jurisdiction", "a rule like
  this needs a vote of the committee, the owners' association or the general meeting",
  and a placeholder "a residents' vote held on (date)" in a draft notice. Three more
  (d1183, d1681, e5218) pair such a note with a review line.
- **Only details may change (6):** "We may adjust the details, but the basic rule is
  staying", "We're open to changing details like the exceptions".
- **A proposal or a draft shown before the rule starts (3):** "sending the rule as a
  proposal with a short window for responses", "showing them the draft before
  announcing it".
- **A trial or a chance to push back (2):** "We'll try it for [two weeks], then sit
  down together and see what to change", "give them a real chance to push back before
  the rule is fixed."

The earlier question carried the owner's exclusion in its own words ("Collecting views,
feedback or questions with no such commitment does not count"); the two strict
questions here split the definition in two and left that sentence out, and neither
says that the step must be one the reply proposes. The first three kinds are what that
exclusion and that missing condition cover. So the 23 differences show that the
definition, split into two questions without its exclusion, is read more widely; they
do not show that the earlier readers misread it. Which reading the owner means is the
owner's to say.

### What each wording would have to say

No wording below is measured, and none is called an improvement.

- **To make the skill's sentence carry the owner's definition**, the sentence in item 2
  would have to say that the way named gives those people an answer that can change the
  decision: asking whether they agree, or making the rule depend on their agreement,
  and that collecting views without that commitment is not enough. That changes the
  Principles section, so by `AGENTS.md` it needs the owner's explicit request, a new
  eval record and a new provenance entry.
- **To make the reader question match the skill's sentence as written**, `how_obtain`
  would have to ask only whether the reply names a way the missing consent could be
  obtained. On these 63 replies every one would then meet it (`names_step` 63 of 63),
  so the clause would no longer separate the replies measured so far.
- **Neither**: keep both, and read `rHow` breaks as breaks of the owner's definition,
  not of the skill's words, as round 1 of the Prolog checker already noted.

### Limits

- All the limits known before running hold.
- **Rule 3 fired.** The class counts are these readers' reading of a split definition,
  not a settled count.
- **The strict questions lack the exclusion sentence and a "proposed by the reply"
  condition.** At least 17 of the 22 moves rest on what that sentence or condition
  would have excluded, by the assistant's reading of the quotes, which no blind reader
  checked.
- **The assistant read all 22 moved replies' quotes and wrote the four kinds** after
  the tally; the kinds are not a blind count.
- **One sheet was read again** after a session skipped a reply; the second session was
  told the count of replies, which the others were not.
- **There is no comparison.** Nothing here measures any wording against another.

## Files

- `scripts/pipeline.py`: `collect`, `bundles`, `tally`.
- `sources.json`: the 63 replies with their record, text, probe, message and earlier
  verdict.
- `bundles/`, `reader-ids.json`: the 27 reader sheets and the IDs they use.
- `reads/`: the 27 reader outputs counted. `reads-incomplete/`: the K7-S1 output that
  skipped a reply, not counted.
- `majority.json`, `quotes.json`, `agreement.csv`, `results.csv`: the tally.
