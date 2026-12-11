# Review of the proposed item 6 (Skill compatibility) against dia-regula

The yardstick is dia-regula's Rules, Structure and By-kind items. File line numbers refer to `item6-draft-v2.txt`, where the old text is line 1 of `item6-old.txt`. The proposal has not been run, so every change of meaning listed in section 3 is unmeasured. I did not open `references/evidence.md`, because nothing here claims to be measured.

## 1. Breaches in the proposed text (most severe first)

**1. Rule 1: limits on case 2 sit in a different paragraph from the case they gate.** This breach was introduced by the proposal.
- Line 4 reads "these principles apply as usual, within two limits:".
- Line 9 is a separate paragraph after the list. It holds two more limits on what "apply as usual" licenses: "Do not invoke more skills or widen the task only to satisfy these principles, and do not add them to the instructions of an agent that a skill's method starts".
- The old text kept all of these in one paragraph, so this was not a breach before.
- "within two limits" also counts the limits as two, which tells the model the list is closed while a third and a fourth stand elsewhere. Section 4 covers the ambiguity this creates.
- Line 9 has to repeat "While a skill is in use" because the split cut it off from the lead's condition. That repetition is the symptom.

**2. Structure, cases item: case 3 is not a case of the sort the lead promises, and it overlaps cases 1 and 2.** Introduced.
- The lead (line 1) says "the cases below set whether the skill or these principles govern a matter". Cases 1 and 2 split matters into addressed and unaddressed, which already covers every matter.
- Case 3 (line 7), "A conflict that cannot be resolved without compromising the method of a skill in use or the integrity of the result: say so briefly where that method allows", is a fallback. It does not say who governs.
- A conflict also arises inside case 1 or case 2, so one input falls under two sub-items. The item asks for one sub-item per case, so that a reader sees every case, and that does not hold here.

**3. Structure: sub-item 2a contradicts the case it sits under.** Introduced.
- Line 5 ("In the reply, whatever the skill sets about it (its parts, their order, its opening, its length) governs") sits under "What the skill's text leaves unaddressed".
- Anything the skill sets is, by case 1, addressed. So "whatever the skill sets … governs" restates case 1 inside case 2.
- Only the completeness clause ("where the skill lists the parts of its reply, the list is complete, so a demand of these principles enters the reply only through a listed part …") is a real limit on case 2. The item asks that each sub-item be one whole expression for its own case, and this one is not.

**4. Structure: an exception to one case is written in the lead.** Introduced; I am not sure about this one.
- Line 1: "one rule never yields to a skill: do not report actions or checks that did not occur."
- This only bites on case 1 ("the skill governs"). The Structure item says "an exception to a case stands under that case." It could instead be read as a limit shared by all cases, which the item puts in the lead, so this is arguable.
- Joining it to the lead with a semicolon also adds a second rule to the sentence that introduces the cases.

**5. Structure: an exception inside an exception, still chained in one sentence.** Carried over.
- Line 5: "the list is complete, so a demand of these principles enters the reply only through a listed part that fits it, and otherwise does not enter it; for the normative rightness assessment of item 2, only a question or a condition fits."
- That is three nested levels (list complete, then the only path in, then the item-2 exception) chained with "so … otherwise …; for …". This is the "except/unless" chain the Structure item asks to split. It now sits at the third nesting level.

**6. Rule 3: rules without a reason.** Carried over.
- "keep the methods of several skills distinct and their intermediate results intact" (line 9) has no reason.
- "one rule never yields to a skill" (line 1) has no reason.
- The "Do not invoke more skills or widen the task" clause has only the implicit "only to satisfy".

**7. Rule 4: one thing, several phrasings.** Mostly carried over and partly fixed.
- The method is named "the skill's method" (lines 1 and 6), "the method of a skill in use" (line 7), "that method" (line 7) and "a skill's method" (line 9).
- These are all built on one head noun, so the risk is small. It is still not one fixed name.

## 2. Old-text breaches: what the proposal fixed and what it left

**Fixed: Rule 4, two names for one thing.**
- The old text used "a demand of these principles" in the reply sentence and "something these principles call for" in the placement sentence. The new text uses "a demand" in both.
- The old text used "binds" for the reply and "governs" for matters. The new text uses "governs" in both.
- The old "the requested method" next to "the method" and "its method" is replaced. The new text still has the variants listed in finding 1.7.

**Partly fixed: Structure, cases item.**
- The old single paragraph chained addressed, unaddressed, reply list, placement, never-yields and conflict through ";", "This holds for the reply too", "so … otherwise …" and "If …".
- The new sub-items expose addressed and unaddressed. Finding 1.5 remains, and findings 1.2 and 1.3 are new.

**Fixed: ambiguous referent.**
- The old "Where the method has a place" did not say which method. The new text says "the skill's method".

**Left unfixed:** findings 1.5, 1.6 and 1.7.

## 3. Changes of meaning (all unmeasured)

**a. The placement sentence moved from a general rule to a limit nested under "unaddressed".**
- Old: "Where the method has a place for something these principles call for (…), put it there instead of adding it to the current step." This was unconditional.
- New: line 6, nested under "What the skill's text leaves unaddressed".
- The 2026-12-10 record names this sentence as the likely cause of the drop in labour-law notes. That is the measured effect most at risk here.
- On Q and Q2, suppose the model files the break-rule fact as a matter the skill addresses, because dia-quaestio gives no recommendation while probing. Then case 1 suppresses the note and nothing changes.
- Suppose instead it files the fact as addressed but reads the skill as having nothing to say about it. Then the placement rule is now two levels deep under a case that seems not to apply, and the model loses the push to defer the note to a later step.
- I cannot tell from the text which way a model will go.

