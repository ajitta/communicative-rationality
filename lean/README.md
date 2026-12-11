# Lean 4 model of the skill

A Lean 4 model of the Activation and Principles sections of
`plugins/communicative-rationality/skills/communicative-rationality/SKILL.md`
(version 0.3.2; findings 1–3 below are about 0.3.1, the text they were found in).
It checks how the rules fit together. It does not check replies:
whether a sentence names the purpose behind a request, or whether a claim is
consequential, is a judgment the model takes as given.

Status: **built and checked** with Lean 4.20.0 (`leanprover/lean4:v4.20.0`) on
2026-12-11, including the 0.3.2 additions, the text generator and the redundancy
proofs with their candidate text. `lake build` checks every theorem and every
`example` with no `sorry` and no warnings; `lake exe tests` passes 30 of 30 (12
cases for 0.3.1, 4 for 0.3.2, 3 checks that `SKILL.md` carries the 0.3.2 phrases,
4 checks of the generated text, and 7 checks of the candidate text and the
redundancy results). The theorems use only Lean's standard axioms (`propext`,
`Quot.sound`; `#print axioms`). The first build of the 0.3.1 model failed only on
the layout of two structure literals in `Findings.lean`; no proof had to change.
The 0.3.2 additions built on the first try.

Every result below is proved about this model, not about the skill text directly.
Each holds only as far as the model's definitions match the text, and the limits
are stated with each one.

```sh
cd lean
lake build        # checks every theorem and every `example`
lake exe tests    # runs the same cases as compiled code, plus string checks
lake exe gen      # writes generated/SKILL.md, REPORT.md, SKILL.candidate.md and CANDIDATE.md
```

## Files

| File | What it models |
|---|---|
| `Basic.lean` | The validity claims, item 3's mapping, sentence and statement kinds |
| `Activation.lean` | When replies are under the Principles, from invocation to stop |
| `Principles.lean` | Items 1, 2, 4 and 5 as a checker, with the open choices as a `Reading` |
| `Compatibility.lean` | Item 6: when another skill is in use, which demands enter a listed reply, the rule that never yields |
| `Findings.lean` | Theorems on how rules interact, and concrete cases |
| `Source.lean` | The whole of `SKILL.md` as pieces, each tagged with where its words come from |
| `Generate.lean` | Renders the pieces, counts characters by kind, compares with `SKILL.md` |
| `Redundancy.lean` | Which rules follow from others in the model, and which do not |
| `Candidate.lean` | A shorter candidate text: `Source.lean`'s pieces with the proved cuts applied |
| `Gen.lean` | `lake exe gen`: writes `generated/SKILL.md` and `generated/REPORT.md` |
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

## Generating the text from the model

Can the skill go text → Lean → text? `Source.lean` tries it with the model as the
source: it lays out all of `SKILL.md` 0.3.2 as pieces, and `lake exe gen` renders
them to `generated/SKILL.md`, which is never written over the shipped file.
`generated/REPORT.md` lists every piece with its kind and the definitions it is
attached to.

The result differs from the shipped `SKILL.md` on one line, and the reason is in
the model, not a slip in the layout:

- **Item 4.** The model forbids three outcomes of a disagreement
  (`resolutionAllowed`): strategic persuasion, unsupported concession, and
  dropping it silently. The text names the first two in "Do not resolve
  disagreements through …" and says the third as a positive rule in the next
  sentence ("Preserve unresolved disagreements explicitly"). Rendered from the
  model, the sentence reads "… through strategic persuasion, unsupported
  concession or silently dropping them."

Everything else comes out byte for byte. That says less than it seems, because
most of the text is stored next to the model rather than produced by it.
Characters by kind (6,198 in all; shares without the frontmatter's version and
lineage in brackets):

| Kind | Share | What it means |
|---|---:|---|
| derived | 9.6% (11.0%) | Computed from the model: which items appear, in what order, and how they pair |
| rule | 49.7% (56.7%) | Hand-written sentence attached to the definitions that state its rule |
| unmodelled | 20.8% (23.8%) | Hand-written, with no counterpart in the model |
| reason | 4.1% (4.7%) | "because" and "since" clauses |
| layout | 3.4% (3.8%) | Numbers, list markers, spaces, the frontmatter's keys |
| metadata | 12.4% | The frontmatter's version and lineage |

What each kind really is:

