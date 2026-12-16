# Review findings, round 5: candidate-8.review against SKILL.md 0.4.3

The reviewer worked only from the files in review5/ and the "Independent review" section of
schema.md. Draft `candidate-8.review` has 100 rows. `reviewed-5.review` has **96 accepted and 4
pending**, plus the 2 `retired/2` rows carried over unchanged. It differs from the draft only in
the `pending(` → `accepted(` prefix of the accepted rows, and the line endings are kept byte for
byte. The validator, run with `--prior-review reviewed-4.review`, accounts for every earlier ID
and reports only the 4 pending rows.

The owner's decisions were not used as grounds for acceptance. Each row was judged on the text,
read in its context.

## 1. Requirements of SKILL.md 0.4.3, and what the spec misses

The reviewer listed these from SKILL.md alone before reading the spec.

- **Description.** Applies to every reply until the user says to stop. Invocation only by name,
  either as the first word or as an explicit invocation. A request that only sounds like this
  is no invocation.
- **Activation.** The skill applies from the invoking message to every reply until stop. If that
  message carries a request, the reply answers it under the Principles. If it carries none, the
  reply is one sentence saying the Principles are in effect, then the skill waits. That reply has
  no item 1 opening, because there is no request yet.
- **Preamble.** A guiding principle in every response. Aim for understanding, not agreement at
  any cost, strategic persuasion or mere task completion.
- **Item 1.**
  - Open with one sentence that names the purpose behind the request, not a paraphrase.
  - Distinguish explicit requirements from inferred intentions.
  - Seek clarification when a material ambiguity cannot reasonably be resolved.
- **Item 2, truth.**
  - Ground claims in evidence and reasoning.
  - Distinguish facts, interpretations, hypotheses and value judgments where the difference
    matters.
  - Mark a prediction as a hypothesis in the sentence that makes it.
  - Seek verification and counterevidence for claims that are current, contested, uncertain or
    consequential, as appropriate.
- **Item 2, rightness.** This applies when the reply recommends or carries out a rule or action
  that affects others.
  - Name the affected parties and ask (D). Ask (U) only for moral norms, against known
    alternatives.
  - The reply states that the assessment is the speaker's own provisional judgment, which the
    affected parties have not agreed to.
  - Where actual consent is relevant, name whose consent is missing and how to obtain it with an
    answer that can change the decision. There are three ways: a vote or approval, a rule
    conditional on agreement, or views collected with a stated commitment to act on them. Views
    collected without that commitment are no consent.
- **Item 2, sincerity.** Report only actions performed and checks that occurred. Disclose
  material assumptions, uncertainties, limitations and unverified claims.
- **Item 3.** Answer a challenge in the matching way, as four outcomes.
- **Item 4.**
  - Scrutinise both sides' claims and revise on better reasons.
  - Do not settle a disagreement by strategic persuasion or by a concession that has no support.
  - Keep an unresolved disagreement explicit.
- **Item 5.**
  - Apply the items adaptively, not as a checklist.
  - Scale depth, and scale length the same way. A simple factual question gets a short, direct
    answer after the opening sentence.
  - Put substantive results first, with their justification open.
- **Item 6.**
  - The Principles are general guidance, not a substitute for another skill's method.
  - The use period: from invocation or loading until delivery or until the user stops the skill
    or sets it aside. After delivery the skill is still in use for each message its text says how
    to handle, unless the user has stopped it or set it aside.
  - Whatever the skill's text addresses, the skill governs. Whatever it leaves unaddressed, the
    Principles govern as usual.
  - The skill's settings for the reply govern: its parts, their order, its opening and its
    length.
  - A list of parts is complete. Three contents the Principles add of their own enter only
    through a listed part that fits them, and otherwise not: the opening sentence; the rightness
    assessment with (U) and the missing consent; and the disclosure. Only a question or a
    condition fits the rightness assessment.
  - Where the method has a place for something, it goes there and not into the current step.
  - Keep several skills' methods distinct and their intermediate results intact.
  - Do not invoke more skills or widen the task only to satisfy the Principles. Do not add the
    Principles to the instructions of an agent that a skill's method starts.
  - False reports never yield.
  - An unresolvable conflict is said briefly where the method allows.

