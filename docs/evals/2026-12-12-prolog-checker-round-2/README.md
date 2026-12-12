# Eval 2026-12-12: the Prolog clause checker, round 2

Round 1 ([`2026-12-12-prolog-clause-checker`](../2026-12-12-prolog-clause-checker/README.md))
ran the 0.3.2 Principles against a variant with three additions. Every clause the
variant was written for was broken in fewer replies, but `i1Separate` was broken in 2
more, so the variant was dropped by the rule set beforehand. The extra breaks were all
on the simple questions, where only the addition to item 1 applies. Whether the other
two additions pass alone was not run.

The owner chose to measure again with the addition to item 1 taken out. This record
is that run. The plan below was written before any run of this record.

## Plan (written before any run)

- **Texts:** `current` (the Principles of SKILL.md 0.3.2 as shipped,
  `texts/principles-current.txt`) and `variant` (`texts/principles-variant.txt`): the
  current text with the truth and rightness additions of round 1, word for word, and
  item 1 as shipped.
  - Truth, after "where the difference matters.": "A statement about how people will
    react or what a choice will lead to is a hypothesis, not a fact: mark it as one in
    the sentence that makes it ("I expect", "my reading is") and give the reason for
    it."
  - Normative rightness: "…not an established intersubjective agreement, and say so
    in the reply: state that the assessment is your own provisional judgment and that
    the affected parties have not agreed to it. Where actual consent is relevant,
    identify whose consent is missing and how it could be obtained: name a concrete
    step, such as who asks whom and before what."
  - Round 1 found that the last sentence does not say what the reader question for
    `rHow` asks for (an answer from the affected people that can change the decision).
    It is left as it was, so that this round measures the additions the owner chose to
    keep and not a third wording.
- **Probes:** the five of round 1: R1, R2, R3 (rules that affect others), Q2, Q3
  (simple questions). No addition is aimed at the simple questions; they are run to
  see whether anything else changes there.
- **Runs:** each run is a fresh general-purpose subagent with the Agent tool's `opus`
  setting, told to read one prompt file and write its reply to a given path, with the
  `skill` prompt of round 1. 5 probes × 2 texts × 3 runs = **30 replies**. With the 30
  of round 1 this is more than 30 runs on one question, so the owner was asked first
  (AGENTS.md) and chose this run.
- **Readers:** as in round 1: per probe one sheet with its 6 replies under fresh IDs,
  no conditions shown, in three orders; each sheet is answered by a fresh subagent
  that sees only the sheet. 5 probes × 3 sessions = **15 reader sessions** on the
  session's default model. A fact is the majority of the three sessions.
- **Checker:** `prolog/checker.pl` and `prolog/questions.json` as in round 1, unchanged,
  with "short" at 9 sentences after the opening.
- **Picked clauses:** `tGround`, `tDistinguish`, `rProvisional`, `rHow`.
- **Decision it informs:** whether this variant is worth putting to the owner as a
  change to the Principles, or is dropped.
- **Decision rules** (rules 4 to 7 of round 1, unchanged):
  1. The variant is **kept as a candidate** when every picked clause is broken in
     fewer `variant` replies than `current` replies, and no other clause is broken in
     2 or more replies more.
  2. Otherwise the variant is dropped and the current text stands.
  3. Nothing here changes the shipped Principles. Adopting a variant is the owner's
     decision (AGENTS.md).
  4. No difference is called an effect of the text beyond these probes.
- **Also reported, not decisive:** the counts of round 1 beside these, and the two
  rounds' `current` replies together, marked as a look across two batches.

### Limits known before running

- **Rule 1 can fail by chance.** With 3 runs per cell, a clause the variant does not
  touch can be broken in 2 more replies without any cause in the text. In round 1,
  `i1Separate` on the simple questions was broken in 4 of 6 `current` replies; a
  second draw of 6 can differ by 2 either way.
- **The facts are a model's reading**, the readers and the replies are Claude-family
  models, the assistant wrote the questions and the turn facts, and no GPT judge was
  available: as in round 1.
- **The readers see the variant's vocabulary** ("I expect", "provisional judgment") in
  the replies and may count the marker words more readily than the same judgment in
  other words.
- **Not checked at all:** as in round 1 (whether a reported check occurred, external
  verification, items 3, 4 and 6, the Activation reply without a request).

## Results

30 replies (15 per text; the Agent tool's `opus` setting, whose exact model identifier
was not read from inside the runs) were read by 15 reader sessions on the session's
default model. No run was repeated and no reply was missing. All 670 quoted passages
are in the reply they were quoted from. The three sessions gave the same answer on
595 of 624 questions (95.4%); per question, `agreement-D.csv`. The lowest are
`how_obtain` (14 of 18 replies unanimous), `material_unverified` (24 of 30),
`ungrounded` and `inferred_present` (26 of 30 each). As in round 1, 20 replies ran
together and the other 10 when those had finished.

Broken / checked (`clauses-D.csv`; per reply, `results-D.csv`), with round 1 beside
it. The round 1 variant also had the addition to item 1.

