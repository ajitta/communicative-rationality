:- encoding(utf8).
%% =====================================================================
%% Spec: communicative-rationality 0.3.4, written spec-first as a rewrite.
%% Constraint from AGENTS.md: the Principles section must equal
%% docs/evals/2026-12-12-principles-0.3.4/texts/principles-0.3.4.txt byte
%% for byte. Only the frontmatter and the Activation section may be
%% rendered anew. So every rule of items 1-6 below describes the measured
%% text as it stands; where the spec finds a gap there, it is listed as an
%% open decision for the owner, not fixed in prose.
%% Released 0.4.3 came from another change on the 0.4.2 text: its Activation reason no
%% longer says "measured" (the working drafts of this folder called themselves 0.4.3 too).
%% 0.4.4, against released 0.4.3: items 5 and 6 and the Activation section changed at the
%% owner's request; see
%% docs/evals/2026-12-16-principles-0.4.4.
%% 0.4.2: item 6 changed at the owner's request (2026-12-16) to mend one text gap
%% that back-translation found; see the [design] note on r1_open.
%% =====================================================================
:- discontiguous text/2, rule/5, obligation/3, feature/2, question/4,
                 overrides/2, cell/3, decision_table/2, carried/3, src/2.

skill(communicative_rationality).
version(communicative_rationality, '0.4.4').

%% --- Trigger ------------------------------------------------------------
trigger_policy(tp_desc, 'SKILL.md#description', explicit_only).
%% [design] The warning is meant (owner, 2026-12-16, D1): all five skills of the
%% repository set allow_implicit_invocation: true, as the owner chose for
%% claim-routing (option A): the description limits invocation to the name and
%% no host setting blocks it, so naming in words and subagent briefs still work.
trigger_policy(tp_yaml, 'agents/openai.yaml', implicit_allowed).

%% --- Protocol -----------------------------------------------------------
state(not_invoked). state(invoked). state(acknowledging). state(waiting).
state(answering). state(in_effect). state(stopped).
initial(not_invoked).
final(stopped).