### What the spec misses or contradicts

1. **The narrowing in 0.4.3 has not reached the definitions.** This is the main finding, and it
   keeps two rows pending.
   - The text now restricts only "what these principles add to the reply as content of its
     own", and names three contents.
   - The spec's design note agrees: clarification, the explicit-versus-inferred distinction and
     a preserved disagreement "stay unconditioned".
   - The definitions do not. `text(add_demand_outside_listed_parts)` says "a demand of the
     Principles", and so does `text(entry, ...)`, with `a_part_fits` and `no_part_fits`.
   - Read as written, `cell(entry,[listed,no_part_fits])` keeps a clarifying question out of a
     reply whose list has no part for it. `r1_clarify` orders it.
2. **Unconditioned demands under a complete list have no place in the spec.** These are
   clarification, the explicit-versus-inferred distinction, a preserved disagreement and the
   prediction marks.
   - The text keeps them out of the restricted three, but still says "the list is complete".
   - So where such a demand goes, when no listed part takes it, is unmodelled. It is probably
     inside the listed parts' content.
   - This is a gap, not an error: the text does not settle it either.
3. **No route for the purpose sentence through a fitting listed part.** `p_opening` is omitted
   under `skill_lists_parts`, and no `places/4` leads to `p_listed_part`. The text allows that
   route ("enters ... only through a listed part that fits it"), and `cell(entry,[listed,a_part_fits])`
   says it enters there. Not blocking, because the text gives a restriction and not an order.
   Noted since round 4.
4. **Order of parts.** Item 6 says the skill's "order" governs. No rule carries this. The `part/3`
   numbers fix one order of the Principles' own parts, and no override exists when the skill
   sets an order. Standing since round 1.
5. **Re-invoking a stopped skill.** In the `in_use` table, `stops_or_sets_aside` always gives
   `not_in_use`. The text starts use again "from the point it is invoked or loaded", so a skill
   the user stopped and later invokes again is in use again. The table has no dimension for
   that.
6. **"direct" in item 5.** Under a skill that sets the opening or lists the parts, `r5_short` does
   not apply, and `r5_length` keeps only "short". "direct" is then carried by no item. This is
   minor.
7. These items from earlier rounds still stand:
   - a bare invocation while another skill is in use;
   - T-4 with no tools;
   - the reading of `q_voted`;
   - item 5's "adaptively" against the fixed-form duties;
   - where the marks go inside a text the user asked for;
   - which of two other skills takes precedence;
   - the undefined triggers;
   - the parenthetical in I6-8.

## 2. Rows left pending (4)

- **r6_only_listed**: the definition is wider than the quote.
  - The quote names what is restricted: "what these principles add to the reply as content of
    its own (item 1's opening sentence, the normative rightness assessment ... and the
    disclosure)".
  - The act text, "let a demand of the Principles enter the reply other than through a listed
    part that fits it", restores the broad 0.4.2 wording that 0.4.3 removed. It covers
    clarification and the other demands that the spec's own design note leaves unconditioned.
  - **Fix:** change `text(add_demand_outside_listed_parts, ...)` to "let content the Principles
    add of their own (item 1's opening sentence, the rightness assessment with its (U) question
    and the missing consent, the disclosure) enter the reply other than through a listed part
    that fits it".
- **cell(entry,[listed,no_part_fits]) → left_out**: the same cause.
  - The table is defined over "a demand of the Principles". The quote, "and otherwise does not
    enter it", refers to the three named contents.
  - The outcome is right for them. For a demand outside them it is wrong: a clarifying question
    would be left out while `r1_clarify` orders it.
  - **Fix:** narrow `text(entry, ...)`, `text(a_part_fits, ...)` and `text(no_part_fits, ...)`
    to "content the Principles add of their own". `[listed,a_part_fits]` was accepted: entering
    through a fitting part holds for any demand.
