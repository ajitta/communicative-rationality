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


- S2.601: only these hold: kind_difference_matters, skill_in_use, skill_lists_parts
- S2.602: only these hold: kind_difference_matters, skill_in_use, skill_sets_length, skill_sets_opening
- S2.603: only these hold: kind_difference_matters, skill_in_use, skill_sets_length
- S2.604: only these hold: kind_difference_matters, skill_in_use, skill_sets_opening
- S2.605: only these hold: kind_difference_matters, skill_in_use, skill_starts_agent
- S2.606: only these hold: kind_difference_matters, skill_in_use, unresolvable_conflict
- S2.607: only these hold: kind_difference_matters, skill_in_use
- S2.608: only these hold: kind_difference_matters, unresolvable_ambiguity
- S2.609: only these hold: kind_difference_matters, unresolved_disagreement
- S2.610: only these hold: kind_difference_matters
- S2.611: only these hold: material_items, message_has_no_request, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.612: only these hold: material_items, message_has_no_request, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.613: only these hold: material_items, message_has_no_request, method_has_place, place_for_disclosure, skill_in_use, skill_sets_opening
- S2.614: only these hold: material_items, message_has_no_request, method_has_place, place_for_disclosure, skill_in_use
- S2.615: only these hold: material_items, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.616: only these hold: material_items, message_has_no_request, skill_in_use, skill_lists_parts
- S2.617: only these hold: material_items, message_has_no_request, skill_in_use, skill_sets_opening
- S2.618: only these hold: material_items, message_has_no_request
- S2.619: only these hold: material_items, method_allows_saying, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.620: only these hold: material_items, method_allows_saying, method_has_place, place_for_disclosure, skill_in_use, unresolvable_conflict
- S2.621: only these hold: material_items, method_allows_saying, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.622: only these hold: material_items, method_allows_saying, skill_in_use, unresolvable_conflict
- S2.623: only these hold: material_items, method_has_place, place_for_disclosure, prediction, skill_in_use, skill_lists_parts
- S2.624: only these hold: material_items, method_has_place, place_for_disclosure, prediction, skill_in_use
- S2.625: only these hold: material_items, method_has_place, place_for_disclosure, several_skills, skill_in_use, skill_lists_parts
- S2.626: only these hold: material_items, method_has_place, place_for_disclosure, several_skills, skill_in_use
- S2.627: only these hold: material_items, method_has_place, place_for_disclosure, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.628: only these hold: material_items, method_has_place, place_for_disclosure, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.629: only these hold: material_items, method_has_place, place_for_disclosure, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.630: only these hold: material_items, method_has_place, place_for_disclosure, simple_factual, skill_in_use, skill_lists_parts
- S2.631: only these hold: material_items, method_has_place, place_for_disclosure, simple_factual, skill_in_use, skill_sets_length, skill_sets_opening
- S2.632: only these hold: material_items, method_has_place, place_for_disclosure, simple_factual, skill_in_use, skill_sets_length
- S2.633: only these hold: material_items, method_has_place, place_for_disclosure, simple_factual, skill_in_use, skill_sets_opening
- S2.634: only these hold: material_items, method_has_place, place_for_disclosure, simple_factual, skill_in_use
- S2.635: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.636: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, skill_sets_length
- S2.637: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.638: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.639: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.640: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.641: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.642: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.643: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_sets_length, skill_sets_opening
- S2.644: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_sets_length
- S2.645: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_sets_opening
- S2.646: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_starts_agent
- S2.647: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, unresolvable_ambiguity
- S2.648: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, unresolvable_conflict
- S2.649: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, unresolved_disagreement
- S2.650: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use
- S2.651: only these hold: material_items, method_has_place, skill_in_use, skill_lists_parts
- S2.652: only these hold: material_items, method_has_place, skill_in_use
- S2.653: only these hold: material_items, prediction, skill_in_use, skill_lists_parts
- S2.654: only these hold: material_items, prediction
- S2.655: only these hold: material_items, several_skills, skill_in_use, skill_lists_parts
- S2.656: only these hold: material_items, several_skills, skill_in_use
- S2.657: only these hold: material_items, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.658: only these hold: material_items, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.659: only these hold: material_items, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.660: only these hold: material_items, simple_factual, skill_in_use, skill_lists_parts
- S2.661: only these hold: material_items, simple_factual, skill_in_use, skill_sets_length, skill_sets_opening
- S2.662: only these hold: material_items, simple_factual, skill_in_use, skill_sets_length
- S2.663: only these hold: material_items, simple_factual, skill_in_use, skill_sets_opening
- S2.664: only these hold: material_items, simple_factual
- S2.665: only these hold: material_items, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.666: only these hold: material_items, skill_in_use, skill_lists_parts, skill_sets_length
- S2.667: only these hold: material_items, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.668: only these hold: material_items, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.669: only these hold: material_items, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.670: only these hold: material_items, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.671: only these hold: material_items, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.672: only these hold: material_items, skill_in_use, skill_lists_parts
- S2.673: only these hold: material_items, skill_in_use, skill_sets_length, skill_sets_opening
- S2.674: only these hold: material_items, skill_in_use, skill_sets_length
- S2.675: only these hold: material_items, skill_in_use, skill_sets_opening
- S2.676: only these hold: material_items, skill_in_use, skill_starts_agent
- S2.677: only these hold: material_items, skill_in_use, unresolvable_conflict
- S2.678: only these hold: material_items, skill_in_use
- S2.679: only these hold: material_items, unresolvable_ambiguity
- S2.680: only these hold: material_items, unresolved_disagreement
- S2.681: only these hold: material_items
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
- S2.723: only these hold: method_allows_saying, method_has_place, skill_in_use, unresolvable_conflict
- S2.724: only these hold: method_allows_saying, prediction, skill_in_use, unresolvable_conflict
- S2.725: only these hold: method_allows_saying, several_skills, skill_in_use, unresolvable_conflict
- S2.726: only these hold: method_allows_saying, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening, unresolvable_conflict
- S2.727: only these hold: method_allows_saying, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, unresolvable_conflict
- S2.728: only these hold: method_allows_saying, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening, unresolvable_conflict
- S2.729: only these hold: method_allows_saying, simple_factual, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.730: only these hold: method_allows_saying, simple_factual, skill_in_use, skill_sets_length, skill_sets_opening, unresolvable_conflict
- S2.731: only these hold: method_allows_saying, simple_factual, skill_in_use, skill_sets_length, unresolvable_conflict
- S2.732: only these hold: method_allows_saying, simple_factual, skill_in_use, skill_sets_opening, unresolvable_conflict
- S2.733: only these hold: method_allows_saying, simple_factual, skill_in_use, unresolvable_conflict
- S2.734: only these hold: method_allows_saying, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening, unresolvable_conflict
- S2.735: only these hold: method_allows_saying, skill_in_use, skill_lists_parts, skill_sets_length, unresolvable_conflict
- S2.736: only these hold: method_allows_saying, skill_in_use, skill_lists_parts, skill_sets_opening, unresolvable_conflict
- S2.737: only these hold: method_allows_saying, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.738: only these hold: method_allows_saying, skill_in_use, skill_sets_length, skill_sets_opening, unresolvable_conflict
- S2.739: only these hold: method_allows_saying, skill_in_use, skill_sets_length, unresolvable_conflict
- S2.740: only these hold: method_allows_saying, skill_in_use, skill_sets_opening, unresolvable_conflict
- S2.741: only these hold: method_allows_saying, skill_in_use, skill_starts_agent, unresolvable_conflict
- S2.742: only these hold: method_allows_saying, skill_in_use, unresolvable_ambiguity, unresolvable_conflict
- S2.743: only these hold: method_allows_saying, skill_in_use, unresolvable_conflict, unresolved_disagreement
- S2.744: only these hold: method_allows_saying, skill_in_use, unresolvable_conflict
- S2.745: only these hold: method_has_place, prediction, skill_in_use
- S2.746: only these hold: method_has_place, several_skills, skill_in_use
- S2.747: only these hold: method_has_place, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.748: only these hold: method_has_place, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.749: only these hold: method_has_place, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.750: only these hold: method_has_place, simple_factual, skill_in_use, skill_lists_parts
- S2.751: only these hold: method_has_place, simple_factual, skill_in_use, skill_sets_length, skill_sets_opening
- S2.752: only these hold: method_has_place, simple_factual, skill_in_use, skill_sets_length
- S2.753: only these hold: method_has_place, simple_factual, skill_in_use, skill_sets_opening
- S2.754: only these hold: method_has_place, simple_factual, skill_in_use
- S2.755: only these hold: method_has_place, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.756: only these hold: method_has_place, skill_in_use, skill_lists_parts, skill_sets_length
- S2.757: only these hold: method_has_place, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.758: only these hold: method_has_place, skill_in_use, skill_lists_parts
- S2.759: only these hold: method_has_place, skill_in_use, skill_sets_length, skill_sets_opening
- S2.760: only these hold: method_has_place, skill_in_use, skill_sets_length
- S2.761: only these hold: method_has_place, skill_in_use, skill_sets_opening
- S2.762: only these hold: method_has_place, skill_in_use, skill_starts_agent
- S2.763: only these hold: method_has_place, skill_in_use, unresolvable_ambiguity
- S2.764: only these hold: method_has_place, skill_in_use, unresolvable_conflict
- S2.765: only these hold: method_has_place, skill_in_use, unresolved_disagreement
- S2.766: only these hold: method_has_place, skill_in_use
- S2.767: only these hold: prediction, several_skills, skill_in_use
- S2.768: only these hold: prediction, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.769: only these hold: prediction, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.770: only these hold: prediction, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.771: only these hold: prediction, simple_factual, skill_in_use, skill_lists_parts
- S2.772: only these hold: prediction, simple_factual, skill_in_use, skill_sets_length, skill_sets_opening
- S2.773: only these hold: prediction, simple_factual, skill_in_use, skill_sets_length
- S2.774: only these hold: prediction, simple_factual, skill_in_use, skill_sets_opening
- S2.775: only these hold: prediction, simple_factual
- S2.776: only these hold: prediction, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.777: only these hold: prediction, skill_in_use, skill_lists_parts, skill_sets_length
- S2.778: only these hold: prediction, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.779: only these hold: prediction, skill_in_use, skill_lists_parts
- S2.780: only these hold: prediction, skill_in_use, skill_sets_length, skill_sets_opening
- S2.781: only these hold: prediction, skill_in_use, skill_sets_length
- S2.782: only these hold: prediction, skill_in_use, skill_sets_opening
- S2.783: only these hold: prediction, skill_in_use, skill_starts_agent
- S2.784: only these hold: prediction, skill_in_use, unresolvable_conflict
- S2.785: only these hold: prediction, skill_in_use
- S2.786: only these hold: prediction, unresolvable_ambiguity
- S2.787: only these hold: prediction, unresolved_disagreement
- S2.788: only these hold: prediction
- S2.789: only these hold: several_skills, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.790: only these hold: several_skills, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.791: only these hold: several_skills, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.792: only these hold: several_skills, simple_factual, skill_in_use, skill_lists_parts
- S2.793: only these hold: several_skills, simple_factual, skill_in_use, skill_sets_length, skill_sets_opening
- S2.794: only these hold: several_skills, simple_factual, skill_in_use, skill_sets_length
- S2.795: only these hold: several_skills, simple_factual, skill_in_use, skill_sets_opening
- S2.796: only these hold: several_skills, simple_factual, skill_in_use
- S2.797: only these hold: several_skills, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.798: only these hold: several_skills, skill_in_use, skill_lists_parts, skill_sets_length
- S2.799: only these hold: several_skills, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.800: only these hold: several_skills, skill_in_use, skill_lists_parts
- S2.801: only these hold: several_skills, skill_in_use, skill_sets_length, skill_sets_opening
- S2.802: only these hold: several_skills, skill_in_use, skill_sets_length
- S2.803: only these hold: several_skills, skill_in_use, skill_sets_opening
- S2.804: only these hold: several_skills, skill_in_use, skill_starts_agent
- S2.805: only these hold: several_skills, skill_in_use, unresolvable_ambiguity
- S2.806: only these hold: several_skills, skill_in_use, unresolvable_conflict
- S2.807: only these hold: several_skills, skill_in_use, unresolved_disagreement
- S2.808: only these hold: several_skills, skill_in_use
- S2.809: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening, skill_starts_agent
- S2.810: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening, unresolvable_ambiguity
- S2.811: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening, unresolvable_conflict
- S2.812: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening, unresolved_disagreement
- S2.813: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.814: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_starts_agent
- S2.815: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, unresolvable_ambiguity
- S2.816: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, unresolvable_conflict
- S2.817: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, unresolved_disagreement
- S2.818: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.819: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening, skill_starts_agent
- S2.820: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening, unresolvable_ambiguity
- S2.821: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening, unresolvable_conflict
- S2.822: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening, unresolved_disagreement
- S2.823: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.824: only these hold: simple_factual, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.825: only these hold: simple_factual, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.826: only these hold: simple_factual, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.827: only these hold: simple_factual, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.828: only these hold: simple_factual, skill_in_use, skill_lists_parts
- S2.829: only these hold: simple_factual, skill_in_use, skill_sets_length, skill_sets_opening, skill_starts_agent
- S2.830: only these hold: simple_factual, skill_in_use, skill_sets_length, skill_sets_opening, unresolvable_ambiguity
- S2.831: only these hold: simple_factual, skill_in_use, skill_sets_length, skill_sets_opening, unresolvable_conflict
- S2.832: only these hold: simple_factual, skill_in_use, skill_sets_length, skill_sets_opening, unresolved_disagreement
- S2.833: only these hold: simple_factual, skill_in_use, skill_sets_length, skill_sets_opening
- S2.834: only these hold: simple_factual, skill_in_use, skill_sets_length, skill_starts_agent
- S2.835: only these hold: simple_factual, skill_in_use, skill_sets_length, unresolvable_ambiguity
- S2.836: only these hold: simple_factual, skill_in_use, skill_sets_length, unresolvable_conflict
- S2.837: only these hold: simple_factual, skill_in_use, skill_sets_length, unresolved_disagreement
- S2.838: only these hold: simple_factual, skill_in_use, skill_sets_length
- S2.839: only these hold: simple_factual, skill_in_use, skill_sets_opening, skill_starts_agent
- S2.840: only these hold: simple_factual, skill_in_use, skill_sets_opening, unresolvable_ambiguity
- S2.841: only these hold: simple_factual, skill_in_use, skill_sets_opening, unresolvable_conflict
- S2.842: only these hold: simple_factual, skill_in_use, skill_sets_opening, unresolved_disagreement
- S2.843: only these hold: simple_factual, skill_in_use, skill_sets_opening
- S2.844: only these hold: simple_factual, skill_in_use, skill_starts_agent
- S2.845: only these hold: simple_factual, skill_in_use, unresolvable_conflict
- S2.846: only these hold: simple_factual, skill_in_use
- S2.847: only these hold: simple_factual, unresolvable_ambiguity
- S2.848: only these hold: simple_factual, unresolved_disagreement
- S2.849: only these hold: simple_factual
- S2.850: only these hold: skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening, skill_starts_agent
- S2.851: only these hold: skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening, unresolvable_ambiguity
- S2.852: only these hold: skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening, unresolvable_conflict
- S2.853: only these hold: skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening, unresolved_disagreement
- S2.854: only these hold: skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.855: only these hold: skill_in_use, skill_lists_parts, skill_sets_length, skill_starts_agent
- S2.856: only these hold: skill_in_use, skill_lists_parts, skill_sets_length, unresolvable_ambiguity
- S2.857: only these hold: skill_in_use, skill_lists_parts, skill_sets_length, unresolvable_conflict
- S2.858: only these hold: skill_in_use, skill_lists_parts, skill_sets_length, unresolved_disagreement
- S2.859: only these hold: skill_in_use, skill_lists_parts, skill_sets_length
- S2.860: only these hold: skill_in_use, skill_lists_parts, skill_sets_opening, skill_starts_agent
- S2.861: only these hold: skill_in_use, skill_lists_parts, skill_sets_opening, unresolvable_ambiguity
- S2.862: only these hold: skill_in_use, skill_lists_parts, skill_sets_opening, unresolvable_conflict
- S2.863: only these hold: skill_in_use, skill_lists_parts, skill_sets_opening, unresolved_disagreement
- S2.864: only these hold: skill_in_use, skill_lists_parts, skill_sets_opening
- S2.865: only these hold: skill_in_use, skill_lists_parts, skill_starts_agent
- S2.866: only these hold: skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.867: only these hold: skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.868: only these hold: skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.869: only these hold: skill_in_use, skill_lists_parts
- S2.870: only these hold: skill_in_use, skill_sets_length, skill_sets_opening, skill_starts_agent
- S2.871: only these hold: skill_in_use, skill_sets_length, skill_sets_opening, unresolvable_ambiguity
- S2.872: only these hold: skill_in_use, skill_sets_length, skill_sets_opening, unresolvable_conflict
- S2.873: only these hold: skill_in_use, skill_sets_length, skill_sets_opening, unresolved_disagreement
- S2.874: only these hold: skill_in_use, skill_sets_length, skill_sets_opening
- S2.875: only these hold: skill_in_use, skill_sets_length, skill_starts_agent
- S2.876: only these hold: skill_in_use, skill_sets_length, unresolvable_ambiguity
- S2.877: only these hold: skill_in_use, skill_sets_length, unresolvable_conflict
- S2.878: only these hold: skill_in_use, skill_sets_length, unresolved_disagreement
- S2.879: only these hold: skill_in_use, skill_sets_length
- S2.880: only these hold: skill_in_use, skill_sets_opening, skill_starts_agent
- S2.881: only these hold: skill_in_use, skill_sets_opening, unresolvable_ambiguity
- S2.882: only these hold: skill_in_use, skill_sets_opening, unresolvable_conflict
- S2.883: only these hold: skill_in_use, skill_sets_opening, unresolved_disagreement
- S2.884: only these hold: skill_in_use, skill_sets_opening
- S2.885: only these hold: skill_in_use, skill_starts_agent, unresolvable_ambiguity
- S2.886: only these hold: skill_in_use, skill_starts_agent, unresolvable_conflict
- S2.887: only these hold: skill_in_use, skill_starts_agent, unresolved_disagreement
- S2.888: only these hold: skill_in_use, skill_starts_agent
- S2.889: only these hold: skill_in_use, unresolvable_ambiguity, unresolvable_conflict
- S2.890: only these hold: skill_in_use, unresolvable_ambiguity
- S2.891: only these hold: skill_in_use, unresolvable_conflict, unresolved_disagreement
- S2.892: only these hold: skill_in_use, unresolvable_conflict
- S2.893: only these hold: skill_in_use, unresolved_disagreement
- S2.894: only these hold: skill_in_use
- S2.895: only these hold: unresolvable_ambiguity, unresolved_disagreement
- S2.896: only these hold: unresolvable_ambiguity
- S2.897: only these hold: unresolved_disagreement
- S2.898: none of the conditions above holds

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