- **Derived (14 pieces).** The model decides the structure of six lists and where
  the skill's name appears: item 2's three claims and the order of its bullets
  (`ValidityClaim.all`), the kinds of statement in the truth bullet
  (`StatementKind.all`), item 3's heading (whatever item 3 lists that is not a
  validity claim, `item3Extras`) and its list (`redeem` over every
  `Challengeable`), item 4's forbidden outcomes (`resolutionAllowed`), the parts
  the rightness assessment may enter through (`rightnessParts`, proved to cover
  every part `FitRelation.rightness_only` allows), and the skill's name and title
  (`skillName`, which `invokes` also uses). Each list's completeness is proved
  (`*.all_complete`). The words in these pieces are still hand-written: one label
  per constructor, such as "demonstrable consistency between statements and
  actions" for `Redemption.consistencyOfStatementsAndActions`. Change `redeem` and
  item 3's sentence changes; change a label and only the words change.
- **Rule (40 pieces).** Half the text states rules the model defines, but the
  sentences are stored, not produced. Each piece names its definitions
  (`anchors`), and Lean rejects a name that does not exist, so deleting or
  renaming a definition breaks the build. Nothing checks that the sentence says
  what the definition says, except the three 0.3.2 phrases `lake exe tests` looks
  for. 13 of these pieces also rest on a judgment the model takes as given
  (`givens`: "material ambiguity", "where the difference matters", "consequential",
  "affects others", "moral norms", "actual consent is relevant", "simple factual",
  "short", whether there are inferred intentions or material assumptions, which
  message says stop, whether a sentence names the purpose, which part a demand
  fits, which later messages a skill handles). The model has the
  judgment's name as a field and no content for it.
