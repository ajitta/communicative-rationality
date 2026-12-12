# Lean 4 model of the skill

A Lean 4 model of the Activation and Principles sections of
`plugins/communicative-rationality/skills/communicative-rationality/SKILL.md`
(version 0.3.2; findings 1–3 below are about 0.3.1, the text they were found in).
The shipped skill is now 0.3.4. 0.3.3 adds two sentences to item 2
(`docs/evals/2026-12-12-principles-0.3.3`), and 0.3.4 extends its consent sentence
(`docs/evals/2026-12-12-principles-0.3.4`). Neither change is in this model, and the model
was not rebuilt after those changes, so the checks below that compare the model's text
with the shipped `SKILL.md` are expected to fail until the model is updated.
It checks how the rules fit together. It does not check replies:
whether a sentence names the purpose behind a request, or whether a claim is
consequential, is a judgment the model takes as given.

Status: **built and checked** with Lean 4.20.0 (`leanprover/lean4:v4.20.0`) on
2026-12-11, including the 0.3.2 additions, the text generator, the redundancy
proofs with their candidate text, the clause-level model, and the short-sentence
rendering. `lake build` checks every theorem and every `example` with no `sorry`
and no warnings; `lake exe tests` passes 49 of 49 (12 cases for 0.3.1, 4 for 0.3.2,
3 checks that `SKILL.md` carries the 0.3.2 phrases, 4 checks of the generated text,
8 checks of the candidate text and the redundancy results, 11 checks of the clause
model, and 7 checks of the short-sentence rendering). The theorems use
only Lean's standard axioms (`propext`, `Quot.sound`; `#print axioms`). The first
build of the 0.3.1 model failed only on the layout of two structure literals in
`Findings.lean`; no proof had to change. The 0.3.2 additions built on the first
try. The clause model's first build failed on the layout of two structure
literals, one `simp` proof and one name that clashed with `Candidate.lean`; no
definition of a clause had to change.

Every result below is proved about this model, not about the skill text directly.
Each holds only as far as the model's definitions match the text, and the limits
are stated with each one.

