# Candidate SKILL.md: the cuts the Lean model proves

Written by `lake exe gen` from `CommunicativeRationality/Candidate.lean`. Do not edit by hand.

`SKILL.candidate.md` is the 0.3.2 text with the cuts below. It is not shipped and was not run. Each cut removes words that the model's other definitions already say. That is a fact about the model: it depends on the model's definitions and readings, and on the judgments the model takes as given. Whether a model following the text does as well without these words is for an eval to show.

## Word counts

Words are runs of characters between whitespace.

| Part | Shipped 0.3.2 | Candidate | Change |
|---|---:|---:|---:|
| Activation section | 96 | 86 | -10 |
| Principles section | 642 | 596 | -46 |
| Body (below the frontmatter) | 745 | 689 | -56 |

## Cuts

### A. Activation, second sentence

- **Theorems:** `CR.invoking_reply_governed`, `CR.invocation_governs_until_stop`
- **Why:** The first sentence already governs the reply to the invoking message, whatever it carries; the one-sentence notice applies only to an invocation without a request. The model has no rule that a reply answers its request, so the word "answer" is outside it. The next sentence names the invoking message again, because its "it" pointed to the sentence that is cut.
- **Measured:** In the Activation section since 0.1.0, run for one later turn (2026-12-10-skill-form). AGENTS.md lets the Activation section change without a new eval, with a provenance entry.
- **Replacement:** hand-written

Before:

```text
If the invoking message carries a request, answer that request under the Principles.
```

After:

```text
(removed)
```

Before:

```text
If it carries none, reply in one sentence that the Principles are in effect for this conversation, and wait for the request
```

After:

```text
If the invoking message carries no request, reply in one sentence that the Principles are in effect for this conversation, and wait for the request
```

### B. Item 2, heading

- **Theorems:** `CR.item2_parenthetical_repeats_bullets`, `CR.ValidityClaim.all_complete`
- **Why:** The three bullets name the same claims in the same order; both come from `ValidityClaim.all`. A fact about the layout.
- **Measured:** Added in the measured revision 2-revised.txt to fix the count of validity claims (2026-12-10-preference-form); in every run since.
- **Replacement:** computed from the model

Before:

```text
Validity claims (
```

After:

```text
Validity claims
```

Before:

```text
truth, rightness, sincerity
```

After:

```text
(removed)
```

Before:

```text
):
```

After:

```text
:
```

### C. Item 3, heading

- **Theorems:** `CR.item3_heading_is_list_domain`, `CR.item3_heading_032_covers_its_list`
- **Why:** The heading names exactly what the list pairs with a way of addressing it, so the list carries the enumeration. The new opening words are hand-written.
- **Measured:** "When a validity claim is challenged" was in every run; 0.3.2's "comprehensibility or" was not run (2026-12-11-lean-conflicts).
- **Replacement:** hand-written

Before:

```text
When 
```

After:

```text
(removed)
```

Before:

```text
comprehensibility or a validity claim
```

After:

```text
(removed)
```

Before:

```text
 is challenged, address it in the matching way: 
```

After:

```text
Address each challenge in the matching way: 
```

### D. Item 4, the forbidden ends

- **Theorems:** `CR.item4_split`, `CR.item4_preserve_covers_dropped`
- **Why:** The generator renders all three ends the model forbids; the third is already forbidden by "Preserve unresolved disagreements explicitly". Rendering only what the first sentence alone forbids gives the shipped wording back, so this cut removes the generator's addition, not shipped words.
- **Measured:** The result equals the shipped, measured wording.
- **Replacement:** computed from the model

Before:

```text
strategic persuasion, unsupported concession or silently dropping them
```

After:

```text
strategic persuasion or unsupported concession
```

### E. Item 6, the rule that never yields

- **Theorems:** `CR.never_yield_is_item2_sincerity`, `CR.never_yield_keeps_format`
- **Why:** The rule is item 2's sincerity rule on reports, item for item. Item 6 needs only to say that it never yields. The new sentence is hand-written.
- **Measured:** In item 6 since 0.2.0, in every item 6 run (2026-12-10-skill-compatibility, 2026-12-10-clause6-revised). A shorter wording of it was run in 0.2.1 and not adopted (2026-12-10-v0.2.1-concise).
- **Replacement:** hand-written

Before:

```text
One rule never yields: do not report actions or checks that did not occur.
```

After:

```text
Item 2's rule on reporting actions and checks never yields.
```

### F. Item 6, the clause on the reply

- **Theorems:** `CR.reply_clause_follows`
- **Why:** Follows from "the skill governs" whatever its text addresses, which lists output format, if output format covers the reply's parts, order, opening and length. That reading is a definition in the model (`ReplyAspect.aspect`).
- **Measured:** From the outside proposal for item 6; kept in the revision run as a whole in 2026-12-10-clause6-revised. No run removed it.
- **Replacement:** hand-written

Before:

```text
This holds for the reply too: whatever the skill sets about it (its parts, their order, its opening, its length) governs, and 
```

After:

```text
(removed)
```

Before:

```text
where the skill lists the parts of its reply, the list is complete, so a demand of these principles enters the reply only through a listed part that fits it, and otherwise does not enter it
```

After:

```text
Where the skill lists the parts of its reply, the list is complete, so a demand of these principles enters the reply only through a listed part that fits it, and otherwise does not enter it
```

### G. Item 6, what a skill leaves unaddressed

