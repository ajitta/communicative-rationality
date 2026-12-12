# Record 2026-12-11: three conflicts found by the Lean model

This record has no runs and no scores. It records the 0.3.2 wording changes, made so
that three conflicts a Lean 4 model of the skill found in 0.3.1 no longer arise in that
model. The model is in `lean/`; its README states each finding and its limits. The
0.3.2 Principles are in `texts/principles-0.3.2.txt`. The 0.3.2 text has not been run,
so every figure for items 3 and 5 in the earlier records is a figure for the wording
before 0.3.2.

## Why

The owner asked to fix the skill's wording after the model was built
(2026-12-11). The model had found three places where two rules of 0.3.1 cannot both
be kept, or do not match, under some reading. For each, the change below picks one
reading and makes the text say it, with the fewest words added. Measured text is
changed only where the conflict sits inside the Principles.

## Changes

### 1. Activation and item 1

- **0.3.1 (Activation):** "If it carries none, reply in one sentence that the
  Principles are in effect for this conversation, and wait for the request."
- **0.3.2 (Activation):** the same, then "; leave out item 1's opening sentence in
  that reply, because there is no request yet whose purpose it could name."
- **Conflict:** read strictly, item 1 opens every reply with a sentence naming the
  purpose behind the request; the Activation reply is a single sentence of another
  kind. No reply does both (`activation_ack_breaks_strict_item1`).
- **Reading chosen:** item 1 does not apply to that one reply, because item 1 names
  "the purpose behind the request" and that reply answers a message with no request.
  The exemption is narrow: item 1 still applies to every other reply. The wider
  reading the model also offered (item 1 only for messages with a request) would
  change how a measured item reads for every later turn, so it was not taken.
- **Where:** the Activation section only, which may change without a new eval; the
  Principles are untouched for this one.

### 2. Items 1 and 5

- **0.3.1 (item 5):** "a simple factual question gets a short, direct answer."
- **0.3.2 (item 5):** "a simple factual question gets a short, direct answer after
  item 1's opening sentence."
- **Conflict:** if "short" means one sentence, a reply that opens with the purpose
  sentence and then answers is too long (`item1_item5_clash_at_one`).
- **Reading chosen:** the purpose sentence does not count against "short". The
  owner's blind verdicts point this way. In
  [`2026-12-10-rubric-v2`](../2026-12-10-rubric-v2/README.md) the owner judged all 6
  loaded-skill answers to the simple question (P3) a fitting length, at 231–452
  characters, and every skill run in
  [`2026-12-10-skill-form`](../2026-12-10-skill-form/README.md) named the purpose; of
  the answers with no instructions, one was judged 0 as "short, but no sign it
  understood what I asked". The other reading, that one sentence may both name the
  purpose and give the answer, was not taken, because item 1 asks for the purpose
  sentence as an opening of its own. "Short" stays undefined; the change only says
  where it is counted from.

### 3. Items 3 and 2

- **0.3.1 (item 3):** "When a validity claim is challenged, address it in the matching
  way: comprehensibility through clarification, …"
- **0.3.2 (item 3):** "When comprehensibility or a validity claim is challenged, …"
- **Mismatch:** item 3's heading speaks of validity claims and then lists
  comprehensibility, which item 2 does not count among the three claims and item 1
  calls a precondition (`item3_lists_more_than_item2`). The two rules can both be
  kept; the words do not agree.
- **Reading chosen:** comprehensibility stays a precondition, not a fourth validity
  claim, as items 1 and 2 have it, and a challenge to it is still answered by
  clarification. Adding it to item 2 instead would change a measured item and the
  skill's account of the theory.

## Check

The Lean model was extended with the 0.3.2 readings (`Reading.activationAckExempt`,
`Reading.shortAfterOpening`, `Turn.invocationWithoutRequest`) and a `0.3.2` section in
`lean/CommunicativeRationality/Findings.lean`. The 0.3.1 theorems are kept. See
`lean/README.md` for the theorems per finding. It was built with Lean 4.20.0 on
2026-12-11: `lake build` passed with no `sorry` and no warnings, and `lake exe tests`
passed 19 of 19, including three checks that `SKILL.md` carries the 0.3.2 phrases.

## Limits

- No runs. That the changes keep the measured behaviour of items 3 and 5 is a reading
  of the text, not a measurement. The purpose-sentence figures and the owner's length
  verdicts are for the earlier wording.
- The model takes sentence kinds as exclusive and takes judgments (whether a sentence
  names the purpose, whether a question is simple) as given. The theorems hold about
  the model, not about replies.
- The assistant chose the readings; the owner asked for the fix but did not choose
  them. They are open to change on review.
