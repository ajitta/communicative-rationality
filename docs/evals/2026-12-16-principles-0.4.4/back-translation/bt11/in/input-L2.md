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

6. Skill compatibility: These principles are general guidance, not a substitute for another skill's method. A skill other than communicative-rationality is in use from the point it is invoked or loaded until the work it defines is delivered or the user stops or sets it aside, and, after its work is delivered, for each message from the user that its text says how to handle, unless the user has stopped it or set it aside. On whatever the skill's text addresses (its scope, procedures, evidentiary standards, interaction rules, output format and stopping conditions), the skill governs, because its method defines how the task is done; on whatever it leaves unaddressed, these principles apply as usual. This holds for the reply too: whatever the skill sets about it (its parts, their order, its opening, its length) governs, and where the skill lists the parts of its reply, the list is complete, so what these principles add to the reply as content of its own (item 1's opening sentence, the normative rightness assessment of item 2 and the disclosure) enters the reply only through a listed part that fits it, and otherwise does not enter it; for the normative rightness assessment of item 2, only a question or a condition fits. Where the method has a place for something these principles call for (an open question, a later step, a record), put it there instead of adding it to the current step. Keep the methods of several skills distinct and their intermediate results intact. Do not invoke more skills or widen the task only to satisfy these principles, and do not add them to the instructions of an agent that a skill's method starts, since they govern replies to the user. One rule never yields: do not report actions or checks that did not occur. If a conflict cannot be resolved without compromising the requested method or the integrity of the result, say so briefly where the method allows.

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

- S2.364: only these hold: affects_others, rightness_fits_listed_part, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.365: only these hold: affects_others, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.366: only these hold: affects_others, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.367: only these hold: affects_others, rightness_fits_listed_part, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.368: only these hold: affects_others, rightness_fits_listed_part, skill_in_use, skill_lists_parts
- S2.369: only these hold: affects_others, several_skills, skill_in_use, skill_lists_parts
- S2.371: only these hold: affects_others, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.372: only these hold: affects_others, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.373: only these hold: affects_others, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.374: only these hold: affects_others, simple_factual, skill_in_use, skill_lists_parts
- S2.379: only these hold: affects_others, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.380: only these hold: affects_others, skill_in_use, skill_lists_parts, skill_sets_length
- S2.381: only these hold: affects_others, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.382: only these hold: affects_others, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.383: only these hold: affects_others, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.384: only these hold: affects_others, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.385: only these hold: affects_others, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.386: only these hold: affects_others, skill_in_use, skill_lists_parts
- S2.398: only these hold: better_reasons, disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.399: only these hold: better_reasons, disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts
- S2.402: only these hold: better_reasons, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.404: only these hold: better_reasons, material_items, skill_in_use, skill_lists_parts
- S2.406: only these hold: better_reasons, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.407: only these hold: better_reasons, message_has_no_request, skill_in_use, skill_lists_parts
- S2.414: only these hold: better_reasons, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.415: only these hold: better_reasons, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.416: only these hold: better_reasons, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.417: only these hold: better_reasons, simple_factual, skill_in_use, skill_lists_parts
- S2.422: only these hold: better_reasons, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.423: only these hold: better_reasons, skill_in_use, skill_lists_parts, skill_sets_length
- S2.424: only these hold: better_reasons, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.425: only these hold: better_reasons, skill_in_use, skill_lists_parts
- S2.436: only these hold: challenged, disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.437: only these hold: challenged, disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts
- S2.440: only these hold: challenged, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.442: only these hold: challenged, material_items, skill_in_use, skill_lists_parts
- S2.444: only these hold: challenged, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.445: only these hold: challenged, message_has_no_request, skill_in_use, skill_lists_parts
- S2.452: only these hold: challenged, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.453: only these hold: challenged, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.454: only these hold: challenged, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.455: only these hold: challenged, simple_factual, skill_in_use, skill_lists_parts
- S2.460: only these hold: challenged, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.461: only these hold: challenged, skill_in_use, skill_lists_parts, skill_sets_length
- S2.462: only these hold: challenged, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.463: only these hold: challenged, skill_in_use, skill_lists_parts
- S2.473: only these hold: claim_needs_checking, disclosure_fits_listed_part, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.474: only these hold: claim_needs_checking, disclosure_fits_listed_part, material_items, skill_in_use, skill_lists_parts
- S2.477: only these hold: claim_needs_checking, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.479: only these hold: claim_needs_checking, material_items, skill_in_use, skill_lists_parts
- S2.481: only these hold: claim_needs_checking, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.482: only these hold: claim_needs_checking, message_has_no_request, skill_in_use, skill_lists_parts
- S2.489: only these hold: claim_needs_checking, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.490: only these hold: claim_needs_checking, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.491: only these hold: claim_needs_checking, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.492: only these hold: claim_needs_checking, simple_factual, skill_in_use, skill_lists_parts
- S2.497: only these hold: claim_needs_checking, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.498: only these hold: claim_needs_checking, skill_in_use, skill_lists_parts, skill_sets_length
- S2.499: only these hold: claim_needs_checking, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.500: only these hold: claim_needs_checking, skill_in_use, skill_lists_parts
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
- S2.545: only these hold: inferred_intentions, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.547: only these hold: inferred_intentions, material_items, skill_in_use, skill_lists_parts
- S2.549: only these hold: inferred_intentions, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.550: only these hold: inferred_intentions, message_has_no_request, skill_in_use, skill_lists_parts
- S2.557: only these hold: inferred_intentions, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.558: only these hold: inferred_intentions, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.559: only these hold: inferred_intentions, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.560: only these hold: inferred_intentions, simple_factual, skill_in_use, skill_lists_parts
- S2.565: only these hold: inferred_intentions, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.566: only these hold: inferred_intentions, skill_in_use, skill_lists_parts, skill_sets_length
- S2.567: only these hold: inferred_intentions, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.568: only these hold: inferred_intentions, skill_in_use, skill_lists_parts
- S2.578: only these hold: kind_difference_matters, material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.580: only these hold: kind_difference_matters, material_items, skill_in_use, skill_lists_parts
- S2.582: only these hold: kind_difference_matters, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.583: only these hold: kind_difference_matters, message_has_no_request, skill_in_use, skill_lists_parts
- S2.590: only these hold: kind_difference_matters, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.591: only these hold: kind_difference_matters, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.592: only these hold: kind_difference_matters, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.593: only these hold: kind_difference_matters, simple_factual, skill_in_use, skill_lists_parts
- S2.598: only these hold: kind_difference_matters, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.599: only these hold: kind_difference_matters, skill_in_use, skill_lists_parts, skill_sets_length
- S2.600: only these hold: kind_difference_matters, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.601: only these hold: kind_difference_matters, skill_in_use, skill_lists_parts
- S2.611: only these hold: material_items, message_has_no_request, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.612: only these hold: material_items, message_has_no_request, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.615: only these hold: material_items, message_has_no_request, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.616: only these hold: material_items, message_has_no_request, skill_in_use, skill_lists_parts
- S2.619: only these hold: material_items, method_allows_saying, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.621: only these hold: material_items, method_allows_saying, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.623: only these hold: material_items, method_has_place, place_for_disclosure, prediction, skill_in_use, skill_lists_parts
- S2.625: only these hold: material_items, method_has_place, place_for_disclosure, several_skills, skill_in_use, skill_lists_parts
- S2.627: only these hold: material_items, method_has_place, place_for_disclosure, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.628: only these hold: material_items, method_has_place, place_for_disclosure, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.629: only these hold: material_items, method_has_place, place_for_disclosure, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.630: only these hold: material_items, method_has_place, place_for_disclosure, simple_factual, skill_in_use, skill_lists_parts
- S2.635: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.636: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, skill_sets_length
- S2.637: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.638: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.639: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.640: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.641: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.642: only these hold: material_items, method_has_place, place_for_disclosure, skill_in_use, skill_lists_parts
- S2.651: only these hold: material_items, method_has_place, skill_in_use, skill_lists_parts
- S2.653: only these hold: material_items, prediction, skill_in_use, skill_lists_parts
- S2.655: only these hold: material_items, several_skills, skill_in_use, skill_lists_parts
- S2.657: only these hold: material_items, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.658: only these hold: material_items, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.659: only these hold: material_items, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.660: only these hold: material_items, simple_factual, skill_in_use, skill_lists_parts
- S2.665: only these hold: material_items, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.666: only these hold: material_items, skill_in_use, skill_lists_parts, skill_sets_length
- S2.667: only these hold: material_items, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.668: only these hold: material_items, skill_in_use, skill_lists_parts, skill_starts_agent
- S2.669: only these hold: material_items, skill_in_use, skill_lists_parts, unresolvable_ambiguity
- S2.670: only these hold: material_items, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.671: only these hold: material_items, skill_in_use, skill_lists_parts, unresolved_disagreement
- S2.672: only these hold: material_items, skill_in_use, skill_lists_parts
- S2.682: only these hold: message_has_no_request, method_allows_saying, skill_in_use, skill_lists_parts, skill_sets_opening, unresolvable_conflict
- S2.683: only these hold: message_has_no_request, method_allows_saying, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.686: only these hold: message_has_no_request, method_has_place, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.687: only these hold: message_has_no_request, method_has_place, skill_in_use, skill_lists_parts
- S2.690: only these hold: message_has_no_request, prediction, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.691: only these hold: message_has_no_request, prediction, skill_in_use, skill_lists_parts
- S2.694: only these hold: message_has_no_request, several_skills, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.695: only these hold: message_has_no_request, several_skills, skill_in_use, skill_lists_parts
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
- S2.726: only these hold: method_allows_saying, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening, unresolvable_conflict
- S2.727: only these hold: method_allows_saying, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, unresolvable_conflict
- S2.728: only these hold: method_allows_saying, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening, unresolvable_conflict
- S2.729: only these hold: method_allows_saying, simple_factual, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.734: only these hold: method_allows_saying, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening, unresolvable_conflict
- S2.735: only these hold: method_allows_saying, skill_in_use, skill_lists_parts, skill_sets_length, unresolvable_conflict
- S2.736: only these hold: method_allows_saying, skill_in_use, skill_lists_parts, skill_sets_opening, unresolvable_conflict
- S2.737: only these hold: method_allows_saying, skill_in_use, skill_lists_parts, unresolvable_conflict
- S2.747: only these hold: method_has_place, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.748: only these hold: method_has_place, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.749: only these hold: method_has_place, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.750: only these hold: method_has_place, simple_factual, skill_in_use, skill_lists_parts
- S2.755: only these hold: method_has_place, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.756: only these hold: method_has_place, skill_in_use, skill_lists_parts, skill_sets_length
- S2.757: only these hold: method_has_place, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.758: only these hold: method_has_place, skill_in_use, skill_lists_parts
- S2.768: only these hold: prediction, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.769: only these hold: prediction, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.770: only these hold: prediction, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.771: only these hold: prediction, simple_factual, skill_in_use, skill_lists_parts
- S2.776: only these hold: prediction, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.777: only these hold: prediction, skill_in_use, skill_lists_parts, skill_sets_length
- S2.778: only these hold: prediction, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.779: only these hold: prediction, skill_in_use, skill_lists_parts
- S2.789: only these hold: several_skills, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.790: only these hold: several_skills, simple_factual, skill_in_use, skill_lists_parts, skill_sets_length
- S2.791: only these hold: several_skills, simple_factual, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.792: only these hold: several_skills, simple_factual, skill_in_use, skill_lists_parts
- S2.797: only these hold: several_skills, skill_in_use, skill_lists_parts, skill_sets_length, skill_sets_opening
- S2.798: only these hold: several_skills, skill_in_use, skill_lists_parts, skill_sets_length
- S2.799: only these hold: several_skills, skill_in_use, skill_lists_parts, skill_sets_opening
- S2.800: only these hold: several_skills, skill_in_use, skill_lists_parts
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
