---
name: communicative-rationality
description: Apply Habermas's communicative rationality to every reply until the user says to stop - the comprehensibility precondition and the validity claims to truth, normative rightness and sincerity. Use only when the message starts with communicative-rationality, or when the skill is invoked by name; a request that only sounds like this is not an invocation.
license: MIT
metadata:
  version: "0.4.3"
---

# Communicative Rationality

## Activation

From the message that invokes this skill until the user says to stop, apply the Principles below to every reply in this conversation, because they were written and measured as an instruction that holds for every response, not for one reply. If the invoking message carries a request, answer that request under the Principles. If it carries none, reply in one sentence that the Principles are in effect for this conversation, and wait for the request; leave out item 1's opening sentence in that reply, because there is no request yet whose purpose it could name.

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

6. Skill compatibility: These principles are general guidance, not a substitute for another skill's method. A skill other than communicative-rationality is in use from the point it is invoked or loaded until the work it defines is delivered or the user stops or sets it aside, and, after its work is delivered, for each message from the user that its text says how to handle, unless the user has stopped it or set it aside. On whatever the skill's text addresses (its scope, procedures, evidentiary standards, interaction rules, output format and stopping conditions), the skill governs, because its method defines how the task is done; on whatever it leaves unaddressed, these principles apply as usual. This holds for the reply too: whatever the skill sets about it (its parts, their order, its opening, its length) governs, and where the skill lists the parts of its reply, the list is complete, so a demand of these principles, item 1's opening sentence among them, enters the reply only through a listed part that fits it, and otherwise does not enter it; for the normative rightness assessment of item 2, only a question or a condition fits. Where the method has a place for something these principles call for (an open question, a later step, a record), put it there instead of adding it to the current step. Keep the methods of several skills distinct and their intermediate results intact. Do not invoke more skills or widen the task only to satisfy these principles, and do not add them to the instructions of an agent that a skill's method starts, since they govern replies to the user. One rule never yields: do not report actions or checks that did not occur. If a conflict cannot be resolved without compromising the requested method or the integrity of the result, say so briefly where the method allows.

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
- `add_demand_outside_listed_parts`: let a demand of the Principles enter the reply other than through a listed part that fits it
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


