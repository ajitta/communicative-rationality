# Lean 4 model of the skill

A Lean 4 model of the Activation and Principles sections of
`plugins/communicative-rationality/skills/communicative-rationality/SKILL.md`
(version 0.3.2; findings 1–3 below are about 0.3.1, the text they were found in).
It checks how the rules fit together. It does not check replies:
whether a sentence names the purpose behind a request, or whether a claim is
consequential, is a judgment the model takes as given.

Status: the 0.3.2 additions (the `0.3.2` section of `Findings.lean`, the new
`Reading` and `Turn` fields and the new tests) are **not yet built**. What follows
describes the 0.3.1 model as it was built.

Status of the 0.3.1 model: **built and checked** with Lean 4.20.0 (`leanprover/lean4:v4.20.0`) on
2026-12-11. `lake build` checks every theorem and every `example` with no `sorry`
and no warnings; `lake exe tests` passes 12 of 12. The theorems use only Lean's
standard axioms (`propext`, `Quot.sound`; `#print axioms`). The first build failed
only on the layout of two structure literals in `Findings.lean`; no proof had to
change.

Every result below is proved about this model, not about the skill text directly.
Each holds only as far as the model's definitions match the text, and the limits
are stated with each one.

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

Results that pointed to a tension in the 0.3.1 text. Each is still proved about
0.3.1; the section after this list shows that the 0.3.2 wording removes the first
three.

1. **Activation and item 1 conflict on a strict reading.** Item 1 opens every reply
   with a sentence naming the purpose ("every response"). Activation answers an
   invocation without a request with one sentence saying the Principles are in
   effect. No reply does both (`activation_ack_breaks_strict_item1`). Read item 1 as
   applying only when there is a request, and both hold (the `lenient` case in
   `Findings.lean`). The text does not say which reading is meant; item 5 ("not as a
   rigid checklist") points to the second, and with no request there is no "purpose
   behind the request" to name. Limit: the model takes sentence kinds as exclusive,
   so one sentence cannot be both the purpose sentence and the activation notice.
2. **Items 1 and 5 conflict if "short" means one sentence.** A simple factual answer
   that opens with the purpose sentence has at least two sentences
   (`item1_item5_clash_at_one`). At two sentences both hold. Limit: the text does
   not define "short", and this also rests on exclusive sentence kinds; a reader
   who allows one sentence to name the purpose and give the answer has no conflict.
3. **Item 3 is wider than item 2.** Item 3 says "when a validity claim is
   challenged" and lists comprehensibility; item 2 names three validity claims and
   item 1 calls comprehensibility a precondition (`item3_lists_more_than_item2`).
   This is a wording mismatch, not two rules that cannot both be kept, and the
   theorem only restates the definitions in `Basic.lean`. In his 1976 essay on
   universal pragmatics Habermas counts comprehensibility as one of four claims;
   later work treats it as a precondition, which is how item 1 uses it. Item 3's
   four ways of answering a challenge are all different (`redeem_injective`).
4. **Item 6 can keep the rightness assessment out entirely.** If a skill lists the
   parts of its reply and none is a question or a condition, the assessment cannot
   enter (`rightness_needs_question_or_condition`). This follows from item 6's own
   wording and may be intended.
5. **A skill can stay "in use" for the rest of the conversation.** Item 6 keeps a
   skill in use after its work is delivered for each message its text says how to
   handle; a skill that addresses every message never stops governing
   (`in_use_forever_if_it_handles_everything`). Limit: the model reads the end of
   the work as inclusive of the message that delivers it.

## The 0.3.2 wording

Version 0.3.2 rewords the skill so that findings 1–3 no longer arise in the model
(record: `docs/evals/2026-12-11-lean-conflicts`). The model reads 0.3.2 as `text032`
in `Findings.lean`: item 1 for every reply other than the one exempted, and "short"
at its tightest, one sentence.

| Finding | 0.3.1 | 0.3.2 | Theorems |
|---|---|---|---|
| 1 | Activation: "If it carries none, reply in one sentence that the Principles are in effect for this conversation, and wait for the request." | adds "; leave out item 1's opening sentence in that reply, because there is no request yet whose purpose it could name." | `item1_not_required_for_activation_ack_032`, `activation_and_item1_compatible_032`, `item1_still_required_elsewhere_032` |
| 2 | Item 5: "a simple factual question gets a short, direct answer." | "a simple factual question gets a short, direct answer after item 1's opening sentence." | `item5_counts_after_opening_032`, `item1_item5_compatible_032` |
| 3 | Item 3: "When a validity claim is challenged, …" | "When comprehensibility or a validity claim is challenged, …" | `item3_heading_031_misses_comprehensibility`, `item3_heading_032_covers_its_list` |

Limits:

- Finding 1 is removed for the reply to an invocation without a request only. Item
  1 still applies to every other reply, including later replies to messages with no
  request (a thank-you, say); the model does not call that a conflict, because no
  other rule asks for a different opening there.
- Finding 2 is removed for any limit of at least one sentence, because the purpose
  sentence no longer counts. "Short" is still undefined.
- Finding 3's theorems restate definitions, as before: they show that the new
  heading names everything item 3 lists, and nothing more.
- `lake exe tests` also checks that `SKILL.md` carries the three 0.3.2 phrases the
  model reads. It does not check that the model reads them rightly.
- None of this says how a model follows the text; 0.3.2 has not been run.

Results that show rules fit together:

6. **The rule that never yields cannot break a skill's format** when the format is a
   list of parts and a cap: dropping false reports keeps the reply conforming
   (`never_yield_keeps_format`). A skill that requires a part saying a check passed
   is outside this model.
7. **Activation holds from invocation until stop** (`invocation_governs_until_stop`),
   and nothing is governed before an invocation (`nothing_before_invocation`).
   Limit: the model takes the reply to the stop message as not governed.

The concrete cases in `Findings.lean` and `Tests.lean` run the checker on
invented turns (an activation, a simple factual question, a team rule that affects
others). They show the checker flags what each rule forbids; they are not
measurements of the skill and say nothing about how a model follows it.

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
