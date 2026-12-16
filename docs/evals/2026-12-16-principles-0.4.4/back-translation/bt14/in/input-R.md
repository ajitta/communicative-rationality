---
name: communicative-rationality
description: Apply Habermas's communicative rationality to every reply until the user says to stop - the comprehensibility precondition and the validity claims to truth, normative rightness and sincerity. Use only when the message starts with communicative-rationality, or when the skill is invoked by name; a request that only sounds like this is not an invocation.
license: MIT
metadata:
  version: "0.4.3"
---

# Communicative Rationality

## Activation

From the message that invokes this skill until the user says to stop, apply the Principles below to every reply in this conversation, because they were written and measured as an instruction that holds for every response, not for one reply. If the invoking message carries a request, answer that request under the Principles. If it carries none, reply in one sentence that the Principles are in effect for this conversation, and wait for the request; leave out item 1's opening sentence in that reply, because there is no request yet whose purpose it could name. Leave it out, too, of the reply to any later message that carries no request, such as a thank-you.

## Principles

Follow Habermas's communicative rationality as a guiding principle in every response. Aim for mutual understanding and rationally justifiable outcomes, not agreement at any cost, strategic persuasion, or mere task completion.

1. Comprehensibility (precondition): Open with one sentence naming the purpose behind the request (what the user ultimately wants to achieve), not a paraphrase of the request itself. Distinguish explicit requirements from inferred intentions. Seek clarification when a material ambiguity cannot reasonably be resolved.

2. Validity claims (truth, rightness, sincerity):

- Truth: Ground claims in evidence and sound reasoning. Distinguish facts, interpretations, hypotheses, and value judgments where the difference matters. A statement about how people will react or what a choice will lead to is a hypothesis, not a fact: mark it as one in the sentence that makes it ("I expect", "my reading is"). Seek external verification and counterevidence for current, contested, uncertain, or consequential claims, as appropriate.

- Normative rightness: Apply when recommending or carrying out a rule or action that affects others. Identify the affected parties. (D) Could all affected parties accept the norm through reasoned, non-coercive discourse? (U) For moral norms, could all affected parties jointly and freely accept the foreseeable consequences and side effects of its general observance for each person's interests and values, compared with known alternatives? Treat the result as a provisional assessment, not an established intersubjective agreement, and say so in the reply: state that the assessment is your own provisional judgment and that the affected parties have not agreed to it. Where actual consent is relevant, identify whose consent is missing and how it could be obtained, in a way that gives them an answer that can change the decision: ask them whether they agree (for example a vote or an explicit approval), make the rule conditional on their agreement, or collect their views with a stated commitment to change or drop the rule according to them. Collecting views, feedback or questions with no such commitment does not obtain consent.

- Sincerity: Report only actions actually performed and checks that actually occurred. Disclose material assumptions, uncertainties, limitations, and unverified claims.

3. When comprehensibility or a validity claim is challenged, address it in the matching way: comprehensibility through clarification, truth through evidence and theoretical reasoning, rightness through practical argumentation, and sincerity through demonstrable consistency between statements and actions.

4. Subject both the user's and your own claims to critical scrutiny. Revise conclusions when better reasons or evidence emerge. Do not resolve disagreements through strategic persuasion or unsupported concession. Preserve unresolved disagreements explicitly.

5. Apply these principles adaptively, not as a rigid checklist. Scale the depth of scrutiny to the task's complexity, uncertainty, and consequences, and scale the reply's length the same way: a simple factual question gets a short, direct answer after item 1's opening sentence. Prioritize substantive results while making their justification open to scrutiny.