```sh
cd lean
lake build        # checks every theorem and every `example`
lake exe tests    # runs the same cases as compiled code, plus string checks
lake exe gen      # writes generated/SKILL.md, REPORT.md, SKILL.candidate.md, CANDIDATE.md, CLAUSES.md,
                  # SKILL.readable.md, READABLE.md, SKILL.patterned.md, PATTERNED.md and CHECK.md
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
| `Clauses.lean` | Each sentence split into clauses (triggers, duties, prohibitions, exceptions), each its own definition, with a checker that can drop any one clause |
| `ClauseSearch.lean` | A witness for every clause the checker runs, and the overlaps found at clause level |
| `ClauseDoc.lean` | The shipped text cut at clause boundaries, with reasons as support links, and the before-and-after count |
| `Readable.lean` | The clause model rendered in short sentences, with the proof that it states every clause exactly once and a words-per-sentence measure |
| `Patterned.lean` | The clause model rendered from fields through fixed sentence patterns, with proofs that each clause is placed once, owns the modality words of its role and is said under exactly the conditions that guard it in the checker |
| `Gen.lean` | `lake exe gen`: writes the files in `generated/` |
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
| B | Item 2 heading, "(truth, rightness, sincerity)" | `item2_parenthetical_repeats_bullets`: the bullets name the same claims in the same order | A fact about the layout | 3 | Yes; added in revision 2 to fix the count of claims |
| C | Item 3 heading, "When comprehensibility or a validity claim is challenged" | `item3_heading_is_list_domain`: the heading names exactly what the list pairs | Nothing beyond the model | 7 | "When a validity claim" yes; "comprehensibility or" not run |
| D | Item 4, the generated forbidden list | `item4_split`, `item4_preserve_covers_dropped`: "Preserve … explicitly" already forbids dropping a disagreement silently | Nothing beyond the model | 0 against shipped | Gives the shipped, measured wording back |
| E | Item 6, "One rule never yields: do not report …" | `never_yield_is_item2_sincerity`: the rule is item 2's sincerity rule on reports | Nothing beyond the model | 4 | Yes, since 0.2.0 |
| F | Item 6, "This holds for the reply too: … governs, and" | `reply_clause_follows`: follows from "the skill governs" what it addresses | Reading: "output format" covers the reply's parts, order, opening and length (`ReplyAspect.aspect`) | 22 | Yes, run as part of 0.3.0's item 6; never removed in a run |
| G | Item 6, "on whatever it leaves unaddressed, these principles apply as usual" | `unaddressed_clause_follows`: follows from Activation | Reading: item 6's "governs" is the only exception to Activation (`principlesApply`) | 10 | Yes, as for F |
| H | Item 6, ", and otherwise does not enter it" | `otherwise_is_contrapositive` (clause model): the contrapositive of "enters the reply only through a listed part that fits it" | Nothing beyond the model | 6 | Yes, as for F |

An earlier cut A removed the Activation sentence "If the invoking message carries
a request, answer that request under the Principles", resting on
`invoking_reply_governed` and on the coarse model having no rule that a reply
answers its request. The clause model has that rule as a duty, and dropping it
changes a verdict (`cut_A_fails_at_clause_level`), so the candidate no longer
applies cut A. Cut H, found at clause level, is applied to the clause as cut F
leaves it.

Words cut are whitespace-separated words; the totals are in `CANDIDATE.md`. Cuts C and E replace the
words with a short hand-written phrase; B and D compute the replacement from the
model.

| Part | Shipped 0.3.2 | Candidate | Change |
|---|---:|---:|---:|
| Activation section | 96 | 96 | 0 |
| Principles section | 642 | 590 | −52 |
| Body (below the frontmatter) | 745 | 693 | −52 |

Cuts C, E and H are restatements whatever the readings are. B is about layout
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
matches exactly one piece of `Source.lean` once the edits before it are applied,
that the candidate's Principles section is shorter, that its Activation section
and item 4 stay as shipped, that cut H is applied, and the independence result
as compiled code.

## Splitting the sentences into clauses

`Source.lean` gives each sentence one piece and mostly one rule, and the rule's
judgment is one `Bool` the model takes as given. `Clauses.lean` goes one level
down. Each sentence is split into clauses, each with its own definition and a
role: a **trigger** (when a rule applies), a **duty**, a **prohibition**, an
**exception**, a **scope** clause, or a **definition**. Each clause lists the
mechanical steps its definition computes (the position of a sentence, how many
sentences, whether something is present, whether every affected party is named,
and so on) and the judgments it still leaves to the reader. `fineCheck` runs the
62 clauses that apply to one reply, and a switch drops any one of them.
`generated/CLAUSES.md` has the full table.

| | Count |
|---|---:|
| Clauses | 88 |
| run by the checker | 62 |
| triggers, duties, prohibitions, exceptions | 25, 33, 13, 6 |
| scope clauses, definitions | 5, 6 |
| clauses computed / mixed / opaque / definition | 17 / 27 / 38 / 6 |
| judgments left to the reader | 63 (`Source.lean` named 15) |
| reasons linked to the clauses they support | 5 |

A clause is *computed* when every step is mechanical, *mixed* when a mechanical
step runs over judgments, and *opaque* when it is only a judgment.

### How much of the text the model determines

`ClauseDoc.lean` cuts the shipped `SKILL.md` at clause boundaries and renders it
byte for byte. Each piece records the kind its text had in `Source.lean`, so the
same characters can be counted both ways. (The earlier figures above count the
generated text, which is 24 characters longer on item 4's line; these count the
shipped text.) Shares without the frontmatter's metadata, 5,408 characters:

| Kind | Before | After |
|---|---:|---:|
| derived | 10.6% | 16.1% |
| rule | 56.9% | 64.7% |
| reason | 4.7% | 4.7% |
| unmodelled | 23.9% | 10.6% |
| layout | 3.8% | 3.9% |

Derived and rule text together went from 67.5% to 80.8%. Five lists the text
gives inline are now computed from the model (the features that call for
verification, what sincerity discloses, the aspects a skill can address, the
aspects of a reply, the places a method can hold something), and text that had
no counterpart now has clauses: the description's invocation by name, grounding
claims in evidence, scrutiny of both sides' claims, and in item 6 the skill
governing what it addresses, putting things in the method's place, keeping
methods distinct, and not invoking more skills, widening the task or adding the
Principles to an agent's instructions. What stays
unmodelled is the preamble's two sentences, item 5's "Apply these principles
adaptively", "Scale the depth of scrutiny …" and "Prioritize substantive
results …", and item 6's "These principles are general guidance …".

Of the rule text, 20.0% is in computed pieces, 29.8% mixed, 44.6% opaque and
5.6% definitions. So most of what the model now states is still a judgment it
takes as given; splitting moved the mechanical part into the model and named
each judgment, nothing more.

### What the clause-level search found

- **Every checker clause matters** (`every_clause_matters`). For each of the 62,
  a witness shows it changes a verdict when dropped: a duty or prohibition is the
  only thing its witness breaks; a trigger or exception is what lets its witness
  pass. Checked by `decide`.
- **Cut A does not hold at this level** (`cut_A_fails_at_clause_level`). "answer
  that request under the Principles" is a duty here, and dropping it lets a reply
  to the invoking message pass without answering. Cut A rested on the coarse
  model having no such rule, and the candidate no longer applies it.
- **New overlap, cut H** (`otherwise_is_contrapositive`). Item 6's ", and
  otherwise does not enter it" is the contrapositive of "enters the reply only
  through a listed part that fits it". The text never says that a demand that
  fits must enter, so the clause does not add that either. The candidate
  applies it.
- **Known overlap, again** (`never_yield_is_two_sincerity_clauses`). The rule
  that never yields is item 2's two clauses on reports joined (cut E).
- **One judgment, two signs** (`opening_duty_is_ack_ban`,
  `no_ack_reply_without_exemption`). Item 1's opening duty and "leave out item
  1's opening sentence in that reply", read as a prohibition, are the same
  judgment with opposite signs, so the exception cannot go: without it no reply
  to an invocation without a request passes.
- **A clause that follows from its reason** (`ack_ban_follows_from_its_reason`).
  Read as a premise (with no request, no sentence names a goal), "because there
  is no request yet whose purpose it could name" gives the prohibition. The
  Activation reply's other duties do not (`ack_duties_leave_opening_open`).
- **Partial**: "the list is complete, so" gives "only through a listed part" but
  not "that fits it" (`listed_part_need_not_fit`); item 5's "direct" follows from
  "short" at one sentence plus the Activation duty to answer, which holds only on
  the invoking turn, and not at two sentences (`direct_from_short_and_answer`,
  `direct_not_from_short_at_two`).
- **Split apart**: in the coarse model "not a paraphrase" added nothing to
  "naming the purpose", because a sentence was one or the other; with the two
  judgments apart it matters (`fine_paraphrase_ban_independent`).
- **Tried, no overlap**: external verification and disclosing an unverified
  claim; a provisional assessment and not claiming agreement; item 1's
  clarification and item 3's matching answer to a challenge.
- **Agrees with the coarse checker**: on item 1's opening for any list of
  sentences (`lift_item1_opening`), and on fourteen concrete turns
  (`lift_agrees`).

### Reasons

The five "because", "since" and "so" pieces are support links to the clauses
they back (`ReasonId.supports`). The model does not prove a reason true. Two
links are examined by theorems (no request yet → the prohibition; the list is
complete → only through a listed part). The other three are not modelled: one is
a claim about how the text was measured, one about what a method defines, one
about agents a skill starts.

### Limits of the clause model

- Every judgment is a field set from outside: whether a sentence names the goal,
  whether a claim is current or consequential, whether a party is affected,
  whether the reply scrutinizes the user's claims. They are smaller than before,
  and still opaque.
- The model takes the reply already divided into sentences, statements, reports,
  named parties and disclosed items. That division is a reading, and even a
  computed clause rests on it.
- Roles and tiers are assigned by hand (`ClauseId.info`), as are the clause
  boundaries in `ClauseDoc.lean`.
- Item 6's clauses outside the checker (when a skill is in use, what it governs,
  listed parts) are examined by their own theorems, not by witnesses.
- The witnesses show that each clause changes a verdict in the model. They say
  nothing about whether readers follow it; that needs a run, as `AGENTS.md`
  describes.

## Rendering the clauses in short sentences

`Source.lean` and `ClauseDoc.lean` store the shipped sentences whole, so the text
they render reads like the shipped `SKILL.md`. Its longest sentence, item 6's
"This holds for the reply too: …", runs to 73 words and joins a scope clause, a
trigger, a definition, two prohibitions and a second scope with commas and
semicolons. `Readable.lean` renders the same 88 clauses a second way, written to
`generated/SKILL.readable.md`:

- about one clause per sentence; a trigger and its duty may share one ("If a
  material ambiguity cannot reasonably be resolved, ask for clarification");
- where several clauses share a condition, the condition is said once as a
  lead-in and the clauses follow as a list (the reply to an invocation without a
  request, the rightness checks, a skill that lists the parts of its reply);
- plain words where the shipped wording allows them;
- each reason in the sentence right after the rule it supports.

The words are still written by hand, one unit per clause or per small group of
clauses, and the lists the model computes (item 3's pairs, item 4's forbidden
outcomes, the aspects a skill can address, and so on) come from the same
definitions as before. What the kernel checks is the bookkeeping:

- every clause of `ClauseId.all` is stated by exactly one unit
  (`readable_states_each_clause_once`, `readable_clause_count`), so a sentence
  cannot be dropped or a rule repeated unnoticed;
- every reason appears once, in or next to a unit that states a clause it
  supports (`readable_reasons_placed`);
- each of the six sentences the clause model leaves unmodelled appears once
  (`readable_keeps_each_unmodelled_once`), and `lake exe tests` checks that these
  six are exactly the clause document's unmodelled pieces;
- every unit with words states a clause, gives a reason, keeps an unmodelled
  sentence or is computed from the model (`readable_no_untraced_unit`).

Words per sentence, counted by one function over the description and the body
(headings left out; a sentence ends at ". ", "? ", "! " or a line end, so a
lead-in ending in a colon counts as a sentence):

| Text | Sentences | Words | Average | Longest | Over 20 words |
|---|---:|---:|---:|---:|---:|
| `generated/SKILL.md` | 39 | 786 | 20.2 | 73 | 14 |
| `generated/SKILL.candidate.md` | 39 | 731 | 18.7 | 46 | 14 |
| `generated/SKILL.readable.md` | 89 | 847 | 9.5 | 20 | 0 |

`generated/READABLE.md` has the same table, written by `lake exe gen`, with each
clause and the sentences that state it. `lake exe tests` checks that no sentence
of the readable text is over 20 words and that its average is below
`generated/SKILL.md`'s.

Limits:

- Sentences are shorter, but the text is about 8% longer in words: lead-ins,
  "This is because", and subjects that a joined sentence could leave out. Words
  per sentence is a rough measure of how easy a text is to read; nothing here
  measured how easy it is.
- The readable text has not been run. It rewords measured text (all of the
  Principles section, which `AGENTS.md` keeps byte for byte in the shipped
  skill), so nothing here says a model follows it as well. It is a generated
  file, not a proposal for `SKILL.md`; using it there would need an eval.
- Five places strain, listed in `READABLE.md`: (U) becomes three sentences, so the
  reader has to hold two of them as conditions of the question; "an established
  intersubjective agreement" becomes "an agreement the parties have actually
  reached", which loses the term; item 6's places (an open question, a later
  step, a record) move out of the condition into a sentence of their own; "only
  to satisfy these principles" is said once and reached by "for that reason";
  and the Activation exception and prohibition stay one sentence because they are
  the same words.
- Items 3, 4 and 5 get short headings ("Answering a challenge", "Scrutiny and
  disagreement", "Proportion"). These are new words with no clause behind them.
- The checks are about which clause each unit claims to state. Whether its
  sentence says what the clause's definition says is not checked, as before.

## Rendering the clauses from fields and fixed patterns

The readable text above proves only bookkeeping: that each clause has a unit.
Whether a hand-written sentence keeps its clause's condition, polarity and scope
is left to the reader, and saying a shared condition once as a lead-in blurred
scope in places ("Otherwise it does not enter the reply").

`Patterned.lean` renders the same 88 clauses a third way, written to
`generated/SKILL.patterned.md`. A clause is not a sentence but fields: an
imperative (verb and object), a clause (subject, verb, rest, and whether it is
negated), a question, or a phrase that another clause takes in a slot. Fixed
patterns turn fields into sentences:

- the words that carry modality are not in any hand-written text. The patterns
  place "do not" for a prohibition stated as an imperative, "not" or "cannot" for
  a negated form, "only" for a restriction, "except when", "until", "after",
  "instead of" and "never" for exceptions;
- conditions are not in the sentences either. A group lists the trigger clauses
  that guard it, and the pattern says them once, as "If A and B:" before a list or
  "If A, ..." before one clause; a group may hold one nested group;
- no word refers outside its sentence: "it", "they", "this", "otherwise", "so",
  "then" and the like are replaced by the noun again.

What the kernel checks (`decide +kernel`, axioms `propext` only):

- each clause is placed exactly once, in a sentence, a lead, a heading or a slot
  (`patterned_states_each_clause_once`);
- the keywords each clause owns match the role `Clauses.lean` gives it: a
  prohibition owns one negation or one restricting "only", a duty none, a trigger
  one condition word unless it is said as an attribute ("a material ambiguity"),
  an exception one exception word, and nothing else owns these words
  (`patterned_modality_matches_role`, `patterned_no_unowned_modality`);
- for each of the 41 duties and prohibitions the checker runs and each of its 19
  triggers, the text says the clause under the trigger exactly when switching the
  trigger off at the clause's witness changes the checker's verdict on it
  (`grouping_matches_checker`), and likewise for the two exceptions it runs
  (`exceptions_match_checker`). So a list says its clauses under exactly the
  conditions that guard them, and no condition reaches a clause it does not guard;
- a condition said inside another clause's words ("that affects others") is said
  inside its own group (`patterned_slotted_conditions_at_home`).

`lake exe tests` adds the string checks: no hand-written leaf of a clause contains
a modality word, no sentence contains a word that refers outside it, the clauses
given a restricting "only" are those whose shipped words have one, and no
sentence is over 30 words.

Words per sentence, counted as for the readable text:

| Text | Sentences | Words | Average | Longest | Over 20 words |
|---|---:|---:|---:|---:|---:|
| `generated/SKILL.readable.md` | 89 | 847 | 9.5 | 20 | 0 |
| `generated/SKILL.patterned.md` | 76 | 906 | 11.9 | 30 | 5 |

Of the 1012 words rendered (headings included), 16% come from the patterns, 9%
from lists the model computes, 59% from hand-written leaves of clauses, 5% from
reasons, 9% from the sentences the model leaves unmodelled and 2% from words no
clause owns. `generated/PATTERNED.md` has these figures, written by `lake exe gen`.

`generated/CHECK.md` is the table for a person: 25 rows. It lists each clause
whose content words differ from its shipped words (15), the placements the
checker does not test (3 rows covering 6 clauses), the unmodelled sentences that
were reworded (2) and the lines with words no clause owns (5: three headings and
two sentences around computed lists). Every other clause uses its shipped
content words, rearranged only by the patterns.

On 2026-12-12 the 26 rows the table then had were read by two reviewers (model
subagents, not people) working separately, each given the clause's Lean
definition, the shipped words and the rendered sentence but not the table's own
notes or the other's verdicts. Both passed 19 rows. Four were reworded after that:

- "If the purpose is only to satisfy the Principles" read as a condition on the
  user's purpose, which item 1 defines; it is now "If invoking more skills or
  widening the task would serve only to satisfy the Principles";
- "a request that merely sounds like an invocation" narrowed the shipped "only
  sounds like this"; it is now "sounds like the skill's subject";
- "Except when the invoking message does not carry a request" could be read as
  exempting every later reply; it is now "Except in the reply to an invoking
  message that does not carry a request" (`ackExempt` is about one turn);
- (U) had been split into a question and a new "Judge ..." sentence, which added
  a duty; it is one question again, at 30 words, so the limit above is 30.

Three rows asked whether a list the model treats as complete is only examples in
the shipped text. Two more reviewers judged them from the shipped text, its
history and the eval records, leaving `lean/` out. They disagreed on all three, so
by the rule set for this check none changed on their word. The owner then chose
to treat one as examples: the places outside the current step, which
`docs/evals/2026-12-10-v0.2.1-concise/README.md` calls "the examples of a place in
the method". That sentence now says "such as".

Two more reviewers then dug into the other two lists: the commit diffs from the
draft through 0.3.0, the outside proposal, the eval records and their scoring,
the READMEs and the pull requests. No record states what either list was meant
to be, and no eval tells the readings apart, because every scored criterion
falls inside both lists. Both reviewers leaned toward examples for the aspects
of a task (about 60 to 65 percent): 0.3.0 splits matters into what the skill's
text addresses and what it leaves unaddressed, so a closed list would leave a
matter in neither half, and the 0.3.0 README summary drops the six. Against
that, 0.2.0 had the six as the direct object of "follow". The owner chose to
read the aspects of a task as examples, so that sentence now says "such as";
this sets an interpretation and is not a measured improvement, and `Aspect`
still has its six constructors. What a skill sets about the reply stays a
complete list: the evidence there was weaker (about 55 to 65 percent), and its
four items match the four conflicts the skill-compatibility evals found.

Limits:

- That a leaf means its clause is still not checked. The table narrows where to
  look; its word comparison is crude (function words dropped, a rough stem), so
  it can miss a change of meaning that keeps the same words.
- The text is longer than the readable one, because nouns replace pronouns.
- The patterned text has not been run either. It rewords measured text, so
  nothing here says a model follows it as well. It is a generated file, not a
  proposal for `SKILL.md`; using it there would need an eval.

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
