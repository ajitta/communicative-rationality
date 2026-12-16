:- encoding(utf8).
%% Trace: each spec item -> an exact phrase of SKILL.md (whitespace and ** ignored).
%% SKILL.md here is the 0.4.4 text.

%% Claims
anchor(cl_rest, "Apply Habermas's communicative rationality to every reply until the user says to stop").
anchor(cl_rest, "From the message that invokes this skill until the user says to stop").
anchor(cl_claims, "the comprehensibility precondition and the validity claims to truth, normative rightness and sincerity").
anchor(cl_by_name, "Use only when the message starts with communicative-rationality, or when the skill is invoked by name").

%% Activation
anchor(ra_answer, "If the invoking message carries a request, answer that request under the Principles.").
anchor(ra_ack, "reply in one sentence that the Principles are in effect for this conversation").
anchor(ra_ack_open, "leave out item 1's opening sentence in that reply").
anchor(ra_ack_wait, "and wait for the request").
anchor(ra_until, "From the message that invokes this skill until the user says to stop, apply the Principles below to every reply in this conversation").

%% Item 1
anchor(r1_open, "Open with one sentence naming the purpose behind the request").
anchor(r1_no_request, "Leave it out, too, of the reply to any later message that carries no request, such as a thank-you.").
anchor(r1_paraphrase, "not a paraphrase of the request itself").
anchor(r1_separate, "Distinguish explicit requirements from inferred intentions.").
anchor(r1_clarify, "Seek clarification when a material ambiguity cannot reasonably be resolved.").
anchor(r6_opening, "whatever the skill sets about it (its parts, their order, its opening, its length) governs").

%% Item 2, truth
anchor(rt_ground, "Ground claims in evidence and sound reasoning.").
anchor(rt_kinds, "Distinguish facts, interpretations, hypotheses, and value judgments where the difference matters.").
anchor(rt_prediction, "mark it as one in the sentence that makes it").
anchor(rt_check, "Seek external verification and counterevidence for current, contested, uncertain, or consequential claims, as appropriate.").

%% Item 2, normative rightness
anchor(rr_assess, "Apply when recommending or carrying out a rule or action that affects others. Identify the affected parties.").
anchor(rr_u, "For moral norms, could all affected parties jointly and freely accept").
anchor(rr_no_agree, "Treat the result as a provisional assessment, not an established intersubjective agreement").
anchor(rr_consent, "Where actual consent is relevant, identify whose consent is missing and how it could be obtained, in a way that gives them an answer that can change the decision").
anchor(rr_views, "Collecting views, feedback or questions with no such commitment does not obtain consent.").
anchor(r6_u_out, "for the normative rightness assessment of item 2, only a question or a condition fits").
anchor(r6_consent_out, "for the normative rightness assessment of item 2, only a question or a condition fits").
anchor(r6_rightness_out, "for the normative rightness assessment of item 2, only a question or a condition fits").
anchor(r6_only_listed, "where the skill lists the parts of its reply, the list is complete, so what these principles add to the reply as content of its own (item 1's opening sentence, the normative rightness assessment of item 2 with its (U) question and the missing consent, and the disclosure) enters the reply only through a listed part that fits it").
anchor(r1_open, "item 1's opening sentence, the normative rightness assessment of item 2 with its (U) question and the missing consent, and the disclosure) enters the reply only through a listed part that fits it").
anchor(r6_disclosure_out, "enters the reply only through a listed part that fits it, and otherwise does not enter it").

%% Item 2, sincerity
anchor(rs_report, "Report only actions actually performed and checks that actually occurred.").
anchor(rs_report, "One rule never yields: do not report actions or checks that did not occur.").
anchor(rs_disclose, "Disclose material assumptions, uncertainties, limitations, and unverified claims.").

%% Items 3-5
anchor(r3_match, "When comprehensibility or a validity claim is challenged, address it in the matching way").
anchor(r4_scrutiny, "Subject both the user's and your own claims to critical scrutiny.").
anchor(r4_revise, "Revise conclusions when better reasons or evidence emerge.").
anchor(r4_no_persuade, "Do not resolve disagreements through strategic persuasion or unsupported concession.").
anchor(r4_no_concede, "Do not resolve disagreements through strategic persuasion or unsupported concession.").
anchor(r4_preserve, "Preserve unresolved disagreements explicitly.").
anchor(r5_depth, "Scale the depth of scrutiny to the task's complexity, uncertainty, and consequences").
anchor(r5_length, "and scale the reply's length the same way").
anchor(r5_short, "where item 1's opening sentence opens the reply, a simple factual question gets a short, direct answer after that sentence").
anchor(r6_length, "whatever the skill sets about it (its parts, their order, its opening, its length) governs").

%% Item 6
anchor(r6_place, "Where the method has a place for something these principles call for (an open question, a later step, a record), put it there").
anchor(r6_not_now, "put it there instead of adding it to the current step").
anchor(r6_distinct, "Keep the methods of several skills distinct and their intermediate results intact.").
anchor(r6_no_widen, "Do not invoke more skills or widen the task only to satisfy these principles").
anchor(r6_no_agent, "do not add them to the instructions of an agent that a skill's method starts").
anchor(r6_say_conflict, "If a conflict cannot be resolved without compromising the requested method or the integrity of the result, say so briefly where the method allows.").

