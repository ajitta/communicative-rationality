# Lean 4 model of the skill

A Lean 4 model of the Activation and Principles sections of
`plugins/communicative-rationality/skills/communicative-rationality/SKILL.md`
(version 0.3.1). It checks how the rules fit together. It does not check replies:
whether a sentence names the purpose behind a request, or whether a claim is
consequential, is a judgment the model takes as given.

Status: **not yet built.** The code was written without a Lean toolchain, so no
theorem below has been checked by Lean. Treat each as a claim until `lake build`
passes.

```sh
cd lean
lake build        # checks every theorem and every `example`
lake exe tests    # runs the same cases as compiled code, plus string checks
```

## Files

| File | What it models |
|---|---|
| `Basic.lean` | The validity claims, item 3's mapping, sentence and statement kinds |
| `Activation.lean` | When replies are under the Principles, from invocation to stop |
| `Principles.lean` | Items 1, 2, 4 and 5 as a checker, with the open choices as a `Reading` |
| `Compatibility.lean` | Item 6: when another skill is in use, which demands enter a listed reply, the rule that never yields |
| `Findings.lean` | Theorems on how rules interact, and concrete cases |
| `Tests.lean` | Runtime tests |

## What the model shows

1. **Activation and item 1 conflict on a strict reading.** Item 1 opens every reply
   with a sentence naming the purpose ("every response"). Activation answers an
   invocation without a request with one sentence saying the Principles are in
   effect. No reply does both (`activation_ack_breaks_strict_item1`). Read item 1 as
   applying only when there is a request, and both hold. The text does not say which
   reading is meant; item 5 ("not as a rigid checklist") points to the second.
2. **Items 1 and 5 conflict if "short" means one sentence.** A simple factual answer
   that opens with the purpose sentence has at least two sentences
   (`item1_item5_clash_at_one`). At two sentences both hold.
3. **Item 3 is wider than item 2.** Item 3 says "when a validity claim is
   challenged" and lists comprehensibility; item 2 names three validity claims and
   item 1 calls comprehensibility a precondition (`item3_lists_more_than_item2`).
   Habermas does count four claims with comprehensibility among them, so this is a
   wording gap, not an error of theory. Item 3's four ways of answering a challenge
   are all different (`redeem_injective`).
4. **Item 6 can keep the rightness assessment out entirely.** If a skill lists the
   parts of its reply and none is a question or a condition, the assessment cannot
   enter (`rightness_needs_question_or_condition`).
5. **The rule that never yields cannot break a skill's format** when the format is a
   list of parts and a cap: dropping false reports keeps the reply conforming
   (`never_yield_keeps_format`). A skill that requires a part saying a check passed
   is outside this model.
6. **A skill can stay "in use" for the rest of the conversation.** Item 6 keeps a
   skill in use after its work is delivered for each message its text says how to
   handle; a skill that addresses every message never stops governing
   (`in_use_forever_if_it_handles_everything`).
7. **Activation holds from invocation until stop** (`invocation_governs_until_stop`),
   and nothing is governed before an invocation (`nothing_before_invocation`).

## What the text leaves open

These are parameters or modelling choices, not rules the text states:

- whether the reply to the message that says stop is still under the Principles
  (modelled as not);
- what counts as the user saying to stop;
- when "actual consent is relevant", and what follows when (D) or (U) fails;
- which listed part fits each demand other than the rightness assessment
  (`FitRelation`), and whether naming missing consent counts as part of that
  assessment;
- the thresholds behind "where the difference matters", "as appropriate",
  "material ambiguity" and "short".

## What is not modelled

Item 4 is modelled only as which outcomes of a disagreement are allowed, and item 5
only as the length limit for a simple factual question. "Scale the depth of
scrutiny", "critical scrutiny of your own claims", the Habermas-style tests (D) and
(U) themselves, and the matching of truth claims to evidence are judgments with no
formal content in the text, so the model records whether they were done, not
whether they were done well.
