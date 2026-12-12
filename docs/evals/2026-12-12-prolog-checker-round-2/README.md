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