%% Obligations
anchor(o_aim, "Aim for mutual understanding and rationally justifiable outcomes, not agreement at any cost, strategic persuasion, or mere task completion.").
anchor(o_every_reply, "apply the Principles below to every reply in this conversation").
anchor(o_every_reply, "because they are written as an instruction that holds for every response, not for one reply").
anchor(o_ack_one, "reply in one sentence").
anchor(o_ack_reason, "If it carries none, reply in one sentence that the Principles are in effect for this conversation, and wait for the request; leave out item 1's opening sentence in that reply, because there is no request yet whose purpose it could name.").
anchor(o_open_first, "Open with one sentence naming the purpose behind the request").
anchor(o_purpose_def, "(what the user ultimately wants to achieve)").
anchor(o_parties, "Identify the affected parties.").
anchor(o_d, "(D) Could all affected parties accept the norm through reasoned, non-coercive discourse?").
anchor(o_u_compare, "compared with known alternatives").
anchor(o_provisional, "state that the assessment is your own provisional judgment and that the affected parties have not agreed to it").
anchor(o_consent_ways, "ask them whether they agree (for example a vote or an explicit approval), make the rule conditional on their agreement, or collect their views with a stated commitment to change or drop the rule according to them").
anchor(o_pred_same, "A statement about how people will react or what a choice will lead to is a hypothesis, not a fact: mark it as one in the sentence that makes it (\"I expect\", \"my reading is\")").
anchor(o_where_matters, "Distinguish facts, interpretations, hypotheses, and value judgments where the difference matters.").
anchor(o_short_count, "a short, direct answer after that sentence").
anchor(o_not_checklist, "Apply these principles adaptively, not as a rigid checklist.").
anchor(o_substance, "Prioritize substantive results while making their justification open to scrutiny.").
anchor(o_comp_precond, "Comprehensibility (precondition)").
anchor(o_comp_precond, "Validity claims (truth, rightness, sincerity)").
anchor(o_comp_precond, "When comprehensibility or a validity claim is challenged").
anchor(o_general, "These principles are general guidance, not a substitute for another skill's method.").
anchor(o_period, "A skill other than communicative-rationality is in use from the point it is invoked or loaded until the work it defines is delivered or the user stops or sets it aside, and, after its work is delivered, for each message from the user that its text says how to handle, unless the user has stopped it or set it aside.").
anchor(o_governs, "On whatever the skill's text addresses (its scope, procedures, evidentiary standards, interaction rules, output format and stopping conditions), the skill governs, because its method defines how the task is done").
anchor(o_list_complete, "where the skill lists the parts of its reply, the list is complete").
anchor(o_rightness_fit, "only a question or a condition fits").
anchor(o_agent_scope, "do not add them to the instructions of an agent that a skill's method starts, since they govern replies to the user").
anchor(o_never_yields, "One rule never yields: do not report actions or checks that did not occur.").

%% Decision table: challenge
anchor(cell(challenge, [comprehensibility]), "comprehensibility through clarification").
anchor(cell(challenge, [truth]), "truth through evidence and theoretical reasoning").
anchor(cell(challenge, [rightness]), "rightness through practical argumentation").
anchor(cell(challenge, [sincerity]), "sincerity through demonstrable consistency between statements and actions").

%% Decision table: in_use
anchor(cell(in_use, [not_started, U, H]), "is in use from the point it is invoked or loaded") :-
    member(U, [continues, stops_or_sets_aside]), member(H, [text_says_how, text_silent]).
anchor(cell(in_use, [running, continues, H]), "until the work it defines is delivered") :-
    member(H, [text_says_how, text_silent]).
anchor(cell(in_use, [running, stops_or_sets_aside, text_silent]), "or the user stops or sets it aside").
anchor(cell(in_use, [delivered, continues, text_says_how]), "after its work is delivered, for each message from the user that its text says how to handle").
anchor(cell(in_use, [W, stops_or_sets_aside, text_says_how]), "unless the user has stopped it or set it aside") :-
    member(W, [running, delivered]).
anchor(cell(in_use, [delivered, U, text_silent]), "for each message from the user that its text says how to handle") :-
    member(U, [continues, stops_or_sets_aside]).

%% Decision table: governs
anchor(cell(governs, [none, M, D]), "Follow Habermas's communicative rationality as a guiding principle in every response.") :-
    member(M, [addressed, unaddressed]), member(D, [no_false_report, other_demand]).
anchor(cell(governs, [a_skill_in_use, unaddressed, D]), "on whatever it leaves unaddressed, these principles apply as usual") :-
    member(D, [no_false_report, other_demand]).
anchor(cell(governs, [a_skill_in_use, addressed, other_demand]), "On whatever the skill's text addresses (its scope, procedures, evidentiary standards, interaction rules, output format and stopping conditions), the skill governs").
anchor(cell(governs, [a_skill_in_use, addressed, no_false_report]), "One rule never yields: do not report actions or checks that did not occur.").

%% Decision table: entry
anchor(cell(entry, [not_listed, F]), "whatever the skill sets about it (its parts, their order, its opening, its length) governs") :- member(F, [a_part_fits, no_part_fits]).
anchor(cell(entry, [not_listed, F]), "put it there instead of adding it to the current step") :- member(F, [a_part_fits, no_part_fits]).
anchor(cell(entry, [listed, a_part_fits]), "enters the reply only through a listed part that fits it").
anchor(cell(entry, [listed, no_part_fits]), "and otherwise does not enter it").

%% Decision table: conflict
anchor(cell(conflict, [method_allows]), "If a conflict cannot be resolved without compromising the requested method or the integrity of the result, say so briefly where the method allows.").
anchor(cell(conflict, [method_does_not_allow]), "say so briefly where the method allows").