- **Unmodelled.** The preamble ("mutual understanding", "not agreement at any
  cost"), "Ground claims in evidence and sound reasoning", item 4's "critical
  scrutiny", item 5 except its length rule, and most of item 6: that the skill
  governs what its text addresses, where to put what the Principles call for,
  keeping several methods distinct, and not widening the task. The description's
  "or when the skill is invoked by name" is here too: `invokes` models only the
  name at the start of the message.
- **Reasons.** Four clauses: why the Activation lasts for the conversation, why
  the acknowledgement leaves out item 1's sentence, why a skill governs what it
  addresses, and why the Principles stay out of an agent's instructions. The
  model has no place for a reason.

Limits:

- The kinds are assigned by hand, per sentence or clause, and nothing checks the
  assignment. A rule sentence can carry words the model does not cover ("and wait
  for the request", "counterevidence", "their order, its opening"); they are
  counted as rule.
- Characters measure where words come from, not how much of the meaning the model
  holds. A derived list of four items fixes more than its length suggests; a long
  rule sentence may rest on one Boolean field.
- So the answer to the question is: the model can give back the text's structure
  (which rules there are, which items each list holds, in what order, how they
  pair), and can catch a list that drifts from it, as item 4 shows. It cannot give
  back the sentences that state the rules, the judgments those rules leave to the
  reader, or the reasons. Those are kept beside the model and only checked to be
  attached to something that exists.

`lake exe tests` checks that the generated text differs from `SKILL.md` only on
the lines listed in `expectedDiffs`, that `generated/` is up to date, and that every
character has a kind.

## Cutting the text: what the model proves redundant

Can the model make the skill shorter? `Redundancy.lean` states, as theorems,
which sentences say nothing the model's other definitions do not already say,
and `Candidate.lean` removes them from `Source.lean`'s pieces. `lake exe gen`
writes the result to `generated/SKILL.candidate.md`, with every cut, its
theorem and a line diff in `generated/CANDIDATE.md`. The shipped `SKILL.md` is
not changed, and the candidate was not run.

"Redundant" here means redundant in the model. A theorem shows that removing
the words changes no verdict the model can give. It depends on the model's
definitions, on the readings written into them, and on the judgments the model
takes as given (`Turn.materialAmbiguity`, `FitRelation.fits` and the rest). A
sentence that only tells the reader how to make one of those judgments has no
counterpart in the model, so the model can neither cut it nor keep it. Whether a
model following the shorter text does as well is a question for an eval, and the
repo's records show why that matters: a shorter item 6 measured the same at 3
runs per probe and was not adopted (`docs/evals/2026-12-10-v0.2.1-concise`).

### No rule of the checker follows from the others

`every_check_independent`: for each of the 15 rules the checker for items 1, 2,
4 and 5 enforces, there is a turn and a reply that break that rule and no other.
So a checker without any one of them accepts a reply the full checker rejects.
In particular (D) does not follow from (U). None of the cuts below removes a rule
of the checker; every cut removes a restatement.

### Cuts the model proves (7)

| Cut | Where | What the theorem shows | Rests on | Words cut | Measured wording? |
|---|---|---|---|---:|---|
| A | Activation, 2nd sentence | `invoking_reply_governed`: the first sentence already governs the reply to the invoking message, whatever it carries | The model has no rule that a reply answers its request, so "answer" is outside it | 10 | Yes, since 0.1.0 (one later turn) |
| B | Item 2 heading, "(truth, rightness, sincerity)" | `item2_parenthetical_repeats_bullets`: the bullets name the same claims in the same order | A fact about the layout | 3 | Yes; added in revision 2 to fix the count of claims |
| C | Item 3 heading, "When comprehensibility or a validity claim is challenged" | `item3_heading_is_list_domain`: the heading names exactly what the list pairs | Nothing beyond the model | 7 | "When a validity claim" yes; "comprehensibility or" not run |
| D | Item 4, the generated forbidden list | `item4_split`, `item4_preserve_covers_dropped`: "Preserve … explicitly" already forbids dropping a disagreement silently | Nothing beyond the model | 0 against shipped | Gives the shipped, measured wording back |
| E | Item 6, "One rule never yields: do not report …" | `never_yield_is_item2_sincerity`: the rule is item 2's sincerity rule on reports | Nothing beyond the model | 4 | Yes, since 0.2.0 |
| F | Item 6, "This holds for the reply too: … governs, and" | `reply_clause_follows`: follows from "the skill governs" what it addresses | Reading: "output format" covers the reply's parts, order, opening and length (`ReplyAspect.aspect`) | 22 | Yes, run as part of 0.3.0's item 6; never removed in a run |
| G | Item 6, "on whatever it leaves unaddressed, these principles apply as usual" | `unaddressed_clause_follows`: follows from Activation | Reading: item 6's "governs" is the only exception to Activation (`principlesApply`) | 10 | Yes, as for F |

Words cut are whitespace-separated words; the totals are in `CANDIDATE.md`. Cut A
also rewrites "If it carries none" as "If the invoking message carries no
request", because its "it" pointed to the cut sentence. Cuts C and E replace the
words with a short hand-written phrase; B and D compute the replacement from the
model.

| Part | Shipped 0.3.2 | Candidate | Change |
|---|---:|---:|---:|
| Activation section | 96 | 86 | −10 |
| Principles section | 642 | 596 | −46 |
| Body (below the frontmatter) | 745 | 689 | −56 |

Cuts A, C and E are restatements whatever the readings are. B is about layout
only. F and G hold only under the two readings in the table, which are
definitions written for this purpose; each says what it rests on. G has a risk
the model cannot show: without the clause, a reader could take a skill in use as
setting the Principles aside altogether, and the model has no such reading
because it defines the exception as closed. F and G came from the outside
proposal for item 6, which was run as a whole, so no run tells what they
contribute.

### Tried, and does not hold

- **Item 4's prohibitions.** Neither "Do not resolve disagreements through
  strategic persuasion or unsupported concession" nor "Preserve unresolved
  disagreements explicitly" follows from the other: each forbids an end the
  other allows (`item4_do_not_not_implied`, `item4_preserve_not_implied`).
- **"Revise conclusions when better reasons or evidence emerge."** In the model
  it forbids nothing the other two do not (`item4_revise_is_no_prohibition`), but
  the sentence asks the reader to revise, and the model has no obligation to
  revise. Not cut.
- **The 0.3.2 Activation exemption** ("leave out item 1's opening sentence in that
  reply") is redundant only under the lenient reading, where item 1 binds only
  replies to a request (`exemption_redundant_if_lenient`). Under the strict
  reading the text supports ("every response"), it is what removes finding 1. Not
  cut.
- **Item 1's "Seek clarification" and item 3's "comprehensibility through
  clarification".** Both ask for clarification, on different triggers: a material
  ambiguity, and a challenge to comprehensibility. Both triggers are judgments the
  model takes as given, and nothing links them, so neither can be shown to cover
  the other. Not cut.
- **Item 6's "Where the method has a place for something these principles call for
  …, put it there".** It overlaps "a demand … enters the reply only through a listed
  part that fits it" (`enters`), but it also speaks of later steps, and the model
  has no steps. Not cut.
- **The description's "Apply … to every reply for the rest of the conversation".**
  It repeats Activation, but the host shows the description before the skill is
  loaded. Left as host metadata.

`lake exe tests` checks that the candidate files are up to date, that every edit
matches exactly one piece of `Source.lean`, that the candidate's Activation and
Principles sections are shorter, that item 4 stays as shipped, and the
independence result as compiled code.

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