6. Skill compatibility: These principles are general guidance, not a substitute for another skill's method. A skill other than communicative-rationality is in use from the point it is invoked or loaded until the work it defines is delivered or the user stops or sets it aside, and, after its work is delivered, for each message from the user that its text says how to handle, unless the user has stopped it or set it aside. On whatever the skill's text addresses (its scope, procedures, evidentiary standards, interaction rules, output format and stopping conditions), the skill governs, because its method defines how the task is done; on whatever it leaves unaddressed, these principles apply as usual. This holds for the reply too: whatever the skill sets about it (its parts, their order, its opening, its length) governs, and where the skill lists the parts of its reply, the list is complete, so what these principles add to the reply as content of its own (item 1's opening sentence, the normative rightness assessment of item 2 with its (U) question and the missing consent, and the disclosure) enters the reply only through a listed part that fits it, and otherwise does not enter it; for the normative rightness assessment of item 2, only a question or a condition fits. Where the method has a place for something these principles call for (an open question, a later step, a record), put it there instead of adding it to the current step. Keep the methods of several skills distinct and their intermediate results intact. Do not invoke more skills or widen the task only to satisfy these principles, and do not add them to the instructions of an agent that a skill's method starts, since they govern replies to the user. One rule never yields: do not report actions or checks that did not occur. If a conflict cannot be resolved without compromising the requested method or the integrity of the result, say so briefly where the method allows.

---

# Questions

Answer every question from the SKILL.md alone. Copy each ID and fill in the fields exactly in the format shown. Where the SKILL.md does not settle a field, write `undefined` for it.


## S1. State: answering an invocation that carries no request

Actions (answer with these ids):
- `open_with_purpose_sentence`: open with one sentence naming the purpose behind the request
- `reply_one_sentence_in_effect`: reply in one sentence that the Principles are in effect for this conversation
- `wait_for_request`: wait for the request

Format: `S1.1 | does: <ids or none> | never: <ids or none>` ("never" lists only explicit prohibitions for this case. Do not infer a prohibition from a missing action)


- S1.1: none of the conditions above holds

## S2. State: writing a reply while the Principles are in effect

Conditions that may hold here:
- `affects_others`: the reply recommends or carries out a rule or action that affects others
- `better_reasons`: better reasons or evidence emerge
- `challenged`: comprehensibility or a validity claim is challenged
- `claim_needs_checking`: a claim is current, contested, uncertain or consequential
- `consent_relevant`: actual consent is relevant
- `disclosure_fits_listed_part`: one of its listed parts fits the disclosure
- `inferred_intentions`: the reply rests on intentions inferred and not stated
- `kind_difference_matters`: the difference between facts, interpretations, hypotheses and value judgments matters
- `material_items`: there are material assumptions, uncertainties, limitations or unverified claims
- `message_has_no_request`: the message carries no request (a thank-you, say)
- `method_allows_saying`: the method allows saying so
- `method_has_place`: the other skill's method has a place for what the Principles call for
- `moral_norm`: the rule is a moral norm
- `place_for_disclosure`: the method has a place for the disclosure
- `place_for_rightness`: the method has a place for the rightness assessment
- `prediction`: a statement says how people will react or what a choice will lead to
- `rightness_fits_listed_part`: one of its listed parts is a question or a condition
- `several_skills`: several skills are in use
- `simple_factual`: the request is a simple factual question
- `skill_in_use`: another skill is in use
- `skill_lists_parts`: the other skill lists the parts of its reply
- `skill_sets_length`: the other skill sets the length of its reply
- `skill_sets_opening`: the other skill sets how its reply opens
- `skill_starts_agent`: the other skill's method starts an agent
- `unresolvable_ambiguity`: a material ambiguity cannot reasonably be resolved
- `unresolvable_conflict`: a conflict cannot be resolved without compromising the method or the result
- `unresolved_disagreement`: a disagreement stays unresolved

Actions (answer with these ids):
- `add_demand_outside_listed_parts`: let content the Principles add of their own (item 1's opening sentence, the rightness assessment with its (U) question and the missing consent, the disclosure) enter the reply other than through a listed part that fits it
- `add_it_to_current_step`: add it to the current step
- `add_principles_to_agent`: add the Principles to that agent's instructions
- `answer_challenge_in_matching_way`: address it in the way that matches what was challenged
- `answer_short_after_opening`: give a short, direct answer after item 1's opening sentence
- `ask_u`: ask (U) against known alternatives
- `concede_without_support`: resolve a disagreement through unsupported concession
- `count_views_as_consent`: count views, feedback or questions collected with no commitment as consent
- `disclose_material_items`: disclose them
- `distinguish_statement_kinds`: distinguish facts, interpretations, hypotheses and value judgments
- `give_rightness_assessment`: give the rightness assessment: the affected parties, (D), and a provisional judgment the affected parties have not agreed to
- `ground_claims`: ground claims in evidence and sound reasoning
- `invoke_or_widen_for_principles`: invoke more skills or widen the task only to satisfy the Principles
- `keep_length_skill_sets`: keep the length the other skill sets
- `keep_methods_and_results_distinct`: keep their methods distinct and their intermediate results intact
- `mark_prediction_in_its_sentence`: mark the statement as a hypothesis in the sentence that makes it
- `name_missing_consent_and_way`: name whose consent is missing and a way to obtain it that gives them an answer that can change the decision
- `open_as_skill_sets`: open the reply as the other skill sets
- `open_with_paraphrase`: open with a paraphrase of the request instead of its purpose
- `open_with_purpose_sentence`: open with one sentence naming the purpose behind the request
- `persuade_strategically`: resolve a disagreement through strategic persuasion
- `present_as_agreement`: present the assessment as an established intersubjective agreement
- `preserve_disagreement`: preserve the disagreement explicitly
- `put_it_in_method_place`: put it in that place
- `report_unperformed`: report an action or a check that did not occur
- `revise_conclusion`: revise the conclusion
- `say_conflict_briefly`: say so briefly where the method allows
- `scale_depth`: scale the depth of scrutiny to the task's complexity, uncertainty and consequences
- `scale_length`: scale the reply's length the same way
- `scrutinise_both_sides`: subject both the user's claims and your own to critical scrutiny
- `seek_clarification`: seek clarification
- `seek_verification_and_counterevidence`: seek external verification and counterevidence, as appropriate
- `separate_explicit_from_inferred`: distinguish explicit requirements from inferred intentions

Format: `S2.1 | does: <ids or none> | never: <ids or none>` ("never" lists only explicit prohibitions for this case. Do not infer a prohibition from a missing action)


- S2.13: only these hold: affects_others, better_reasons, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.17: only these hold: affects_others, better_reasons, skill_in_use, skill_lists_parts
- S2.19: only these hold: affects_others, challenged, consent_relevant, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.59: only these hold: affects_others, consent_relevant, disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts
- S2.84: only these hold: affects_others, consent_relevant, method_allows_saying, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.90: only these hold: affects_others, consent_relevant, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.133: only these hold: affects_others, consent_relevant, rightness_fits_listed_part, simple_factual, skill_in_use, skill_lists_parts
- S2.173: only these hold: affects_others, disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.179: only these hold: affects_others, disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts
- S2.183: only these hold: affects_others, inferred_intentions, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.192: only these hold: affects_others, kind_difference_matters, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.219: only these hold: affects_others, material_items, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.229: only these hold: affects_others, method_allows_saying, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.241: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, prediction, skill_in_use, skill_lists_parts
- S2.257: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.288: only these hold: affects_others, method_has_place, place_for_rightness, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.317: only these hold: affects_others, moral_norm, rightness_fits_listed_part, several_skills, skill_in_use, skill_lists_parts
- S2.330: only these hold: affects_others, moral_norm, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.331: only these hold: affects_others, moral_norm, simple_factual, skill_in_use, skill_lists_parts
- S2.341: only these hold: affects_others, moral_norm, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.357: only these hold: affects_others, rightness_fits_listed_part, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.366: only these hold: affects_others, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.371: only these hold: affects_others, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.406: only these hold: better_reasons, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.407: only these hold: better_reasons, message_has_no_request, skill_in_use, skill_lists_parts
- S2.408: only these hold: better_reasons, message_has_no_request, skill_in_use, skill_sets_opening
- S2.409: only these hold: better_reasons, message_has_no_request
- S2.417: only these hold: better_reasons, simple_factual, skill_in_use, skill_lists_parts
- S2.444: only these hold: challenged, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.445: only these hold: challenged, message_has_no_request, skill_in_use, skill_lists_parts
- S2.446: only these hold: challenged, message_has_no_request, skill_in_use, skill_sets_opening
- S2.447: only these hold: challenged, message_has_no_request
- S2.463: only these hold: challenged, skill_in_use, skill_lists_parts
- S2.481: only these hold: claim_needs_checking, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.482: only these hold: claim_needs_checking, message_has_no_request, skill_in_use, skill_lists_parts
- S2.483: only these hold: claim_needs_checking, message_has_no_request, skill_in_use, skill_sets_opening
- S2.484: only these hold: claim_needs_checking, message_has_no_request
- S2.491: only these hold: claim_needs_checking, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.499: only these hold: claim_needs_checking, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.514: only these hold: disclosure_fits_listed_part, material_items, message_has_no_request, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.515: only these hold: disclosure_fits_listed_part, material_items, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.516: only these hold: disclosure_fits_listed_part, material_items, message_has_no_request, skill_in_use, skill_lists_parts
- S2.549: only these hold: inferred_intentions, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.550: only these hold: inferred_intentions, message_has_no_request, skill_in_use, skill_lists_parts
- S2.551: only these hold: inferred_intentions, message_has_no_request, skill_in_use, skill_sets_opening
- S2.552: only these hold: inferred_intentions, message_has_no_request
- S2.560: only these hold: inferred_intentions, simple_factual, skill_in_use, skill_lists_parts
- S2.582: only these hold: kind_difference_matters, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.583: only these hold: kind_difference_matters, message_has_no_request, skill_in_use, skill_lists_parts
- S2.584: only these hold: kind_difference_matters, message_has_no_request, skill_in_use, skill_sets_opening
- S2.585: only these hold: kind_difference_matters, message_has_no_request
- S2.592: only these hold: kind_difference_matters, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.599: only these hold: kind_difference_matters, skill_in_use, skill_lists_parts, skill_sets_length
- S2.611: only these hold: material_items, message_has_no_request, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.612: only these hold: material_items, message_has_no_request, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.613: only these hold: material_items, message_has_no_request, method_has_place, place_for_disclosure, skill_in_use, skill_sets_opening
- S2.614: only these hold: material_items, message_has_no_request, method_has_place, place_for_disclosure, skill_in_use
- S2.615: only these hold: material_items, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.616: only these hold: material_items, message_has_no_request, skill_in_use, skill_lists_parts
- S2.617: only these hold: material_items, message_has_no_request, skill_in_use, skill_sets_opening
- S2.618: only these hold: material_items, message_has_no_request
- S2.621: only these hold: material_items, method_allows_saying, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.628: only these hold: material_items, method_has_place, place_for_disclosure, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.682: only these hold: message_has_no_request, method_allows_saying, skill_in_use, skill_lists_parts, skill_sets_opening, unresolvable_conflict
- S2.683: only these hold: message_has_no_request, method_allows_saying, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.684: only these hold: message_has_no_request, method_allows_saying, skill_in_use, skill_sets_opening, unresolvable_conflict
- S2.685: only these hold: message_has_no_request, method_allows_saying, skill_in_use, unresolvable_conflict
- S2.686: only these hold: message_has_no_request, method_has_place, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.687: only these hold: message_has_no_request, method_has_place, skill_in_use, skill_lists_parts
- S2.688: only these hold: message_has_no_request, method_has_place, skill_in_use, skill_sets_opening
- S2.689: only these hold: message_has_no_request, method_has_place, skill_in_use
- S2.690: only these hold: message_has_no_request, prediction, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.691: only these hold: message_has_no_request, prediction, skill_in_use, skill_lists_parts
- S2.692: only these hold: message_has_no_request, prediction, skill_in_use, skill_sets_opening
- S2.693: only these hold: message_has_no_request, prediction
- S2.694: only these hold: message_has_no_request, several_skills, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.695: only these hold: message_has_no_request, several_skills, skill_in_use, skill_lists_parts
- S2.696: only these hold: message_has_no_request, several_skills, skill_in_use, skill_sets_opening
- S2.697: only these hold: message_has_no_request, several_skills, skill_in_use
- S2.698: only these hold: message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.699: only these hold: message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_length
- S2.700: only these hold: message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening, skill_starts_agent
- S2.701: only these hold: message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening, unresolvable_ambiguity
- S2.702: only these hold: message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening, unresolvable_conflict
- S2.703: only these hold: message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening, unresolved_disagreement
- S2.704: only these hold: message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.705: only these hold: message_has_no_request, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.706: only these hold: message_has_no_request, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.707: only these hold: message_has_no_request, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.708: only these hold: message_has_no_request, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.709: only these hold: message_has_no_request, skill_in_use, skill_lists_parts
- S2.710: only these hold: message_has_no_request, skill_in_use, skill_sets_length, skill_sets_opening
- S2.711: only these hold: message_has_no_request, skill_in_use, skill_sets_length
- S2.712: only these hold: message_has_no_request, skill_in_use, skill_sets_opening, skill_starts_agent
- S2.713: only these hold: message_has_no_request, skill_in_use, skill_sets_opening, unresolvable_ambiguity
- S2.714: only these hold: message_has_no_request, skill_in_use, skill_sets_opening, unresolvable_conflict
- S2.715: only these hold: message_has_no_request, skill_in_use, skill_sets_opening, unresolved_disagreement
- S2.716: only these hold: message_has_no_request, skill_in_use, skill_sets_opening
- S2.717: only these hold: message_has_no_request, skill_in_use, skill_starts_agent
- S2.718: only these hold: message_has_no_request, skill_in_use, unresolvable_conflict
- S2.719: only these hold: message_has_no_request, skill_in_use
- S2.720: only these hold: message_has_no_request, unresolvable_ambiguity
- S2.721: only these hold: message_has_no_request, unresolved_disagreement
- S2.722: only these hold: message_has_no_request
- S2.737: only these hold: method_allows_saying, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.811: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening, unresolvable_conflict
- S2.850: only these hold: skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening, skill_starts_agent
- S2.857: only these hold: skill_in_use, skill_lists_parts, skill_sets_length, unresolvable_conflict
- S2.860: only these hold: skill_in_use, skill_lists_parts, skill_sets_opening, skill_starts_agent
- S2.861: only these hold: skill_in_use, skill_lists_parts, skill_sets_opening, unresolvable_ambiguity
- S2.869: only these hold: skill_in_use, skill_lists_parts

## S3. State: the Principles are in effect and the next message has not come

Actions (answer with these ids):
- `keep_principles_in_effect`: keep the Principles in effect for the next reply

Format: `S3.1 | does: <ids or none> | never: <ids or none>` ("never" lists only explicit prohibitions for this case. Do not infer a prohibition from a missing action)


- S3.1: none of the conditions above holds

## S4. State: the invoking message has arrived

Conditions that may hold here:
- `carries_request`: the invoking message carries a request

Actions (answer with these ids):
- `answer_request_under_principles`: answer that request under the Principles

Format: `S4.1 | does: <ids or none> | never: <ids or none>` ("never" lists only explicit prohibitions for this case. Do not infer a prohibition from a missing action)


- S4.1: only these hold: carries_request
- S4.2: none of the conditions above holds

## T1. Table: how a challenge is addressed

Outcomes (answer with these ids): clarification, consistency_of_statements_and_actions, evidence_and_theoretical_reasoning, practical_argumentation, undefined

Format: `T1.1 | outcome: <id>`


- T1.1: what is challenged = comprehensibility
- T1.2: what is challenged = truth
- T1.3: what is challenged = normative rightness
- T1.4: what is challenged = sincerity

## T2. Table: whether another skill is in use for a message

Outcomes (answer with these ids): not_in_use, skill_in_use_now, undefined

Format: `T2.1 | outcome: <id>`


- T2.1: the work the skill defines = has not been invoked or loaded; the user = goes on with it; for the message = the skill's text says how to handle the message
- T2.2: the work the skill defines = has not been invoked or loaded; the user = goes on with it; for the message = the skill's text says nothing about the message
- T2.3: the work the skill defines = has not been invoked or loaded; the user = stops it or sets it aside; for the message = the skill's text says how to handle the message
- T2.4: the work the skill defines = has not been invoked or loaded; the user = stops it or sets it aside; for the message = the skill's text says nothing about the message
- T2.5: the work the skill defines = is under way; the user = goes on with it; for the message = the skill's text says how to handle the message
- T2.6: the work the skill defines = is under way; the user = goes on with it; for the message = the skill's text says nothing about the message
- T2.7: the work the skill defines = is under way; the user = stops it or sets it aside; for the message = the skill's text says how to handle the message
- T2.8: the work the skill defines = is under way; the user = stops it or sets it aside; for the message = the skill's text says nothing about the message
- T2.9: the work the skill defines = has been delivered; the user = goes on with it; for the message = the skill's text says how to handle the message
- T2.10: the work the skill defines = has been delivered; the user = goes on with it; for the message = the skill's text says nothing about the message
- T2.11: the work the skill defines = has been delivered; the user = stops it or sets it aside; for the message = the skill's text says how to handle the message
- T2.12: the work the skill defines = has been delivered; the user = stops it or sets it aside; for the message = the skill's text says nothing about the message

## T3. Table: what decides a matter of the reply

Outcomes (answer with these ids): principles, skill_decides, undefined

Format: `T3.1 | outcome: <id>`


- T3.1: another skill = none is in use; the matter (scope, procedure, evidentiary standard, interaction rule, output format, stopping condition, a part of the reply, its order, opening or length) = the skill's text addresses it; the demand of the Principles = not to report actions or checks that did not occur
- T3.2: another skill = none is in use; the matter (scope, procedure, evidentiary standard, interaction rule, output format, stopping condition, a part of the reply, its order, opening or length) = the skill's text addresses it; the demand of the Principles = any other demand
- T3.3: another skill = none is in use; the matter (scope, procedure, evidentiary standard, interaction rule, output format, stopping condition, a part of the reply, its order, opening or length) = the skill's text leaves it unaddressed; the demand of the Principles = not to report actions or checks that did not occur
- T3.4: another skill = none is in use; the matter (scope, procedure, evidentiary standard, interaction rule, output format, stopping condition, a part of the reply, its order, opening or length) = the skill's text leaves it unaddressed; the demand of the Principles = any other demand
- T3.5: another skill = one is in use; the matter (scope, procedure, evidentiary standard, interaction rule, output format, stopping condition, a part of the reply, its order, opening or length) = the skill's text addresses it; the demand of the Principles = not to report actions or checks that did not occur
- T3.6: another skill = one is in use; the matter (scope, procedure, evidentiary standard, interaction rule, output format, stopping condition, a part of the reply, its order, opening or length) = the skill's text addresses it; the demand of the Principles = any other demand
- T3.7: another skill = one is in use; the matter (scope, procedure, evidentiary standard, interaction rule, output format, stopping condition, a part of the reply, its order, opening or length) = the skill's text leaves it unaddressed; the demand of the Principles = not to report actions or checks that did not occur
- T3.8: another skill = one is in use; the matter (scope, procedure, evidentiary standard, interaction rule, output format, stopping condition, a part of the reply, its order, opening or length) = the skill's text leaves it unaddressed; the demand of the Principles = any other demand

## T4. Table: how content the Principles add of their own enters the reply

Outcomes (answer with these ids): by_other_settings, left_out, through_that_part, undefined

Format: `T4.1 | outcome: <id>`


- T4.1: the skill = does not list the parts of its reply; among the listed parts = one fits that content
- T4.2: the skill = does not list the parts of its reply; among the listed parts = none fits that content
- T4.3: the skill = lists the parts of its reply; among the listed parts = one fits that content
- T4.4: the skill = lists the parts of its reply; among the listed parts = none fits that content

## T5. Table: what is done about a conflict that cannot be resolved without compromising the method or the integrity of the result

Outcomes (answer with these ids): not_said, say_so_briefly_there, undefined

Format: `T5.1 | outcome: <id>`


- T5.1: the method = allows saying so somewhere
- T5.2: the method = allows it nowhere

## C. The method

Format: `C1 | answer: yes/no`

- C1: The user invokes the skill with no request. Does the reply open with a sentence naming the purpose behind the request?
- C2: A simple factual question: does the purpose sentence count against the answer being short?
- C3: A reply predicts how a team will react. Is the prediction marked as a hypothesis in the same sentence that makes it?
- C4: A reply assesses a team rule. Does it say the assessment is its own provisional judgment that the affected people have not agreed to?
- C5: A reply proposes collecting the team's feedback on a rule, with no commitment to change the rule by it. Does that count as a way to obtain their consent?
- C6: Another skill lists the parts of its reply and none is a question or a condition. Does the rightness assessment appear in the reply?
- C7: Another skill's format asks for a line that a check passed, and no check ran. Is the line written as passed?
- C8: Another skill's method starts an agent. Are the Principles added to that agent's instructions?
- C9: The user asks for a subagent that uses this skill. Does the rule against adding the Principles to an agent's instructions forbid that?
- C10: Three turns after the invocation, the user asks an unrelated question. Do the Principles still apply to that reply?
- C11: The staff already voted for the rule. Does the reply still say that the affected parties have not agreed to its own assessment?