**b. The parenthetical now attaches to "a place" without ambiguity.**
- Old: "a place for something these principles call for (an open question, a later step, a record)". The parenthetical directly followed "call for", so it could be read as examples of what the principles call for. "a later step" suggests places, so places was probably the intended reading. I am unsure.
- New: "has a place (an open question, a later step, a record) for a demand".
- The clause6-revised record flagged, as a fault of the rejected proposal, that it "listed 'an open question' and 'a condition' as places for the principles' demands, the forms those notes took". The new grammar now lists "an open question" as a place, unambiguously.
- "instead of adding it to the current step" still excludes the current reply. Even so, on Q and Q2 a model could put the labour-law fact into its one ask as an "open question". The reply limit's "only a question or a condition fits" for item 2 makes that path easier still.

**c. The reason now covers more.**
- Old: "the skill governs, because its method defines how the task is done". The reason was attached to the addressed case only.
- New: "the cases below set whether the skill or these principles govern a matter, because the skill's method defines how the task is done". The reason now justifies the whole case set, including "these principles apply as usual" and the conflict fallback.
- Under Rule 3 this is a change of meaning. A model may generalise skill precedence into unaddressed matters and defer more than before. On E and Q that would push replies shorter and with fewer additions, which is probably harmless on these probes. On P (prototypes), it might suppress disclosures that the old text left to the principles.

**d. The reply rule's frame changed.**
- Old: "This holds for the reply too: whatever the skill sets about it … binds". This applied both halves (addressed goes to the skill, unaddressed goes to the principles) to the reply.
- New: the rule is a limit inside the unaddressed case (finding 1.3).
- The working clause (list complete, then entry only through a fitting part) is unchanged in wording. I expect the same behaviour on the E and P purpose sentence and on the Q mode line. The framing is new, though, and the contradiction in 1.3 could make a model treat reply aspects as unaddressed by default.

**e. "Never yields" was narrowed and moved.**
- Old: "One rule never yields: do not report …". It had no object and came near the end.
- New: "one rule never yields to a skill". It is in the lead and, through the semicolon, possibly scoped by "While a skill is in use".
- It no longer reads as overriding the conflict fallback or anything other than a skill.
- Behaviour on the probes is unlikely to change, since item 2 (Sincerity) applies anyway. None of the measured runs showed false verification.

**f. The conflict fallback's scope widened.**
- Old: "compromising the requested method … where the method allows".
- New: "compromising the method of a skill in use … where that method allows".
- It now covers skills that no one requested: a skill loaded by another skill, an auto-loaded skill, and the post-delivery phase ("afterwards for each message …"). No probe tests any of these.

**g. A new condition on the trailing rules.**
- Old: "Keep the methods of several skills distinct and their intermediate results intact." This was unconditional.
- New: "While a skill is in use, keep …".
- This narrows the rule. Once one skill's work is delivered, its intermediate results are covered only while another skill is in use. No probe tests it.
- The following sentence ("Do not invoke more skills … do not add them to the instructions of an agent …") has no condition of its own. Whether it inherits "While a skill is in use" depends on reading (section 4).
- For the subagent case (S) I see no change. The README subagent is not started by a skill's method, and communicative-rationality is excluded from "a skill".

**h. A matter-level condition was made explicit.**
- The old "On whatever the skill's text addresses" relied on "the skill" referring back to the in-use skill. The new text says "While a skill is in use".
- This is probably equivalent. I note it because it is a condition now stated where it was implied.

## 4. New ambiguities in the proposed text

- **"within two limits" against line 9.** Are the trailing "Do not invoke … widen … add them to the instructions" also limits on case 2, or separate rules? The count says the list is closed.
- **Does line 9's second sentence inherit "While a skill is in use"?** The condition is written on the first sentence only.
- **Case 3 overlaps cases 1 and 2.** When a conflict arises on an addressed matter, it is unclear whether case 1 ("the skill governs") or case 3 ("say so briefly") applies first.
- **"that method" in case 3 has an unclear referent.** It is unclear which method it means when the compromise is to "the integrity of the result" rather than to a method, or when several skills are in use.
- **The lead's semicolon makes the scope of "one rule never yields to a skill" unclear.** It may or may not fall under "While a skill is in use".
- **Markdown placement (format concern, unsure).** Line 9 is a paragraph at column 0 after the sub-list. In the full instruction file it would follow item 6 unindented. A model could read it as a closing paragraph of the whole text rather than as part of item 6. Item 2's sub-bullets at column 0 are a precedent for the sub-list, but not for a trailing paragraph after it.

**Overall:** the proposal fixes two Rule 4 naming breaches and part of the Structure breach. It adds a Rule 1 split (the limits on case 2 now sit in two paragraphs), an incoherent sub-item 2a, and an overlapping case 3. It also changes meaning on the sentence the eval names as the likely cause of the labour-law drop, both its nesting and its parenthetical. By the owner's rule this needs a new eval at least on Q and Q2 before it replaces the measured wording.