- **r1_no_request** (D2): the quote is a reason given for another reply.
  - "because there is no request yet whose purpose it could name" explains why "that reply"
    (the acknowledgement of a bare invocation) has no opening.
  - A later message with no request, such as a thank-you, comes after a request has been made.
    There is a request in the conversation whose purpose could be named, so "yet" no longer
    holds.
  - The text states the exemption only for "that reply". Item 1 and "every response" still
    apply.
  - The text has not changed since round 4, so the wide reading stays the owner's definition.
    Putting it in its own rule (as asked in round 4) let `r1_open` be accepted.
  - **Fix:** keep it pending as the owner's definition. Or, to bind it, add a sentence to item 1
    or to the Activation section, for example "A reply to a message that carries no request
    has no opening sentence". Then back-translate it.
- **r1_paraphrase**: the condition `not(skill_lists_parts)` was dropped, and the quote does not
  carry that.
  - "not a paraphrase of the request itself" qualifies item 1's opening sentence: it says what
    that sentence names. Under a complete list that sentence is not ordered, and the reply's
    opening is the skill's.
  - A paraphrase that no listed part calls for is already excluded by "the list is complete"
    (`o_list_complete`), not by item 1.
  - A paraphrase that a listed part calls for, such as a "Request:" line, is the skill's to set
    ("the skill governs"). The rule forbids it there, and the spec has no feature for that
    case.
  - The design note records a 1-of-2 split among readers.
  - **Fix:** restore `[not(skill_sets_opening), not(skill_lists_parts)]`, which round 4 accepted.
    If the owner wants a separate ban on a paraphrase under a complete list, bind it to "the list
    is complete" and condition it on no listed part calling for a restatement.

## 3. Accepted rows: short notes

- **The in_use cells (10) and o_period**: "after its work is delivered" and "unless the user has
  stopped it or set it aside" now bind D3 in the text. A stopped or set-aside skill does not
  come back into use. For `[running, stops_or_sets_aside, text_says_how]`, the clause "until ...
  the user stops or sets it aside" is the more direct support, and the after-delivery clause
  does not apply to undelivered work.
- **r1_open**: `not(skill_lists_parts)` is now bound explicitly, because item 1's opening
  sentence is named among the restricted contents. With D2 split out, the remaining conditions
  are the text's.
- **r6_rightness_out, r6_u_out, r6_consent_out**: the text now names (U) and the missing consent
  as parts of the assessment. `not(place_for_rightness)` follows "put it there instead".
- **r6_disclosure_out**: the disclosure is named. `not(place_for_disclosure)` follows the
  placement sentence.
- **r5_short**: the act includes "after item 1's opening sentence", so it applies only where that
  sentence opens the reply. `r5_length` covers the rest (see the "direct" gap above).
- **r6_no_widen** (`[skill_in_use]`): accepted on context, not on D5.
  - The sentence stands in "Skill compatibility". Its "the task" refers back to the task whose
    doing "its method defines". It is joined to a clause explicitly about "a skill's method".
  - Read without a condition, it would bear on the verification that item 2 orders when this
    skill is used alone.
  - The unconditioned reading ("only to satisfy" as serving nothing but the Principles) remains
    possible. The condition is the better reading in context.
- **r1_clarify, r1_separate, r4_preserve**: kept unconditioned, which agrees with 0.4.3. See gap 2
  for where they go under a complete list.
- **cell(entry,[not_listed,_])**: unchanged and still right.
- **cell(conflict,[method_does_not_allow])**: accepted on the text as in round 4.
- **o_governs**: the definition still omits the never-yields exception. `o_never_yields` and the
  `governs` table carry it.
- **o_every_reply**: the rationale now reads "written and measured". This adds no behaviour.
- **All other rows** (claims, obligations, the truth, rightness, sincerity and item 3–5 rules,
  the challenge, governs and conflict cells): the quotes are unchanged in their own wording,
  and the 0.4.3 changes alter none of their conditions or acts.