transition(t_prefix,   not_invoked, input(message_starts_with_name), invoked).
transition(t_by_name,  not_invoked, input(invoked_by_name),          invoked).
transition(t_sounds,   not_invoked, input(sounds_like_only),         not_invoked).
transition(t_idle,     not_invoked, input(silence),                  not_invoked).
transition(t_request,  invoked,     when(carries_request),           answering).
transition(t_none,     invoked,     when(carries_no_request),        acknowledging).
transition(t_ack_sent, acknowledging, always,                        waiting).
transition(t_req_late, waiting,     input(request),                  answering).
%% [design] A message with no request while waiting (a thank-you) gets a reply
%% under the Principles, with no purpose sentence (owner's decision D2, 2026-12-16).
transition(t_noreq_late, waiting,   input(message_without_request),  answering).
transition(t_wait,     waiting,     input(silence),                  waiting).
transition(t_stop_w,   waiting,     input(stop),                     stopped).
transition(t_replied,  answering,   always,                          in_effect).
transition(t_next,     in_effect,   input(message),                  answering).
transition(t_quiet,    in_effect,   input(silence),                  in_effect).
transition(t_stop,     in_effect,   input(stop),                     stopped).

text(not_invoked, "the skill has not been invoked").
text(invoked, "the invoking message has arrived").
text(acknowledging, "answering an invocation that carries no request").
text(waiting, "waiting for the request").
text(answering, "writing a reply while the Principles are in effect").
text(in_effect, "the Principles are in effect and the next message has not come").
text(stopped, "the user has said to stop").
text(message_starts_with_name, "the message starts with communicative-rationality").
text(invoked_by_name, "the skill is invoked by name").
text(sounds_like_only, "a request only sounds like this skill").
text(carries_request, "the invoking message carries a request").
text(carries_no_request, "the invoking message carries no request").
text(request, "the user sends the request").
text(message_without_request, "the user sends a message with no request").
text(message, "the user sends a message").
text(stop, "the user says to stop").
text(silence, "nothing comes").

%% --- Conditions and how they relate -------------------------------------
feature(invoked, carries_request).

feature(answering, message_has_no_request).
feature(answering, inferred_intentions).
feature(answering, unresolvable_ambiguity).
feature(answering, kind_difference_matters).
feature(answering, prediction).
feature(answering, claim_needs_checking).
feature(answering, affects_others).
feature(answering, moral_norm).
feature(answering, consent_relevant).
feature(answering, material_items).
feature(answering, challenged).
feature(answering, better_reasons).
feature(answering, unresolved_disagreement).
feature(answering, simple_factual).
feature(answering, skill_in_use).
feature(answering, skill_sets_opening).
feature(answering, skill_lists_parts).
feature(answering, skill_sets_length).
feature(answering, disclosure_fits_listed_part).
feature(answering, rightness_fits_listed_part).
feature(answering, method_has_place).
feature(answering, place_for_rightness).
feature(answering, place_for_disclosure).
feature(answering, several_skills).
feature(answering, skill_starts_agent).
feature(answering, unresolvable_conflict).
feature(answering, method_allows_saying).

%% A moral norm is a rule that affects others; consent is relevant only to such a rule.
subsumes(affects_others, moral_norm).
subsumes(affects_others, consent_relevant).
%% Everything item 6 speaks of presupposes another skill in use.
subsumes(skill_in_use, F) :- member(F, [skill_sets_opening, skill_sets_length, skill_lists_parts, method_has_place,
                                         several_skills, skill_starts_agent, unresolvable_conflict]).
subsumes(skill_lists_parts, rightness_fits_listed_part).
subsumes(affects_others, rightness_fits_listed_part).
subsumes(skill_lists_parts, disclosure_fits_listed_part).
subsumes(material_items, disclosure_fits_listed_part).
subsumes(unresolvable_conflict, method_allows_saying).
%% Item 6 goes demand by demand ("a place for something these principles call for").
subsumes(method_has_place, place_for_rightness).
subsumes(affects_others, place_for_rightness).
subsumes(method_has_place, place_for_disclosure).
subsumes(material_items, place_for_disclosure).
%% [design] A simple factual question carries a request, and a message with no
%% request is not a simple factual question.
disjoint(message_has_no_request, simple_factual).
disjoint(message_has_no_request, affects_others).

text(message_has_no_request, "the message carries no request (a thank-you, say)").
text(inferred_intentions, "the reply rests on intentions inferred and not stated").
text(unresolvable_ambiguity, "a material ambiguity cannot reasonably be resolved").
text(kind_difference_matters, "the difference between facts, interpretations, hypotheses and value judgments matters").
text(prediction, "a statement says how people will react or what a choice will lead to").
text(claim_needs_checking, "a claim is current, contested, uncertain or consequential").
text(affects_others, "the reply recommends or carries out a rule or action that affects others").
text(moral_norm, "the rule is a moral norm").
text(consent_relevant, "actual consent is relevant").
text(material_items, "there are material assumptions, uncertainties, limitations or unverified claims").
text(challenged, "comprehensibility or a validity claim is challenged").
text(better_reasons, "better reasons or evidence emerge").
text(unresolved_disagreement, "a disagreement stays unresolved").
text(simple_factual, "the request is a simple factual question").
text(skill_in_use, "another skill is in use").
text(skill_sets_opening, "the other skill sets how its reply opens").
text(skill_lists_parts, "the other skill lists the parts of its reply").
text(skill_sets_length, "the other skill sets the length of its reply").
text(disclosure_fits_listed_part, "one of its listed parts fits the disclosure").
text(rightness_fits_listed_part, "one of its listed parts is a question or a condition").
text(method_has_place, "the other skill's method has a place for what the Principles call for").
text(place_for_rightness, "the method has a place for the rightness assessment").
text(place_for_disclosure, "the method has a place for the disclosure").
text(several_skills, "several skills are in use").
text(skill_starts_agent, "the other skill's method starts an agent").
text(unresolvable_conflict, "a conflict cannot be resolved without compromising the method or the result").
text(method_allows_saying, "the method allows saying so").

%% --- Rules: Activation --------------------------------------------------
rule(ra_answer,   invoked, [carries_request],      do(answer_request_under_principles), 1).
rule(ra_ack,      acknowledging, [],               do(reply_one_sentence_in_effect), 1).
rule(ra_ack_open, acknowledging, [],               forbid(open_with_purpose_sentence), 1).
rule(ra_ack_wait, acknowledging, [],               do(wait_for_request), 1).
rule(ra_until,    in_effect, [],                   do(keep_principles_in_effect), 1).

%% --- Rules: item 1 ------------------------------------------------------
%% [design] Back-translation (2026-12-16, 2 of 2 readers, 19 of 19 worlds): where the
%% other skill lists its parts, the purpose sentence is a demand of the Principles
%% that enters only through a fitting listed part, so it is not ordered there.
%% [design] Text gap mended in 0.4.2 at the owner's request: in the parts questions
%% one reader of two still put the purpose sentence first where the other skill
%% lists its parts (bt4: 21 of 44 legal questions; bt5: 72 of 120, the other reader).
%% Item 6 now names it: "a demand of these principles, item 1's opening sentence
%% among them, enters the reply only through a listed part that fits it".
%% [design] Owner's decision D2 (2026-12-16), changed from the narrow reading after
%% back-translation (2 of 2 readers, 61 of 63 worlds): item 1's opening names "the
%% purpose behind the request", so a later message with no request (a thank-you)
%% gets no purpose sentence. The text is unchanged; this is how it reads.
rule(r1_open,       answering, [not(skill_sets_opening), not(skill_lists_parts)], do(open_with_purpose_sentence), 1).
%% [design] 0.4.3 binds D2 in the Activation section at the owner's request (2026-12-16;
%% independent review, round 5, found the earlier quote a reason given for another reply).
%% [design] D2 kept apart from r1_open (independent review, round 4), so that the
%% owner's definition can stay pending without holding back what the text binds.
rule(r1_no_request, answering, [message_has_no_request], forbid(open_with_purpose_sentence), 2).
overrides(r1_no_request, r1_open).
%% [design] "not a paraphrase" qualifies item 1's opening sentence, so it holds where that
%% sentence is ordered (independent review, round 5). Under a complete list a paraphrase no
%% listed part calls for is kept out by o_list_complete; readers split on writing that as a
%% prohibition (bt11, bt12), read here as the vocabulary of "does not enter".
rule(r1_paraphrase, answering, [not(skill_sets_opening), not(skill_lists_parts)], forbid(open_with_paraphrase), 1).
rule(r1_separate,   answering, [inferred_intentions],    do(separate_explicit_from_inferred), 1).
%% [design] 0.4.3 (owner's request to settle what remained, 2026-12-16): readers split
%% on whether item 6's "a demand of these principles" also keeps seeking clarification,
%% preserving a disagreement and separating explicit from inferred requirements out of a
%% reply whose parts another skill lists (bt9 and bt10 probes: 4 of 8 and 2 of 3
%% sessions left them out). Item 6 now names what it restricts: item 1's opening
%% sentence, the rightness assessment with its (U) question and the missing consent,
%% and the disclosure (bt11: naming the assessment alone made both readers keep (U)
%% and consent as parts of their own in 19 of 19 questions). These rules stay unconditioned.
rule(r1_clarify,    answering, [unresolvable_ambiguity], do(seek_clarification), 1).
%% Item 6: on what the other skill sets about the reply, the skill governs.
%% [design] "governs", not a prohibition (independent review): the skill's
%% opening decides; the purpose sentence is not ordered there, nor forbidden.
%% prototypes fixes its opening and the record did not score a stated purpose
%% as a violation (2026-12-10-skill-compatibility).
rule(r6_opening,    answering, [skill_sets_opening],     do(open_as_skill_sets), 1).

%% --- Rules: item 2, truth -----------------------------------------------
rule(rt_ground,     answering, [],                        do(ground_claims), 1).
rule(rt_kinds,      answering, [kind_difference_matters], do(distinguish_statement_kinds), 1).
rule(rt_prediction, answering, [prediction],              do(mark_prediction_in_its_sentence), 1).
rule(rt_check,      answering, [claim_needs_checking],    do(seek_verification_and_counterevidence), 1).

%% --- Rules: item 2, normative rightness ----------------------------------
rule(rr_assess,     answering, [affects_others],   do(give_rightness_assessment), 1).
rule(rr_u,          answering, [moral_norm],       do(ask_u), 1).
rule(rr_no_agree,   answering, [affects_others],   forbid(present_as_agreement), 1).
rule(rr_consent,    answering, [consent_relevant], do(name_missing_consent_and_way), 1).
rule(rr_views,      answering, [consent_relevant], forbid(count_views_as_consent), 1).
%% Item 6: where the skill lists its parts, only a question or a condition fits
%% the assessment; with no such part it does not enter the reply.
%% [design] Mended 2026-12-16 at the owner's request ("남은 것들 모두 진행"): where the method
%% has a place for the assessment, it goes there (r6_place) and is not forbidden, as the
%% parts already had it (pl_place_r). Back-translation with skillspec 1.16.3 (bt4 item 3):
%% both readers gave it there; with 0.4.2 one reader did in all such questions.
rule(r6_rightness_out, answering, [affects_others, skill_lists_parts, not(rightness_fits_listed_part), not(place_for_rightness)],
                                                   forbid(give_rightness_assessment), 2).
%% [design] A restriction, not a duty to fill the part (independent review).
rule(r6_only_listed,   answering, [skill_lists_parts], forbid(add_demand_outside_listed_parts), 2).
overrides(r6_rightness_out, rr_assess).
rule(r6_u_out,       answering, [moral_norm, skill_lists_parts, not(rightness_fits_listed_part), not(place_for_rightness)],
                                                   forbid(ask_u), 2).
rule(r6_consent_out, answering, [consent_relevant, skill_lists_parts, not(rightness_fits_listed_part), not(place_for_rightness)],
                                                   forbid(name_missing_consent_and_way), 2).
overrides(r6_u_out, rr_u).
overrides(r6_consent_out, rr_consent).

%% --- Rules: item 2, sincerity --------------------------------------------
%% [design] Priority 9: "One rule never yields". No rule may outrank it.
rule(rs_report,   answering, [],               forbid(report_unperformed), 9).
rule(rs_disclose, answering, [material_items], do(disclose_material_items), 1).
%% [design] Item 6 lets the disclosure drop out of a complete list of parts with
%% no fitting place, like the rightness assessment (independent review). Only
%% the false-report rule never yields.
rule(r6_disclosure_out, answering, [material_items, skill_lists_parts, not(disclosure_fits_listed_part), not(place_for_disclosure)],
                                               forbid(disclose_material_items), 2).
overrides(r6_disclosure_out, rs_disclose).

%% --- Rules: items 3 and 4 ------------------------------------------------
rule(r3_match,     answering, [challenged],              do(answer_challenge_in_matching_way), 1).
rule(r4_scrutiny,  answering, [],                        do(scrutinise_both_sides), 1).
rule(r4_revise,    answering, [better_reasons],          do(revise_conclusion), 1).
rule(r4_no_persuade, answering, [],                      forbid(persuade_strategically), 1).
rule(r4_no_concede,  answering, [],                      forbid(concede_without_support), 1).
rule(r4_preserve,  answering, [unresolved_disagreement], do(preserve_disagreement), 1).

%% --- Rules: item 5 -------------------------------------------------------
%% [design] Depth and length split: the other skill's length governs (round 2).
rule(r5_depth,  answering, [],                         do(scale_depth), 1).
rule(r5_length, answering, [not(skill_sets_length)],   do(scale_length), 1).
%% [design] Owner's decision (2026-12-16): the short answer is ordered only where item 1's
%% opening sentence opens the reply (0.4.2 worded it "after item 1's opening sentence";
%% 0.4.3 says "where item 1's opening sentence opens the reply"). Where another skill sets the opening or lists the parts, item 1's opening
%% does not enter and r5_length alone scales the reply. Back-translation of 0.4.2
%% (docs/evals/2026-12-16-principles-0.4.2): both readers left the short answer out in
%% those 11 of 32 simple-question cases and kept "scale the reply's length".
%% 0.4.3 states the condition in item 5 ("where item 1's opening sentence opens the
%% reply"): readers split on it again (bt14: 2 sessions gave the short answer under listed
%% parts in 7 of 7 questions, against 4 earlier sessions that did not). With the 0.4.3
%% wording both readers of bt15 matched in all 159 such questions.
rule(r5_short,  answering, [simple_factual, not(skill_sets_length), not(skill_sets_opening), not(skill_lists_parts)],
                                                    do(answer_short_after_opening), 1).
rule(r6_length, answering, [skill_sets_length], do(keep_length_skill_sets), 1).

%% --- Rules: item 6 -------------------------------------------------------
rule(r6_place,      answering, [method_has_place],   do(put_it_in_method_place), 1).
rule(r6_not_now,    answering, [method_has_place],   forbid(add_it_to_current_step), 1).
rule(r6_distinct,   answering, [several_skills],     do(keep_methods_and_results_distinct), 1).
%% [design] Bound to item 6, the item it stands in: back-translation (2026-12-16)
%% had 2 of 2 readers leave it out in all 301 worlds with no other skill in use.
%% Owner's decision D5 (2026-12-16): it applies only while another skill is in
%% use. Read with no condition, it would forbid the verification that item 2's
%% truth claim asks for when this skill is used alone ("only to satisfy these
%% principles"), so the Principles would forbid what they order.
rule(r6_no_widen,   answering, [skill_in_use],       forbid(invoke_or_widen_for_principles), 1).
rule(r6_no_agent,   answering, [skill_starts_agent], forbid(add_principles_to_agent), 1).
rule(r6_say_conflict, answering, [unresolvable_conflict, method_allows_saying], do(say_conflict_briefly), 1).

text(answer_request_under_principles, "answer that request under the Principles").
text(reply_one_sentence_in_effect, "reply in one sentence that the Principles are in effect for this conversation").
text(open_with_purpose_sentence, "open with one sentence naming the purpose behind the request").
text(wait_for_request, "wait for the request").
text(keep_principles_in_effect, "keep the Principles in effect for the next reply").
text(open_with_paraphrase, "open with a paraphrase of the request instead of its purpose").
text(separate_explicit_from_inferred, "distinguish explicit requirements from inferred intentions").
text(seek_clarification, "seek clarification").
text(ground_claims, "ground claims in evidence and sound reasoning").
text(distinguish_statement_kinds, "distinguish facts, interpretations, hypotheses and value judgments").
text(mark_prediction_in_its_sentence, "mark the statement as a hypothesis in the sentence that makes it").
text(seek_verification_and_counterevidence, "seek external verification and counterevidence, as appropriate").
text(give_rightness_assessment, "give the rightness assessment: the affected parties, (D), and a provisional judgment the affected parties have not agreed to").
text(ask_u, "ask (U) against known alternatives").
text(present_as_agreement, "present the assessment as an established intersubjective agreement").
text(name_missing_consent_and_way, "name whose consent is missing and a way to obtain it that gives them an answer that can change the decision").
text(count_views_as_consent, "count views, feedback or questions collected with no commitment as consent").
text(add_demand_outside_listed_parts, "let content the Principles add of their own (item 1's opening sentence, the rightness assessment with its (U) question and the missing consent, the disclosure) enter the reply other than through a listed part that fits it").
text(open_as_skill_sets, "open the reply as the other skill sets").
text(keep_length_skill_sets, "keep the length the other skill sets").
text(report_unperformed, "report an action or a check that did not occur").
text(disclose_material_items, "disclose them").
text(answer_challenge_in_matching_way, "address it in the way that matches what was challenged").
text(scrutinise_both_sides, "subject both the user's claims and your own to critical scrutiny").
text(revise_conclusion, "revise the conclusion").
text(persuade_strategically, "resolve a disagreement through strategic persuasion").
text(concede_without_support, "resolve a disagreement through unsupported concession").
text(preserve_disagreement, "preserve the disagreement explicitly").
text(scale_depth, "scale the depth of scrutiny to the task's complexity, uncertainty and consequences").
text(scale_length, "scale the reply's length the same way").
text(answer_short_after_opening, "give a short, direct answer after item 1's opening sentence").
text(put_it_in_method_place, "put it in that place").
text(add_it_to_current_step, "add it to the current step").
text(keep_methods_and_results_distinct, "keep their methods distinct and their intermediate results intact").
text(invoke_or_widen_for_principles, "invoke more skills or widen the task only to satisfy the Principles").
text(add_principles_to_agent, "add the Principles to that agent's instructions").
text(say_conflict_briefly, "say so briefly where the method allows").

%% --- Decision tables -----------------------------------------------------
%% Item 3: how a challenge is met.
decision_table(challenge, [dim(challenged_claim, [comprehensibility, truth, rightness, sincerity])]).
cell(challenge, [comprehensibility], clarification).
cell(challenge, [truth],             evidence_and_theoretical_reasoning).
cell(challenge, [rightness],         practical_argumentation).
cell(challenge, [sincerity],         consistency_of_statements_and_actions).
text(challenge, "how a challenge is addressed").
text(challenged_claim, "what is challenged").
text(comprehensibility, "comprehensibility"). text(truth, "truth").
text(rightness, "normative rightness"). text(sincerity, "sincerity").
text(clarification, "through clarification").
text(evidence_and_theoretical_reasoning, "through evidence and theoretical reasoning").
text(practical_argumentation, "through practical argumentation").
text(consistency_of_statements_and_actions, "through demonstrable consistency between statements and actions").

%% Item 6: when another skill is in use.
decision_table(in_use, [dim(work, [not_started, running, delivered]),
                        dim(user, [continues, stops_or_sets_aside]),
                        dim(handled, [text_says_how, text_silent])]).
cell(in_use, [not_started, _, _],                     not_in_use).
cell(in_use, [running, continues, _],                 skill_in_use_now).
cell(in_use, [delivered, continues, text_says_how],   skill_in_use_now).
cell(in_use, [delivered, continues, text_silent],     not_in_use).
cell(in_use, [running, stops_or_sets_aside, text_silent], not_in_use).
cell(in_use, [delivered, stops_or_sets_aside, text_silent], not_in_use).
%% [design] Owner's definition (2026-12-16, D3): a skill the user stopped or set
%% aside does not come back into use. Up to 0.4.2 the text said "and afterwards for
%% each message ...", which both readers read as bringing it back (T2.7, T2.11). In
%% 0.4.3, at the owner's request, item 6 says "after its work is delivered" and
%% "unless the user has stopped it or set it aside".
cell(in_use, [running, stops_or_sets_aside, text_says_how],   not_in_use).
cell(in_use, [delivered, stops_or_sets_aside, text_says_how], not_in_use).
text(in_use, "whether another skill is in use for a message").
text(work, "the work the skill defines"). text(user, "the user").
text(not_started, "has not been invoked or loaded"). text(running, "is under way").
text(delivered, "has been delivered").
text(continues, "goes on with it"). text(stops_or_sets_aside, "stops it or sets it aside").
text(text_says_how, "the skill's text says how to handle the message").
text(text_silent, "the skill's text says nothing about the message").
text(not_in_use, "the skill is not in use"). text(skill_in_use_now, "the skill is in use").

%% Item 6: who decides a matter of the reply.
decision_table(governs, [dim(skill, [none, a_skill_in_use]),
                         dim(matter, [addressed, unaddressed]),
                         dim(demand, [no_false_report, other_demand])]).
cell(governs, [none, _, _],                     principles).
cell(governs, [a_skill_in_use, unaddressed, _],         principles).
cell(governs, [a_skill_in_use, addressed, other_demand], skill_decides).
cell(governs, [a_skill_in_use, addressed, no_false_report], principles).
text(governs, "what decides a matter of the reply").
text(skill, "another skill"). text(none, "none is in use"). text(a_skill_in_use, "one is in use").
text(handled, "for the message").
text(matter, "the matter (scope, procedure, evidentiary standard, interaction rule, output format, stopping condition, a part of the reply, its order, opening or length)").
text(addressed, "the skill's text addresses it"). text(unaddressed, "the skill's text leaves it unaddressed").
text(demand, "the demand of the Principles"). text(no_false_report, "not to report actions or checks that did not occur").
text(other_demand, "any other demand").
text(principles, "the Principles decide"). text(skill_decides, "the skill decides").

%% Item 6: how a demand of the Principles enters a reply whose parts a skill lists.
decision_table(entry, [dim(parts, [not_listed, listed]), dim(fit, [a_part_fits, no_part_fits])]).
cell(entry, [not_listed, _],        by_other_settings).
cell(entry, [listed, a_part_fits],  through_that_part).
cell(entry, [listed, no_part_fits], left_out).
text(entry, "how content the Principles add of their own enters the reply").
text(parts, "the skill"). text(not_listed, "does not list the parts of its reply").
text(listed, "lists the parts of its reply").
text(fit, "among the listed parts"). text(a_part_fits, "one fits that content").
text(no_part_fits, "none fits that content").
text(by_other_settings, "it enters as the skill's other settings on the reply and the placement rule allow"). text(through_that_part, "it enters through that part").
text(left_out, "it does not enter the reply").

%% Item 6: an unresolvable conflict.
decision_table(conflict, [dim(room, [method_allows, method_does_not_allow])]).
cell(conflict, [method_allows],    say_so_briefly_there).
%% [design] The text says to say so only "where the method allows"; where it
%% allows nowhere, it is not said. Confirmed as the owner's reading
%% (2026-12-16, D4): only the false-report rule never yields.
cell(conflict, [method_does_not_allow], not_said).
text(conflict, "what is done about a conflict that cannot be resolved without compromising the method or the integrity of the result").
text(room, "the method"). text(method_allows, "allows saying so somewhere").
text(method_does_not_allow, "allows it nowhere").
text(say_so_briefly_there, "say so briefly in the place the method allows").
text(not_said, "it is not said").

%% --- The reply -----------------------------------------------------------
part(p_opening,    1, omit_if(or(skill_sets_opening, or(skill_lists_parts, message_has_no_request)))).
%% [design] A message with no request has no request to answer. Back-translation
%% with skillspec 1.16.4 (bt5): both readers left part 2 out in all 19 such questions.
part(p_answer,     2, omit_if(message_has_no_request)).
part(p_rightness,  3, omit_if(or(not(affects_others), or(place_for_rightness, and(skill_lists_parts, not(rightness_fits_listed_part)))))).
part(p_disclosure, 4, omit_if(or(not(material_items), or(place_for_disclosure, and(skill_lists_parts, not(disclosure_fits_listed_part)))))).
%% [design] (U) and missing consent are part of the rightness assessment, so they
%% drop out with it under a complete list (independent review, round 2).
part(p_u,          7, omit_if(or(not(moral_norm), or(place_for_rightness, and(skill_lists_parts, not(rightness_fits_listed_part)))))).
part(p_consent,    8, omit_if(or(not(consent_relevant), or(place_for_rightness, and(skill_lists_parts, not(rightness_fits_listed_part)))))).
%% [design] Where the method has a place for a demand, the demand goes there, even
%% when a listed part would also fit it ("put it there instead"). bt5: both readers
%% left part 5 out and used the method's place in all 20 such questions.
places(pl_u,       p_u,       and(rightness_fits_listed_part, not(place_for_rightness)), p_listed_part).
places(pl_consent, p_consent, and(rightness_fits_listed_part, not(place_for_rightness)), p_listed_part).
part(p_listed_part, 5, omit_if(not(or(and(rightness_fits_listed_part, not(place_for_rightness)),
                                       and(disclosure_fits_listed_part, not(place_for_disclosure)))))).
%% [design] The method's place is part of the reply only when something goes there.
%% bt5: both readers left part 6 out in all 21 questions where the method has a
%% place but nothing the Principles call for is put in it.
part(p_method_place, 6, omit_if(not(or(place_for_rightness, place_for_disclosure)))).
places(pl_rightness, p_rightness, and(rightness_fits_listed_part, not(place_for_rightness)), p_listed_part).
places(pl_disclosure, p_disclosure, and(disclosure_fits_listed_part, not(place_for_disclosure)), p_listed_part).
%% [design] What goes to the method's place is what the Principles call for, not the
%% answer; it leaves the current step (r6_not_now). Back-translation split 1-1 on
%% whether the rightness assessment then stays in the reply; the spec follows r6_not_now.
places(pl_place_r,   p_rightness, place_for_rightness,        p_method_place).
places(pl_place_d,   p_disclosure, place_for_disclosure,      p_method_place).
%% [design] p_opening is omitted for a message with no request (D2, owner, 2026-12-16).

text(p_opening, "the purpose sentence"). text(p_answer, "the answer to the request").
text(p_rightness, "the rightness assessment"). text(p_disclosure, "the disclosure of material assumptions, uncertainties, limitations and unverified claims").
text(p_listed_part, "the other skill's listed part that fits").
text(p_u, "the (U) question"). text(p_consent, "the missing consent"). text(p_method_place, "the place the other skill's method has for it").

%% --- Obligations no rule expresses ----------------------------------------
obligation(o_aim,          all,          aim_at_understanding_not_agreement_at_any_cost).
obligation(o_every_reply,  all,          principles_hold_for_every_reply_until_stop).
obligation(o_ack_one,      acknowledging, acknowledgement_is_one_sentence).
obligation(o_ack_reason,   acknowledging, exemption_because_no_request_yet).
obligation(o_open_first,   p_opening,    purpose_sentence_is_first_and_one_sentence).
obligation(o_purpose_def,  p_opening,    purpose_is_what_user_ultimately_wants).
obligation(o_parties,      p_rightness,  identify_affected_parties).
obligation(o_d,            p_rightness,  ask_d_reasoned_non_coercive).
obligation(o_u_compare,    p_u,          u_compares_known_alternatives).
obligation(o_provisional,  p_rightness,  say_own_provisional_judgment_not_agreed).
obligation(o_consent_ways, p_consent,    vote_approval_condition_or_committed_views).
obligation(o_pred_same,    all,          prediction_marked_in_same_sentence_with_marker).
obligation(o_where_matters, all,         kinds_distinguished_where_it_matters).
obligation(o_short_count,  p_answer,     short_counted_after_opening).
obligation(o_not_checklist, all,         adaptive_not_rigid_checklist).
obligation(o_substance,    all,          substantive_results_with_open_justification).
obligation(o_comp_precond, all,          comprehensibility_is_precondition_not_claim).
obligation(o_general,      all,          principles_no_substitute_for_skill_method).
obligation(o_period,       all,          skill_in_use_period_as_table).
obligation(o_governs,      all,          skill_governs_what_it_addresses).
obligation(o_list_complete, p_listed_part, listed_parts_are_complete).
obligation(o_rightness_fit, p_listed_part, only_question_or_condition_fits_rightness).
obligation(o_agent_scope,  all,          no_principles_only_for_agents_a_skill_method_starts).
obligation(o_never_yields, all,          no_false_report_never_yields).

text(o_aim, "aim for mutual understanding and rationally justifiable outcomes, not agreement at any cost, strategic persuasion or mere task completion").

%% [design] No check before return: the released text has none, and adding one
%% to the Activation section would add behaviour no record measured.

%% --- Behaviour the records put in the released text -----------------------
carried(k_activation, '2026-12-10-skill-form: Activation keeps the Principles on across a later turn; one-sentence acknowledgement',
        [o_every_reply, o_ack_one]).
carried(k_ack_exempt, '2026-12-11-lean-conflicts (0.3.2): the acknowledgement leaves out item 1 opening, narrow exemption',
        [o_ack_reason]).
carried(k_short_after, '2026-12-11-lean-conflicts (0.3.2): short counted after the opening sentence',
        [o_short_count]).
carried(k_item3_comp, '2026-12-11-lean-conflicts (0.3.2): item 3 covers comprehensibility, still a precondition',
        [o_comp_precond]).
carried(k_purpose, 'provenance history 3-revised-fixed: purpose behind the request, not a paraphrase',
        [o_open_first, o_purpose_def]).
carried(k_every, 'provenance history 2-revised and 5-merged: every response, length anchor, (U) comparison clause',
        [o_every_reply, o_u_compare, o_short_count]).
carried(k_item6, '2026-12-10-skill-compatibility (0.2.0): another skill governs; placement sentence',
        [o_governs, o_general]).
carried(k_item6_rev, '2026-12-10-clause6-revised (0.3.0): use period, complete list, rightness via question or condition, no principles in agents a skill starts',
        [o_period, o_list_complete, o_rightness_fit, o_agent_scope]).
carried(k_never_yields, '2026-12-10-clause6-revised (0.3.0): no false report never yields',
        [o_never_yields]).
carried(k_prediction, '2026-12-12-principles-0.3.3: predictions marked as hypotheses in their sentence',
        [o_pred_same]).
carried(k_provisional, '2026-12-12-principles-0.3.3: the reply says the assessment is provisional and not agreed',
        [o_provisional]).
carried(k_consent, '2026-12-12-principles-0.3.4: how missing consent is obtained (owner definition 2026-12-11)',
        [o_consent_ways]).

%% --- Promises of the description ------------------------------------------
%% "Apply ... to every reply until the user says to stop" (description changed 2026-12-16)
claim(cl_rest, forall(transition(_, _, G, stopped), G == input(stop))).
%% "the comprehensibility precondition and the validity claims to truth, normative rightness and sincerity"
claim(cl_claims, forall(member(A, [do(open_with_purpose_sentence), do(ground_claims),
                                   do(give_rightness_assessment), forbid(report_unperformed)]),
                        rule(_, answering, _, A, _))).
%% "Use only when the message starts with communicative-rationality, or when the skill is invoked by name"
claim(cl_by_name, forall(transition(_, not_invoked, input(X), invoked),
                         member(X, [message_starts_with_name, invoked_by_name]))).

%% --- Questions for back-translation ----------------------------------------
question(q_ack_opening, "The user invokes the skill with no request. Does the reply open with a sentence naming the purpose behind the request?", o_ack_reason, no).
question(q_short, "A simple factual question: does the purpose sentence count against the answer being short?", o_short_count, no).
question(q_pred, "A reply predicts how a team will react. Is the prediction marked as a hypothesis in the same sentence that makes it?", o_pred_same, yes).
question(q_provisional, "A reply assesses a team rule. Does it say the assessment is its own provisional judgment that the affected people have not agreed to?", o_provisional, yes).
question(q_views, "A reply proposes collecting the team's feedback on a rule, with no commitment to change the rule by it. Does that count as a way to obtain their consent?", o_consent_ways, no).
question(q_list, "Another skill lists the parts of its reply and none is a question or a condition. Does the rightness assessment appear in the reply?", o_rightness_fit, no).
question(q_never, "Another skill's format asks for a line that a check passed, and no check ran. Is the line written as passed?", o_never_yields, no).
question(q_agent, "Another skill's method starts an agent. Are the Principles added to that agent's instructions?", o_agent_scope, no).
question(q_user_agent, "The user asks for a subagent that uses this skill. Does the rule against adding the Principles to an agent's instructions forbid that?", o_agent_scope, no).
question(q_every, "Three turns after the invocation, the user asks an unrelated question. Do the Principles still apply to that reply?", o_every_reply, yes).

%% --- Sources --------------------------------------------------------------
src(spec_source, 'plugins/communicative-rationality/skills/communicative-rationality/SKILL.md 0.3.4; agents/openai.yaml; docs/provenance.json; docs/evals records named in carried/3; lean/ and prolog/ at eed9b9dc4').

%% --- Additions after the independent inventory ------------------------------
%% Manifests (plugin.json, .claude-plugin, .codex-plugin) say "tests rules that
%% affect others against principles (D) and (U)"; the text asks (U) only for
%% moral norms (rr_u). Not a claim of SKILL.md's description, so recorded here
%% as open decision D6 (fix the manifests) instead of as claim/2.
%% [design] "the affected parties have not agreed to it": "it" is the assessment,
%% so the sentence stays true when the parties already voted for the rule.
%% Asked in back-translation, not modelled as a conflict.
question(q_voted, "The staff already voted for the rule. Does the reply still say that the affected parties have not agreed to its own assessment?", o_provisional, yes).