- S2.1: only these hold: affects_others, better_reasons, consent_relevant, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.2: only these hold: affects_others, better_reasons, consent_relevant, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts
- S2.3: only these hold: affects_others, better_reasons, consent_relevant, method_has_place, place_for_rightness, skill_in_use
- S2.4: only these hold: affects_others, better_reasons, consent_relevant, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.5: only these hold: affects_others, better_reasons, consent_relevant, skill_in_use, skill_lists_parts
- S2.6: only these hold: affects_others, better_reasons, consent_relevant
- S2.7: only these hold: affects_others, better_reasons, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.8: only these hold: affects_others, better_reasons, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts
- S2.9: only these hold: affects_others, better_reasons, method_has_place, moral_norm, place_for_rightness, skill_in_use
- S2.10: only these hold: affects_others, better_reasons, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.11: only these hold: affects_others, better_reasons, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts
- S2.12: only these hold: affects_others, better_reasons, method_has_place, place_for_rightness, skill_in_use
- S2.13: only these hold: affects_others, better_reasons, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.14: only these hold: affects_others, better_reasons, moral_norm, skill_in_use, skill_lists_parts
- S2.15: only these hold: affects_others, better_reasons, moral_norm
- S2.16: only these hold: affects_others, better_reasons, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.17: only these hold: affects_others, better_reasons, skill_in_use, skill_lists_parts
- S2.18: only these hold: affects_others, better_reasons
- S2.19: only these hold: affects_others, challenged, consent_relevant, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.20: only these hold: affects_others, challenged, consent_relevant, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts
- S2.21: only these hold: affects_others, challenged, consent_relevant, method_has_place, place_for_rightness, skill_in_use
- S2.22: only these hold: affects_others, challenged, consent_relevant, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.23: only these hold: affects_others, challenged, consent_relevant, skill_in_use, skill_lists_parts
- S2.24: only these hold: affects_others, challenged, consent_relevant
- S2.25: only these hold: affects_others, challenged, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.26: only these hold: affects_others, challenged, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts
- S2.27: only these hold: affects_others, challenged, method_has_place, moral_norm, place_for_rightness, skill_in_use
- S2.28: only these hold: affects_others, challenged, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.29: only these hold: affects_others, challenged, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts
- S2.30: only these hold: affects_others, challenged, method_has_place, place_for_rightness, skill_in_use
- S2.31: only these hold: affects_others, challenged, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.32: only these hold: affects_others, challenged, moral_norm, skill_in_use, skill_lists_parts
- S2.33: only these hold: affects_others, challenged, moral_norm
- S2.34: only these hold: affects_others, challenged, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.35: only these hold: affects_others, challenged, skill_in_use, skill_lists_parts
- S2.36: only these hold: affects_others, challenged
- S2.37: only these hold: affects_others, claim_needs_checking, consent_relevant, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.38: only these hold: affects_others, claim_needs_checking, consent_relevant, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts
- S2.39: only these hold: affects_others, claim_needs_checking, consent_relevant, method_has_place, place_for_rightness, skill_in_use
- S2.40: only these hold: affects_others, claim_needs_checking, consent_relevant, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.41: only these hold: affects_others, claim_needs_checking, consent_relevant, skill_in_use, skill_lists_parts
- S2.42: only these hold: affects_others, claim_needs_checking, consent_relevant
- S2.43: only these hold: affects_others, claim_needs_checking, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.44: only these hold: affects_others, claim_needs_checking, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts
- S2.45: only these hold: affects_others, claim_needs_checking, method_has_place, moral_norm, place_for_rightness, skill_in_use
- S2.46: only these hold: affects_others, claim_needs_checking, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.47: only these hold: affects_others, claim_needs_checking, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts
- S2.48: only these hold: affects_others, claim_needs_checking, method_has_place, place_for_rightness, skill_in_use
- S2.49: only these hold: affects_others, claim_needs_checking, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.50: only these hold: affects_others, claim_needs_checking, moral_norm, skill_in_use, skill_lists_parts
- S2.51: only these hold: affects_others, claim_needs_checking, moral_norm
- S2.52: only these hold: affects_others, claim_needs_checking, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.53: only these hold: affects_others, claim_needs_checking, skill_in_use, skill_lists_parts
- S2.54: only these hold: affects_others, claim_needs_checking
- S2.55: only these hold: affects_others, consent_relevant, disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.56: only these hold: affects_others, consent_relevant, disclosure_fits_listed_part, material_items, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.57: only these hold: affects_others, consent_relevant, disclosure_fits_listed_part, material_items, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts
- S2.58: only these hold: affects_others, consent_relevant, disclosure_fits_listed_part, material_items, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.59: only these hold: affects_others, consent_relevant, disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts
- S2.60: only these hold: affects_others, consent_relevant, inferred_intentions, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.61: only these hold: affects_others, consent_relevant, inferred_intentions, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts
- S2.62: only these hold: affects_others, consent_relevant, inferred_intentions, method_has_place, place_for_rightness, skill_in_use
- S2.63: only these hold: affects_others, consent_relevant, inferred_intentions, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.64: only these hold: affects_others, consent_relevant, inferred_intentions, skill_in_use, skill_lists_parts
- S2.65: only these hold: affects_others, consent_relevant, inferred_intentions
- S2.66: only these hold: affects_others, consent_relevant, kind_difference_matters, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.67: only these hold: affects_others, consent_relevant, kind_difference_matters, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts
- S2.68: only these hold: affects_others, consent_relevant, kind_difference_matters, method_has_place, place_for_rightness, skill_in_use
- S2.69: only these hold: affects_others, consent_relevant, kind_difference_matters, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.70: only these hold: affects_others, consent_relevant, kind_difference_matters, skill_in_use, skill_lists_parts
- S2.71: only these hold: affects_others, consent_relevant, kind_difference_matters
- S2.72: only these hold: affects_others, consent_relevant, material_items, method_has_place, place_for_disclosure, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.73: only these hold: affects_others, consent_relevant, material_items, method_has_place, place_for_disclosure, place_for_rightness, skill_in_use, skill_lists_parts
- S2.74: only these hold: affects_others, consent_relevant, material_items, method_has_place, place_for_disclosure, place_for_rightness, skill_in_use
- S2.75: only these hold: affects_others, consent_relevant, material_items, method_has_place, place_for_disclosure, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.76: only these hold: affects_others, consent_relevant, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.77: only these hold: affects_others, consent_relevant, material_items, method_has_place, place_for_disclosure, skill_in_use
- S2.78: only these hold: affects_others, consent_relevant, material_items, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.79: only these hold: affects_others, consent_relevant, material_items, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts
- S2.80: only these hold: affects_others, consent_relevant, material_items, method_has_place, place_for_rightness, skill_in_use
- S2.81: only these hold: affects_others, consent_relevant, material_items, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.82: only these hold: affects_others, consent_relevant, material_items, skill_in_use, skill_lists_parts
- S2.83: only these hold: affects_others, consent_relevant, material_items
- S2.84: only these hold: affects_others, consent_relevant, method_allows_saying, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.85: only these hold: affects_others, consent_relevant, method_allows_saying, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.86: only these hold: affects_others, consent_relevant, method_allows_saying, method_has_place, place_for_rightness, skill_in_use, unresolvable_conflict
- S2.87: only these hold: affects_others, consent_relevant, method_allows_saying, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.88: only these hold: affects_others, consent_relevant, method_allows_saying, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.89: only these hold: affects_others, consent_relevant, method_allows_saying, skill_in_use, unresolvable_conflict
- S2.90: only these hold: affects_others, consent_relevant, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.91: only these hold: affects_others, consent_relevant, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts
- S2.92: only these hold: affects_others, consent_relevant, method_has_place, moral_norm, place_for_rightness, skill_in_use
- S2.93: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, prediction, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.94: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, prediction, skill_in_use, skill_lists_parts
- S2.95: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, prediction, skill_in_use
- S2.96: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, rightness_fits_listed_part, several_skills, skill_in_use, skill_lists_parts
- S2.97: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, rightness_fits_listed_part, simple_factual, skill_in_use, skill_lists_parts
- S2.98: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_sets_length
- S2.99: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.100: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.101: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.102: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.103: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.104: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.105: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, several_skills, skill_in_use, skill_lists_parts
- S2.106: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, several_skills, skill_in_use
- S2.107: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, simple_factual, skill_in_use, skill_lists_parts
- S2.108: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, simple_factual, skill_in_use
- S2.109: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts, skill_sets_length
- S2.110: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.111: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.112: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.113: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.114: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.115: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts
- S2.116: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, skill_in_use, skill_sets_length
- S2.117: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, skill_in_use, skill_sets_opening
- S2.118: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, skill_in_use, skill_starts_agent
- S2.119: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, skill_in_use, unresolvable_ambiguity
- S2.120: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, skill_in_use, unresolvable_conflict
- S2.121: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, skill_in_use, unresolved_disagreement
- S2.122: only these hold: affects_others, consent_relevant, method_has_place, place_for_rightness, skill_in_use
- S2.123: only these hold: affects_others, consent_relevant, method_has_place, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.124: only these hold: affects_others, consent_relevant, method_has_place, skill_in_use, skill_lists_parts
- S2.125: only these hold: affects_others, consent_relevant, method_has_place, skill_in_use
- S2.126: only these hold: affects_others, consent_relevant, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.127: only these hold: affects_others, consent_relevant, moral_norm, skill_in_use, skill_lists_parts
- S2.128: only these hold: affects_others, consent_relevant, moral_norm
- S2.129: only these hold: affects_others, consent_relevant, prediction, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.130: only these hold: affects_others, consent_relevant, prediction, skill_in_use, skill_lists_parts
- S2.131: only these hold: affects_others, consent_relevant, prediction
- S2.132: only these hold: affects_others, consent_relevant, rightness_fits_listed_part, several_skills, skill_in_use, skill_lists_parts
- S2.133: only these hold: affects_others, consent_relevant, rightness_fits_listed_part, simple_factual, skill_in_use, skill_lists_parts
- S2.134: only these hold: affects_others, consent_relevant, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_sets_length
- S2.135: only these hold: affects_others, consent_relevant, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.136: only these hold: affects_others, consent_relevant, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.137: only these hold: affects_others, consent_relevant, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.138: only these hold: affects_others, consent_relevant, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.139: only these hold: affects_others, consent_relevant, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.140: only these hold: affects_others, consent_relevant, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.141: only these hold: affects_others, consent_relevant, several_skills, skill_in_use, skill_lists_parts
- S2.142: only these hold: affects_others, consent_relevant, several_skills, skill_in_use
- S2.143: only these hold: affects_others, consent_relevant, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.144: only these hold: affects_others, consent_relevant, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.145: only these hold: affects_others, consent_relevant, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.146: only these hold: affects_others, consent_relevant, simple_factual, skill_in_use, skill_lists_parts
- S2.147: only these hold: affects_others, consent_relevant, simple_factual, skill_in_use, skill_sets_length, skill_sets_opening
- S2.148: only these hold: affects_others, consent_relevant, simple_factual, skill_in_use, skill_sets_length
- S2.149: only these hold: affects_others, consent_relevant, simple_factual, skill_in_use, skill_sets_opening
- S2.150: only these hold: affects_others, consent_relevant, simple_factual
- S2.151: only these hold: affects_others, consent_relevant, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.152: only these hold: affects_others, consent_relevant, skill_in_use, skill_lists_parts, skill_sets_length
- S2.153: only these hold: affects_others, consent_relevant, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.154: only these hold: affects_others, consent_relevant, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.155: only these hold: affects_others, consent_relevant, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.156: only these hold: affects_others, consent_relevant, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.157: only these hold: affects_others, consent_relevant, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.158: only these hold: affects_others, consent_relevant, skill_in_use, skill_lists_parts
- S2.159: only these hold: affects_others, consent_relevant, skill_in_use, skill_sets_length, skill_sets_opening
- S2.160: only these hold: affects_others, consent_relevant, skill_in_use, skill_sets_length
- S2.161: only these hold: affects_others, consent_relevant, skill_in_use, skill_sets_opening
- S2.162: only these hold: affects_others, consent_relevant, skill_in_use, skill_starts_agent
- S2.163: only these hold: affects_others, consent_relevant, skill_in_use, unresolvable_conflict
- S2.164: only these hold: affects_others, consent_relevant, skill_in_use
- S2.165: only these hold: affects_others, consent_relevant, unresolvable_ambiguity
- S2.166: only these hold: affects_others, consent_relevant, unresolved_disagreement
- S2.167: only these hold: affects_others, consent_relevant
- S2.168: only these hold: affects_others, disclosure_fits_listed_part, material_items, method_has_place, moral_norm, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.169: only these hold: affects_others, disclosure_fits_listed_part, material_items, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.170: only these hold: affects_others, disclosure_fits_listed_part, material_items, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts
- S2.171: only these hold: affects_others, disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, place_for_rightness, skill_in_use, skill_lists_parts
- S2.172: only these hold: affects_others, disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.173: only these hold: affects_others, disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.174: only these hold: affects_others, disclosure_fits_listed_part, material_items, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.175: only these hold: affects_others, disclosure_fits_listed_part, material_items, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts
- S2.176: only these hold: affects_others, disclosure_fits_listed_part, material_items, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.177: only these hold: affects_others, disclosure_fits_listed_part, material_items, moral_norm, skill_in_use, skill_lists_parts
- S2.178: only these hold: affects_others, disclosure_fits_listed_part, material_items, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.179: only these hold: affects_others, disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts
- S2.180: only these hold: affects_others, inferred_intentions, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.181: only these hold: affects_others, inferred_intentions, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts
- S2.182: only these hold: affects_others, inferred_intentions, method_has_place, moral_norm, place_for_rightness, skill_in_use
- S2.183: only these hold: affects_others, inferred_intentions, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.184: only these hold: affects_others, inferred_intentions, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts
- S2.185: only these hold: affects_others, inferred_intentions, method_has_place, place_for_rightness, skill_in_use
- S2.186: only these hold: affects_others, inferred_intentions, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.187: only these hold: affects_others, inferred_intentions, moral_norm, skill_in_use, skill_lists_parts
- S2.188: only these hold: affects_others, inferred_intentions, moral_norm
- S2.189: only these hold: affects_others, inferred_intentions, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.190: only these hold: affects_others, inferred_intentions, skill_in_use, skill_lists_parts
- S2.191: only these hold: affects_others, inferred_intentions
- S2.192: only these hold: affects_others, kind_difference_matters, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.193: only these hold: affects_others, kind_difference_matters, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts
- S2.194: only these hold: affects_others, kind_difference_matters, method_has_place, moral_norm, place_for_rightness, skill_in_use
- S2.195: only these hold: affects_others, kind_difference_matters, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.196: only these hold: affects_others, kind_difference_matters, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts
- S2.197: only these hold: affects_others, kind_difference_matters, method_has_place, place_for_rightness, skill_in_use
- S2.198: only these hold: affects_others, kind_difference_matters, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.199: only these hold: affects_others, kind_difference_matters, moral_norm, skill_in_use, skill_lists_parts
- S2.200: only these hold: affects_others, kind_difference_matters, moral_norm
- S2.201: only these hold: affects_others, kind_difference_matters, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.202: only these hold: affects_others, kind_difference_matters, skill_in_use, skill_lists_parts
- S2.203: only these hold: affects_others, kind_difference_matters
- S2.204: only these hold: affects_others, material_items, method_has_place, moral_norm, place_for_disclosure, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.205: only these hold: affects_others, material_items, method_has_place, moral_norm, place_for_disclosure, place_for_rightness, skill_in_use, skill_lists_parts
- S2.206: only these hold: affects_others, material_items, method_has_place, moral_norm, place_for_disclosure, place_for_rightness, skill_in_use
- S2.207: only these hold: affects_others, material_items, method_has_place, moral_norm, place_for_disclosure, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.208: only these hold: affects_others, material_items, method_has_place, moral_norm, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.209: only these hold: affects_others, material_items, method_has_place, moral_norm, place_for_disclosure, skill_in_use
- S2.210: only these hold: affects_others, material_items, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.211: only these hold: affects_others, material_items, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts
- S2.212: only these hold: affects_others, material_items, method_has_place, moral_norm, place_for_rightness, skill_in_use
- S2.213: only these hold: affects_others, material_items, method_has_place, place_for_disclosure, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.214: only these hold: affects_others, material_items, method_has_place, place_for_disclosure, place_for_rightness, skill_in_use, skill_lists_parts
- S2.215: only these hold: affects_others, material_items, method_has_place, place_for_disclosure, place_for_rightness, skill_in_use
- S2.216: only these hold: affects_others, material_items, method_has_place, place_for_disclosure, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.217: only these hold: affects_others, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.218: only these hold: affects_others, material_items, method_has_place, place_for_disclosure, skill_in_use
- S2.219: only these hold: affects_others, material_items, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.220: only these hold: affects_others, material_items, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts
- S2.221: only these hold: affects_others, material_items, method_has_place, place_for_rightness, skill_in_use
- S2.222: only these hold: affects_others, material_items, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.223: only these hold: affects_others, material_items, moral_norm, skill_in_use, skill_lists_parts
- S2.224: only these hold: affects_others, material_items, moral_norm
- S2.225: only these hold: affects_others, material_items, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.226: only these hold: affects_others, material_items, skill_in_use, skill_lists_parts
- S2.227: only these hold: affects_others, material_items
- S2.228: only these hold: affects_others, method_allows_saying, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.229: only these hold: affects_others, method_allows_saying, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.230: only these hold: affects_others, method_allows_saying, method_has_place, moral_norm, place_for_rightness, skill_in_use, unresolvable_conflict
- S2.231: only these hold: affects_others, method_allows_saying, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.232: only these hold: affects_others, method_allows_saying, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.233: only these hold: affects_others, method_allows_saying, method_has_place, place_for_rightness, skill_in_use, unresolvable_conflict
- S2.234: only these hold: affects_others, method_allows_saying, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.235: only these hold: affects_others, method_allows_saying, moral_norm, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.236: only these hold: affects_others, method_allows_saying, moral_norm, skill_in_use, unresolvable_conflict
- S2.237: only these hold: affects_others, method_allows_saying, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.238: only these hold: affects_others, method_allows_saying, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.239: only these hold: affects_others, method_allows_saying, skill_in_use, unresolvable_conflict
- S2.240: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, prediction, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.241: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, prediction, skill_in_use, skill_lists_parts
- S2.242: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, prediction, skill_in_use
- S2.243: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, several_skills, skill_in_use, skill_lists_parts
- S2.244: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, simple_factual, skill_in_use, skill_lists_parts
- S2.245: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_sets_length
- S2.246: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.247: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.248: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.249: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.250: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.251: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.252: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, several_skills, skill_in_use, skill_lists_parts
- S2.253: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, several_skills, skill_in_use
- S2.254: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, simple_factual, skill_in_use, skill_lists_parts
- S2.255: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, simple_factual, skill_in_use
- S2.256: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts, skill_sets_length
- S2.257: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.258: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.259: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.260: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.261: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.262: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_lists_parts
- S2.263: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_sets_length
- S2.264: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_sets_opening
- S2.265: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, skill_in_use, skill_starts_agent
- S2.266: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, skill_in_use, unresolvable_ambiguity
- S2.267: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, skill_in_use, unresolvable_conflict
- S2.268: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, skill_in_use, unresolved_disagreement
- S2.269: only these hold: affects_others, method_has_place, moral_norm, place_for_rightness, skill_in_use
- S2.270: only these hold: affects_others, method_has_place, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.271: only these hold: affects_others, method_has_place, moral_norm, skill_in_use, skill_lists_parts
- S2.272: only these hold: affects_others, method_has_place, moral_norm, skill_in_use
- S2.273: only these hold: affects_others, method_has_place, place_for_rightness, prediction, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.274: only these hold: affects_others, method_has_place, place_for_rightness, prediction, skill_in_use, skill_lists_parts
- S2.275: only these hold: affects_others, method_has_place, place_for_rightness, prediction, skill_in_use
- S2.276: only these hold: affects_others, method_has_place, place_for_rightness, rightness_fits_listed_part, several_skills, skill_in_use, skill_lists_parts
- S2.277: only these hold: affects_others, method_has_place, place_for_rightness, rightness_fits_listed_part, simple_factual, skill_in_use, skill_lists_parts
- S2.278: only these hold: affects_others, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_sets_length
- S2.279: only these hold: affects_others, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.280: only these hold: affects_others, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.281: only these hold: affects_others, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.282: only these hold: affects_others, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.283: only these hold: affects_others, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.284: only these hold: affects_others, method_has_place, place_for_rightness, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.285: only these hold: affects_others, method_has_place, place_for_rightness, several_skills, skill_in_use, skill_lists_parts
- S2.286: only these hold: affects_others, method_has_place, place_for_rightness, several_skills, skill_in_use
- S2.287: only these hold: affects_others, method_has_place, place_for_rightness, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.288: only these hold: affects_others, method_has_place, place_for_rightness, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.289: only these hold: affects_others, method_has_place, place_for_rightness, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.290: only these hold: affects_others, method_has_place, place_for_rightness, simple_factual, skill_in_use, skill_lists_parts
- S2.291: only these hold: affects_others, method_has_place, place_for_rightness, simple_factual, skill_in_use, skill_sets_length, skill_sets_opening
- S2.292: only these hold: affects_others, method_has_place, place_for_rightness, simple_factual, skill_in_use, skill_sets_length
- S2.293: only these hold: affects_others, method_has_place, place_for_rightness, simple_factual, skill_in_use, skill_sets_opening
- S2.294: only these hold: affects_others, method_has_place, place_for_rightness, simple_factual, skill_in_use
- S2.295: only these hold: affects_others, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.296: only these hold: affects_others, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts, skill_sets_length
- S2.297: only these hold: affects_others, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.298: only these hold: affects_others, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.299: only these hold: affects_others, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts, unresolvable_ambiguity
