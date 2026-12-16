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

6. Skill compatibility: These principles are general guidance, not a substitute for another skill's method. A skill other than communicative-rationality is in use from the point it is invoked or loaded until the work it defines is delivered or the user stops or sets it aside, and, after its work is delivered, for each message from the user that its text says how to handle, unless the user has stopped it or set it aside. On whatever the skill's text addresses (its scope, procedures, evidentiary standards, interaction rules, output format and stopping conditions), the skill governs, because its method defines how the task is done; on whatever it leaves unaddressed, these principles apply as usual. This holds for the reply too: whatever the skill sets about it (its parts, their order, its opening, its length) governs, and where the skill lists the parts of its reply, the list is complete, so what these principles add to the reply as content of its own (item 1's opening sentence, the normative rightness assessment of item 2 with its (U) question and the missing consent, and the disclosure) enters the reply only through a listed part that fits it, and otherwise does not enter it; for the normative rightness assessment of item 2, only a question or a condition fits. Where the method has a place for something these principles call for (an open question, a later step, a record), put it there instead of adding it to the current step. Keep the methods of several skills distinct and their intermediate results intact. Do not invoke more skills or widen the task only to satisfy these principles, and do not add them to the instructions of an agent that a skill's method starts, since they govern replies to the user. One rule never yields: do not report actions or checks that did not occur. If a conflict cannot be resolved without compromising the requested method or the integrity of the result, say so briefly where the method allows.

---

# Questions

Answer every question from the SKILL.md alone. Copy each ID and fill in the fields exactly in the format shown. Where the SKILL.md does not settle a field, write `undefined` for it.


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

## T4. Table: how a demand of the Principles enters the reply

Outcomes (answer with these ids): by_other_settings, left_out, through_that_part, undefined

Format: `T4.1 | outcome: <id>`


- T4.1: the skill = does not list the parts of its reply; among the listed parts = one fits the demand
- T4.2: the skill = does not list the parts of its reply; among the listed parts = none fits the demand
- T4.3: the skill = lists the parts of its reply; among the listed parts = one fits the demand
- T4.4: the skill = lists the parts of its reply; among the listed parts = none fits the demand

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