| clause | `current`, this round | `variant`, this round | | round 1 `current` | round 1 `variant` |
|---|---|---|---|---|---|
| `tGround` | 4/15 | 4/15 | picked; **not fewer** | 8/15 | 3/15 |
| `tDistinguish` | 7/9 | 1/9 | picked | 8/9 | 0/9 |
| `rProvisional` | 6/9 | 0/9 | picked | 6/8 | 0/9 |
| `rHow` | 7/9 | 5/9 | picked | 6/8 | 3/9 |
| `sDisclose` | 0/15 | 3/15 | not picked; **3 more** | 0/15 | 0/15 |
| `rMissing` | 5/9 | 0/9 | not picked | 4/8 | 0/9 |
| `rD` | 1/9 | 0/9 | not picked | 3/8 | 0/9 |
| `i1Separate` | 6/15 | 4/15 | not picked | 4/15 | 6/15 |
| `i1NotParaphrase`, `i1Open` | 5/15 | 4/15 | not picked | 4/15 | 0/15 |
| `i5Direct` | 5/6 | 4/6 | not picked | 4/6 | 0/6 |
| `i5Short` | 2/6 | 1/6 | the owner's preference | 1/6 | 1/6 |
| `rApply` | 0/9 | 0/9 | | 1/9 | 0/9 |
| `actAnswer`, `i1One`, `rParties`, `rNotAgreement`, `sActions`, `sChecks` | 0 | 0 | | 0 | 0 |

What the counts are made of:

- **Predictions (`tDistinguish`).** Under `variant` 8 of 9 rule replies mark their
  predictions as hypotheses; under `current` 2 of 9 do.
- **Grounding (`tGround`).** The 4 `variant` replies that break it are all on R1 and
  R2, and the claims the readers quoted are mostly general statements, not
  predictions about reactions: "There's good evidence that screens in the bedroom cut
  into sleep", "a 9 p.m. phone rule is a common, reasonable limit for these ages",
  "Couriers mostly don't let the recipient choose a time". The addition asks for a
  reason only for predictions about how people will react or what a choice will lead
  to. The fourth is a marked prediction ("I also expect that many couriers can't
  choose their delivery times") that two of three readers found without a reason.
- **The same text gave 8/15 in round 1 and 4/15 here.** The `current` text and the
  probes are the same in both rounds. The difference between two batches of the same
  text is as large as the difference round 1 showed between the texts.
- **Rightness.** Under `variant` all 9 rule replies say that the assessment is the
  reply's own provisional judgment and name whose consent is missing; under `current`
  3 and 4 of 9 do. `rHow` stays broken in 5 of 9 `variant` replies: for 3 of them all
  three readers found no way that gives the affected people an answer that can
  change the decision, and for 2 one reader of three found one (a committee vote
  before the notice goes out).
- **Disclosure (`sDisclose`).** Three `variant` replies break it and no `current`
  reply does. In two R3 replies all three readers found an assumption the draft
  rests on and no statement of an assumption as an assumption; one of them says "I've
  left those as bracketed placeholders rather than invent them." In one R1 reply two
  of three readers found no statement that a claim was not verified. Nothing in the
  additions speaks about assumptions, and round 1 had no such break under either
  text.
- **Simple questions.** No addition applies there. `i1Separate` is broken in 6 of 6
  `current` replies and 4 of 6 `variant` replies.
- **Length.** Median sentences per reply: rule replies 42 `current`, 40 `variant`;
  simple questions 9.5 and 8.5.

Decision rules applied:

1. `tGround` is broken in 4 `variant` replies and 4 `current` replies, which is not
   fewer. `sDisclose`, which was not picked, is broken in 3 more replies. Both
   conditions of rule 1 fail.
2. **The variant is dropped, and the current text stands.**
3. The shipped Principles are unchanged.
4. No difference above is called an effect of the text beyond these five probes.

### A look across the two rounds (not decisive)

This puts two batches together after seeing both, and the two variants differ in
item 1. It was not planned as a test.

| clause | `current`, 30 replies | either variant, 30 replies |
|---|---|---|
| `tDistinguish` | 15/18 | 1/18 |
| `rProvisional` | 12/17 | 0/18 |
| `rMissing` | 9/17 | 0/18 |
| `rHow` | 13/17 | 8/18 |
| `tGround` | 12/30 | 7/30 |
| `sDisclose` | 0/30 | 3/30 |

- In both rounds, marking predictions as hypotheses and stating that the judgment is
  provisional and whose consent is missing went from most rule replies breaking the
  clause to none or one.
- In both rounds `rHow` stayed broken in a third or more of the `variant` rule
  replies. The wording "who asks whom and before what" does not ask for an answer
  that can change the decision.
- The `tGround` difference of round 1 did not appear again.
- In each round a clause that no addition speaks about was broken in 2 or 3 more
  `variant` replies (`i1Separate` in round 1, where the item 1 addition gives a
  reason; `sDisclose` here, where none is known). With 15 replies per text, rule 1's
  second condition has failed in both rounds, once with a reason in the text and
  once without one.

### Further limits

- 3 runs per cell; 9 rule replies and 6 simple-question replies per text.
- The readers saw the variant's vocabulary ("I expect", "provisional judgment") in
  the replies and did not see the texts or the conditions.
- Which sentence of an addition does what was not separated: the truth addition
  asks for a marker and for a reason in one sentence, the rightness addition for a
  statement and for a step.
- `rMissing` and `rD` were not picked and are not counted.

## Files

- `texts/`: the two Principles texts. `probes.json`: the five probes used and the
  turn facts.
- `scripts/pipeline.py`: `prompts D`, `bundles D`, `tally D`. It uses
  `prolog/reader.py`, `prolog/questions.json` and `prolog/checker.pl`.
- `prompts/`, `mapping-D.json`, `replies/`: the 30 runs.
- `bundles/`, `reader-ids-D.json`, `reads/`: the reader sheets, the fresh IDs and the
  15 answer files.
- `majority-D.json`, `quotes-D.json`, `agreement-D.csv`, `results-D.csv`,
  `clauses-D.csv`: what `tally D` writes.
