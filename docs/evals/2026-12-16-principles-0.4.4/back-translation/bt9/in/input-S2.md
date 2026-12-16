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


- S2.300: only these hold: affects_others, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.301: only these hold: affects_others, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.302: only these hold: affects_others, method_has_place, place_for_rightness, skill_in_use, skill_lists_parts
- S2.303: only these hold: affects_others, method_has_place, place_for_rightness, skill_in_use, skill_sets_length, skill_sets_opening
- S2.304: only these hold: affects_others, method_has_place, place_for_rightness, skill_in_use, skill_sets_length
- S2.305: only these hold: affects_others, method_has_place, place_for_rightness, skill_in_use, skill_sets_opening
- S2.306: only these hold: affects_others, method_has_place, place_for_rightness, skill_in_use, skill_starts_agent
- S2.307: only these hold: affects_others, method_has_place, place_for_rightness, skill_in_use, unresolvable_ambiguity
- S2.308: only these hold: affects_others, method_has_place, place_for_rightness, skill_in_use, unresolvable_conflict
- S2.309: only these hold: affects_others, method_has_place, place_for_rightness, skill_in_use, unresolved_disagreement
- S2.310: only these hold: affects_others, method_has_place, place_for_rightness, skill_in_use
- S2.311: only these hold: affects_others, method_has_place, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.312: only these hold: affects_others, method_has_place, skill_in_use, skill_lists_parts
- S2.313: only these hold: affects_others, method_has_place, skill_in_use
- S2.314: only these hold: affects_others, moral_norm, prediction, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.315: only these hold: affects_others, moral_norm, prediction, skill_in_use, skill_lists_parts
- S2.316: only these hold: affects_others, moral_norm, prediction
- S2.317: only these hold: affects_others, moral_norm, rightness_fits_listed_part, several_skills, skill_in_use, skill_lists_parts
- S2.318: only these hold: affects_others, moral_norm, rightness_fits_listed_part, simple_factual, skill_in_use, skill_lists_parts
- S2.319: only these hold: affects_others, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_sets_length
- S2.320: only these hold: affects_others, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.321: only these hold: affects_others, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.322: only these hold: affects_others, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.323: only these hold: affects_others, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.324: only these hold: affects_others, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.325: only these hold: affects_others, moral_norm, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.326: only these hold: affects_others, moral_norm, several_skills, skill_in_use, skill_lists_parts
- S2.327: only these hold: affects_others, moral_norm, several_skills, skill_in_use
- S2.328: only these hold: affects_others, moral_norm, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.329: only these hold: affects_others, moral_norm, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.330: only these hold: affects_others, moral_norm, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.331: only these hold: affects_others, moral_norm, simple_factual, skill_in_use, skill_lists_parts
- S2.332: only these hold: affects_others, moral_norm, simple_factual, skill_in_use, skill_sets_length, skill_sets_opening
- S2.333: only these hold: affects_others, moral_norm, simple_factual, skill_in_use, skill_sets_length
- S2.334: only these hold: affects_others, moral_norm, simple_factual, skill_in_use, skill_sets_opening
- S2.335: only these hold: affects_others, moral_norm, simple_factual
- S2.336: only these hold: affects_others, moral_norm, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.337: only these hold: affects_others, moral_norm, skill_in_use, skill_lists_parts, skill_sets_length
- S2.338: only these hold: affects_others, moral_norm, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.339: only these hold: affects_others, moral_norm, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.340: only these hold: affects_others, moral_norm, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.341: only these hold: affects_others, moral_norm, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.342: only these hold: affects_others, moral_norm, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.343: only these hold: affects_others, moral_norm, skill_in_use, skill_lists_parts
- S2.344: only these hold: affects_others, moral_norm, skill_in_use, skill_sets_length, skill_sets_opening
- S2.345: only these hold: affects_others, moral_norm, skill_in_use, skill_sets_length
- S2.346: only these hold: affects_others, moral_norm, skill_in_use, skill_sets_opening
- S2.347: only these hold: affects_others, moral_norm, skill_in_use, skill_starts_agent
- S2.348: only these hold: affects_others, moral_norm, skill_in_use, unresolvable_conflict
- S2.349: only these hold: affects_others, moral_norm, skill_in_use
- S2.350: only these hold: affects_others, moral_norm, unresolvable_ambiguity
- S2.351: only these hold: affects_others, moral_norm, unresolved_disagreement
- S2.352: only these hold: affects_others, moral_norm
- S2.353: only these hold: affects_others, prediction, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.354: only these hold: affects_others, prediction, skill_in_use, skill_lists_parts
- S2.355: only these hold: affects_others, prediction
- S2.356: only these hold: affects_others, rightness_fits_listed_part, several_skills, skill_in_use, skill_lists_parts
- S2.357: only these hold: affects_others, rightness_fits_listed_part, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.358: only these hold: affects_others, rightness_fits_listed_part, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.359: only these hold: affects_others, rightness_fits_listed_part, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.360: only these hold: affects_others, rightness_fits_listed_part, simple_factual, skill_in_use, skill_lists_parts
- S2.361: only these hold: affects_others, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.362: only these hold: affects_others, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_sets_length
- S2.363: only these hold: affects_others, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.364: only these hold: affects_others, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.365: only these hold: affects_others, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.366: only these hold: affects_others, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.367: only these hold: affects_others, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.368: only these hold: affects_others, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.369: only these hold: affects_others, several_skills, skill_in_use, skill_lists_parts
- S2.370: only these hold: affects_others, several_skills, skill_in_use
- S2.371: only these hold: affects_others, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.372: only these hold: affects_others, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.373: only these hold: affects_others, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.374: only these hold: affects_others, simple_factual, skill_in_use, skill_lists_parts
- S2.375: only these hold: affects_others, simple_factual, skill_in_use, skill_sets_length, skill_sets_opening
- S2.376: only these hold: affects_others, simple_factual, skill_in_use, skill_sets_length
- S2.377: only these hold: affects_others, simple_factual, skill_in_use, skill_sets_opening
- S2.378: only these hold: affects_others, simple_factual
- S2.379: only these hold: affects_others, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.380: only these hold: affects_others, skill_in_use, skill_lists_parts, skill_sets_length
- S2.381: only these hold: affects_others, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.382: only these hold: affects_others, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.383: only these hold: affects_others, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.384: only these hold: affects_others, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.385: only these hold: affects_others, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.386: only these hold: affects_others, skill_in_use, skill_lists_parts
- S2.387: only these hold: affects_others, skill_in_use, skill_sets_length, skill_sets_opening
- S2.388: only these hold: affects_others, skill_in_use, skill_sets_length
- S2.389: only these hold: affects_others, skill_in_use, skill_sets_opening
- S2.390: only these hold: affects_others, skill_in_use, skill_starts_agent
- S2.391: only these hold: affects_others, skill_in_use, unresolvable_conflict
- S2.392: only these hold: affects_others, skill_in_use
- S2.393: only these hold: affects_others, unresolvable_ambiguity
- S2.394: only these hold: affects_others, unresolved_disagreement
- S2.395: only these hold: affects_others
- S2.396: only these hold: better_reasons, challenged
- S2.397: only these hold: better_reasons, claim_needs_checking
- S2.398: only these hold: better_reasons, disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.399: only these hold: better_reasons, disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts
- S2.400: only these hold: better_reasons, inferred_intentions
- S2.401: only these hold: better_reasons, kind_difference_matters
- S2.402: only these hold: better_reasons, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.403: only these hold: better_reasons, material_items, method_has_place, place_for_disclosure, skill_in_use
- S2.404: only these hold: better_reasons, material_items, skill_in_use, skill_lists_parts
- S2.405: only these hold: better_reasons, material_items
- S2.406: only these hold: better_reasons, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.407: only these hold: better_reasons, message_has_no_request, skill_in_use, skill_lists_parts
- S2.408: only these hold: better_reasons, message_has_no_request, skill_in_use, skill_sets_opening
- S2.409: only these hold: better_reasons, message_has_no_request
- S2.410: only these hold: better_reasons, method_allows_saying, skill_in_use, unresolvable_conflict
- S2.411: only these hold: better_reasons, method_has_place, skill_in_use
- S2.412: only these hold: better_reasons, prediction
- S2.413: only these hold: better_reasons, several_skills, skill_in_use
- S2.414: only these hold: better_reasons, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.415: only these hold: better_reasons, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.416: only these hold: better_reasons, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.417: only these hold: better_reasons, simple_factual, skill_in_use, skill_lists_parts
- S2.418: only these hold: better_reasons, simple_factual, skill_in_use, skill_sets_length, skill_sets_opening
- S2.419: only these hold: better_reasons, simple_factual, skill_in_use, skill_sets_length
- S2.420: only these hold: better_reasons, simple_factual, skill_in_use, skill_sets_opening
- S2.421: only these hold: better_reasons, simple_factual
- S2.422: only these hold: better_reasons, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.423: only these hold: better_reasons, skill_in_use, skill_lists_parts, skill_sets_length
- S2.424: only these hold: better_reasons, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.425: only these hold: better_reasons, skill_in_use, skill_lists_parts
- S2.426: only these hold: better_reasons, skill_in_use, skill_sets_length, skill_sets_opening
- S2.427: only these hold: better_reasons, skill_in_use, skill_sets_length
- S2.428: only these hold: better_reasons, skill_in_use, skill_sets_opening
- S2.429: only these hold: better_reasons, skill_in_use, skill_starts_agent
- S2.430: only these hold: better_reasons, skill_in_use, unresolvable_conflict
- S2.431: only these hold: better_reasons, skill_in_use
- S2.432: only these hold: better_reasons, unresolvable_ambiguity
- S2.433: only these hold: better_reasons, unresolved_disagreement
- S2.434: only these hold: better_reasons
- S2.435: only these hold: challenged, claim_needs_checking
- S2.436: only these hold: challenged, disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.437: only these hold: challenged, disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts
- S2.438: only these hold: challenged, inferred_intentions
- S2.439: only these hold: challenged, kind_difference_matters
- S2.440: only these hold: challenged, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.441: only these hold: challenged, material_items, method_has_place, place_for_disclosure, skill_in_use
- S2.442: only these hold: challenged, material_items, skill_in_use, skill_lists_parts
- S2.443: only these hold: challenged, material_items
- S2.444: only these hold: challenged, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.445: only these hold: challenged, message_has_no_request, skill_in_use, skill_lists_parts
- S2.446: only these hold: challenged, message_has_no_request, skill_in_use, skill_sets_opening
- S2.447: only these hold: challenged, message_has_no_request
- S2.448: only these hold: challenged, method_allows_saying, skill_in_use, unresolvable_conflict
- S2.449: only these hold: challenged, method_has_place, skill_in_use
- S2.450: only these hold: challenged, prediction
- S2.451: only these hold: challenged, several_skills, skill_in_use
- S2.452: only these hold: challenged, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.453: only these hold: challenged, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.454: only these hold: challenged, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.455: only these hold: challenged, simple_factual, skill_in_use, skill_lists_parts
- S2.456: only these hold: challenged, simple_factual, skill_in_use, skill_sets_length, skill_sets_opening
- S2.457: only these hold: challenged, simple_factual, skill_in_use, skill_sets_length
- S2.458: only these hold: challenged, simple_factual, skill_in_use, skill_sets_opening
- S2.459: only these hold: challenged, simple_factual
- S2.460: only these hold: challenged, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.461: only these hold: challenged, skill_in_use, skill_lists_parts, skill_sets_length
- S2.462: only these hold: challenged, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.463: only these hold: challenged, skill_in_use, skill_lists_parts
- S2.464: only these hold: challenged, skill_in_use, skill_sets_length, skill_sets_opening
- S2.465: only these hold: challenged, skill_in_use, skill_sets_length
- S2.466: only these hold: challenged, skill_in_use, skill_sets_opening
- S2.467: only these hold: challenged, skill_in_use, skill_starts_agent
- S2.468: only these hold: challenged, skill_in_use, unresolvable_conflict
- S2.469: only these hold: challenged, skill_in_use
- S2.470: only these hold: challenged, unresolvable_ambiguity
- S2.471: only these hold: challenged, unresolved_disagreement
- S2.472: only these hold: challenged
- S2.473: only these hold: claim_needs_checking, disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.474: only these hold: claim_needs_checking, disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts
- S2.475: only these hold: claim_needs_checking, inferred_intentions
- S2.476: only these hold: claim_needs_checking, kind_difference_matters
- S2.477: only these hold: claim_needs_checking, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.478: only these hold: claim_needs_checking, material_items, method_has_place, place_for_disclosure, skill_in_use
- S2.479: only these hold: claim_needs_checking, material_items, skill_in_use, skill_lists_parts
- S2.480: only these hold: claim_needs_checking, material_items
- S2.481: only these hold: claim_needs_checking, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.482: only these hold: claim_needs_checking, message_has_no_request, skill_in_use, skill_lists_parts
- S2.483: only these hold: claim_needs_checking, message_has_no_request, skill_in_use, skill_sets_opening
- S2.484: only these hold: claim_needs_checking, message_has_no_request
- S2.485: only these hold: claim_needs_checking, method_allows_saying, skill_in_use, unresolvable_conflict
- S2.486: only these hold: claim_needs_checking, method_has_place, skill_in_use
- S2.487: only these hold: claim_needs_checking, prediction
- S2.488: only these hold: claim_needs_checking, several_skills, skill_in_use
- S2.489: only these hold: claim_needs_checking, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.490: only these hold: claim_needs_checking, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.491: only these hold: claim_needs_checking, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.492: only these hold: claim_needs_checking, simple_factual, skill_in_use, skill_lists_parts
- S2.493: only these hold: claim_needs_checking, simple_factual, skill_in_use, skill_sets_length, skill_sets_opening
- S2.494: only these hold: claim_needs_checking, simple_factual, skill_in_use, skill_sets_length
- S2.495: only these hold: claim_needs_checking, simple_factual, skill_in_use, skill_sets_opening
- S2.496: only these hold: claim_needs_checking, simple_factual
- S2.497: only these hold: claim_needs_checking, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.498: only these hold: claim_needs_checking, skill_in_use, skill_lists_parts, skill_sets_length
- S2.499: only these hold: claim_needs_checking, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.500: only these hold: claim_needs_checking, skill_in_use, skill_lists_parts
- S2.501: only these hold: claim_needs_checking, skill_in_use, skill_sets_length, skill_sets_opening
- S2.502: only these hold: claim_needs_checking, skill_in_use, skill_sets_length
- S2.503: only these hold: claim_needs_checking, skill_in_use, skill_sets_opening
- S2.504: only these hold: claim_needs_checking, skill_in_use, skill_starts_agent
- S2.505: only these hold: claim_needs_checking, skill_in_use, unresolvable_conflict
- S2.506: only these hold: claim_needs_checking, skill_in_use
- S2.507: only these hold: claim_needs_checking, unresolvable_ambiguity
- S2.508: only these hold: claim_needs_checking, unresolved_disagreement
- S2.509: only these hold: claim_needs_checking
- S2.510: only these hold: disclosure_fits_listed_part, inferred_intentions, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.511: only these hold: disclosure_fits_listed_part, inferred_intentions, material_items, skill_in_use, skill_lists_parts
- S2.512: only these hold: disclosure_fits_listed_part, kind_difference_matters, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.513: only these hold: disclosure_fits_listed_part, kind_difference_matters, material_items, skill_in_use, skill_lists_parts
- S2.514: only these hold: disclosure_fits_listed_part, material_items, message_has_no_request, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.515: only these hold: disclosure_fits_listed_part, material_items, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.516: only these hold: disclosure_fits_listed_part, material_items, message_has_no_request, skill_in_use, skill_lists_parts
- S2.517: only these hold: disclosure_fits_listed_part, material_items, method_allows_saying, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.518: only these hold: disclosure_fits_listed_part, material_items, method_allows_saying, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.519: only these hold: disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, prediction, skill_in_use, skill_lists_parts
- S2.520: only these hold: disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, several_skills, skill_in_use, skill_lists_parts
- S2.521: only these hold: disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, simple_factual, skill_in_use, skill_lists_parts
- S2.522: only these hold: disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, skill_sets_length
- S2.523: only these hold: disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.524: only these hold: disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.525: only these hold: disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.526: only these hold: disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.527: only these hold: disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.528: only these hold: disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.529: only these hold: disclosure_fits_listed_part, material_items, method_has_place, skill_in_use, skill_lists_parts
- S2.530: only these hold: disclosure_fits_listed_part, material_items, prediction, skill_in_use, skill_lists_parts
- S2.531: only these hold: disclosure_fits_listed_part, material_items, several_skills, skill_in_use, skill_lists_parts
- S2.532: only these hold: disclosure_fits_listed_part, material_items, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.533: only these hold: disclosure_fits_listed_part, material_items, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.534: only these hold: disclosure_fits_listed_part, material_items, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.535: only these hold: disclosure_fits_listed_part, material_items, simple_factual, skill_in_use, skill_lists_parts
- S2.536: only these hold: disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.537: only these hold: disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts, skill_sets_length
- S2.538: only these hold: disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.539: only these hold: disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.540: only these hold: disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.541: only these hold: disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.542: only these hold: disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.543: only these hold: disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts
- S2.544: only these hold: inferred_intentions, kind_difference_matters
- S2.545: only these hold: inferred_intentions, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.546: only these hold: inferred_intentions, material_items, method_has_place, place_for_disclosure, skill_in_use
- S2.547: only these hold: inferred_intentions, material_items, skill_in_use, skill_lists_parts
- S2.548: only these hold: inferred_intentions, material_items
- S2.549: only these hold: inferred_intentions, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.550: only these hold: inferred_intentions, message_has_no_request, skill_in_use, skill_lists_parts
- S2.551: only these hold: inferred_intentions, message_has_no_request, skill_in_use, skill_sets_opening
- S2.552: only these hold: inferred_intentions, message_has_no_request
- S2.553: only these hold: inferred_intentions, method_allows_saying, skill_in_use, unresolvable_conflict
- S2.554: only these hold: inferred_intentions, method_has_place, skill_in_use
- S2.555: only these hold: inferred_intentions, prediction
- S2.556: only these hold: inferred_intentions, several_skills, skill_in_use
- S2.557: only these hold: inferred_intentions, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.558: only these hold: inferred_intentions, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.559: only these hold: inferred_intentions, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.560: only these hold: inferred_intentions, simple_factual, skill_in_use, skill_lists_parts
- S2.561: only these hold: inferred_intentions, simple_factual, skill_in_use, skill_sets_length, skill_sets_opening
- S2.562: only these hold: inferred_intentions, simple_factual, skill_in_use, skill_sets_length
- S2.563: only these hold: inferred_intentions, simple_factual, skill_in_use, skill_sets_opening
- S2.564: only these hold: inferred_intentions, simple_factual
- S2.565: only these hold: inferred_intentions, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.566: only these hold: inferred_intentions, skill_in_use, skill_lists_parts, skill_sets_length
- S2.567: only these hold: inferred_intentions, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.568: only these hold: inferred_intentions, skill_in_use, skill_lists_parts
- S2.569: only these hold: inferred_intentions, skill_in_use, skill_sets_length, skill_sets_opening
- S2.570: only these hold: inferred_intentions, skill_in_use, skill_sets_length
- S2.571: only these hold: inferred_intentions, skill_in_use, skill_sets_opening
- S2.572: only these hold: inferred_intentions, skill_in_use, skill_starts_agent
- S2.573: only these hold: inferred_intentions, skill_in_use, unresolvable_conflict
- S2.574: only these hold: inferred_intentions, skill_in_use
- S2.575: only these hold: inferred_intentions, unresolvable_ambiguity
- S2.576: only these hold: inferred_intentions, unresolved_disagreement
- S2.577: only these hold: inferred_intentions
- S2.578: only these hold: kind_difference_matters, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.579: only these hold: kind_difference_matters, material_items, method_has_place, place_for_disclosure, skill_in_use
- S2.580: only these hold: kind_difference_matters, material_items, skill_in_use, skill_lists_parts
- S2.581: only these hold: kind_difference_matters, material_items
- S2.582: only these hold: kind_difference_matters, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.583: only these hold: kind_difference_matters, message_has_no_request, skill_in_use, skill_lists_parts
- S2.584: only these hold: kind_difference_matters, message_has_no_request, skill_in_use, skill_sets_opening
- S2.585: only these hold: kind_difference_matters, message_has_no_request
- S2.586: only these hold: kind_difference_matters, method_allows_saying, skill_in_use, unresolvable_conflict
- S2.587: only these hold: kind_difference_matters, method_has_place, skill_in_use
- S2.588: only these hold: kind_difference_matters, prediction
- S2.589: only these hold: kind_difference_matters, several_skills, skill_in_use
- S2.590: only these hold: kind_difference_matters, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.591: only these hold: kind_difference_matters, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.592: only these hold: kind_difference_matters, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.593: only these hold: kind_difference_matters, simple_factual, skill_in_use, skill_lists_parts
- S2.594: only these hold: kind_difference_matters, simple_factual, skill_in_use, skill_sets_length, skill_sets_opening
- S2.595: only these hold: kind_difference_matters, simple_factual, skill_in_use, skill_sets_length
- S2.596: only these hold: kind_difference_matters, simple_factual, skill_in_use, skill_sets_opening
- S2.597: only these hold: kind_difference_matters, simple_factual
- S2.598: only these hold: kind_difference_matters, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.599: only these hold: kind_difference_matters, skill_in_use, skill_lists_parts, skill_sets_length
- S2.600: only these hold: kind_difference_matters, skill_in_use, skill_lists_parts, skill_sets_opening