- **Theorems:** `CR.unaddressed_clause_follows`
- **Why:** Follows from Activation, which applies the Principles to every reply, if item 6's "the skill governs" is the only exception. That reading is a definition in the model (`principlesApply`). Without the clause a reader could take a skill in use as setting the Principles aside altogether; the model cannot express that reading.
- **Measured:** From the outside proposal for item 6; kept in the revision run as a whole in 2026-12-10-clause6-revised. No run removed it.
- **Replacement:** none: the words are removed

Before:

```text
; on whatever it leaves unaddressed, these principles apply as usual.
```

After:

```text
.
```

## Lines that differ from the shipped SKILL.md

### Line 6

Shipped:

```text
  version: "0.3.2"
```

Candidate:

```text
  version: "0.3.2-candidate"
```

### Line 7

Shipped:

```text
  lineage: "The Principles section is, word for word, the text in docs/evals/2026-12-11-lean-conflicts/texts/principles-0.3.2.txt. Items 1-5 were measured as an account preference and as a loaded skill (docs/evals); item 6 was measured with three method skills from other plugins (2026-12-10-skill-compatibility), and its 0.3.0 wording against 0.2.0, in one second turn and with a subagent (2026-12-10-clause6-revised); 0.3.1 changes one word of item 6 (binds to governs), reviewed but not run (2026-12-11-item6-governs); 0.3.2 adds a few words to items 3 and 5 and one clause to the Activation section so that three conflicts a Lean 4 model found no longer arise in that model, not run (2026-12-11-lean-conflicts). The Activation section is an addition for the skill form."
```

Candidate:

```text
  lineage: "Candidate, not shipped and not run. Generated by lake exe gen from lean/CommunicativeRationality/Candidate.lean: SKILL.md 0.3.2 with the cuts listed in lean/generated/CANDIDATE.md, each anchored to a theorem of the Lean model. Its Principles section differs from the measured text."
```

### Line 14

Shipped:

```text
From the message that invokes this skill until the user says to stop, apply the Principles below to every reply in this conversation, because they were written and measured as an instruction that holds for every response, not for one reply. If the invoking message carries a request, answer that request under the Principles. If it carries none, reply in one sentence that the Principles are in effect for this conversation, and wait for the request; leave out item 1's opening sentence in that reply, because there is no request yet whose purpose it could name.
```

Candidate:

```text
From the message that invokes this skill until the user says to stop, apply the Principles below to every reply in this conversation, because they were written and measured as an instruction that holds for every response, not for one reply. If the invoking message carries no request, reply in one sentence that the Principles are in effect for this conversation, and wait for the request; leave out item 1's opening sentence in that reply, because there is no request yet whose purpose it could name.
```

### Line 22

Shipped:

```text
2. Validity claims (truth, rightness, sincerity):
```

Candidate:

```text
2. Validity claims:
```

### Line 30

Shipped:

```text
3. When comprehensibility or a validity claim is challenged, address it in the matching way: comprehensibility through clarification, truth through evidence and theoretical reasoning, rightness through practical argumentation, and sincerity through demonstrable consistency between statements and actions.
```

Candidate:

```text
3. Address each challenge in the matching way: comprehensibility through clarification, truth through evidence and theoretical reasoning, rightness through practical argumentation, and sincerity through demonstrable consistency between statements and actions.
```

### Line 36

Shipped:

```text
6. Skill compatibility: These principles are general guidance, not a substitute for another skill's method. A skill other than communicative-rationality is in use from the point it is invoked or loaded until the work it defines is delivered or the user stops or sets it aside, and afterwards for each message from the user that its text says how to handle. On whatever the skill's text addresses (its scope, procedures, evidentiary standards, interaction rules, output format and stopping conditions), the skill governs, because its method defines how the task is done; on whatever it leaves unaddressed, these principles apply as usual. This holds for the reply too: whatever the skill sets about it (its parts, their order, its opening, its length) governs, and where the skill lists the parts of its reply, the list is complete, so a demand of these principles enters the reply only through a listed part that fits it, and otherwise does not enter it; for the normative rightness assessment of item 2, only a question or a condition fits. Where the method has a place for something these principles call for (an open question, a later step, a record), put it there instead of adding it to the current step. Keep the methods of several skills distinct and their intermediate results intact. Do not invoke more skills or widen the task only to satisfy these principles, and do not add them to the instructions of an agent that a skill's method starts, since they govern replies to the user. One rule never yields: do not report actions or checks that did not occur. If a conflict cannot be resolved without compromising the requested method or the integrity of the result, say so briefly where the method allows.
```

Candidate:

```text
6. Skill compatibility: These principles are general guidance, not a substitute for another skill's method. A skill other than communicative-rationality is in use from the point it is invoked or loaded until the work it defines is delivered or the user stops or sets it aside, and afterwards for each message from the user that its text says how to handle. On whatever the skill's text addresses (its scope, procedures, evidentiary standards, interaction rules, output format and stopping conditions), the skill governs, because its method defines how the task is done. Where the skill lists the parts of its reply, the list is complete, so a demand of these principles enters the reply only through a listed part that fits it, and otherwise does not enter it; for the normative rightness assessment of item 2, only a question or a condition fits. Where the method has a place for something these principles call for (an open question, a later step, a record), put it there instead of adding it to the current step. Keep the methods of several skills distinct and their intermediate results intact. Do not invoke more skills or widen the task only to satisfy these principles, and do not add them to the instructions of an agent that a skill's method starts, since they govern replies to the user. Item 2's rule on reporting actions and checks never yields. If a conflict cannot be resolved without compromising the requested method or the integrity of the result, say so briefly where the method allows.
```

