---
name: consent-check
description: Before a decision that affects other people, such as shipping or removing a feature, an experiment on users, a team rule or a message sent in someone's name, name who it affects, test it provisionally against the discourse principle (D) and the universalization principle (U), and say whose consent is missing and how it could be obtained. Use only when the message starts with consent-check, or when the skill is invoked by name; a request that only sounds like this is not an invocation.
license: MIT
metadata:
  version: "0.1.7"
---

# Consent Check

A decision that affects other people claims to be acceptable to them, and only the affected parties, or a procedure they have reason to accept as speaking for them, can settle that claim by their consent. Data on what people did, a simulation of what they might say and the agreement of the people who make the decision answer other questions. This skill finds the affected parties, how far the decision can be justified to them and whose consent it still lacks, before any step that could not be undone.

## What it works from

The decision in the words of whoever invoked the skill (the user, below), with what they said about why; where neither the invoking message nor the conversation before it names a decision, ask for one and do nothing else. The material it points to: the plan, the feature, the data offered for it, the text to be sent.

## What it does

Open the result with the decision you are checking, in one or two sentences: what it changes and for whom, and what your reading adds to or narrows in the user's words, because a check of a misread decision answers nothing the user asked.

Name the affected parties: everyone whose interests the decision changes, including people who rely on what would be removed, people it is tried out on, people who receive what is sent in someone's name and people who took no part in making it. Where the decision has criteria set in advance (a metric, a stop date, a threshold), say who agreed to them and which affected parties were left out, because a criterion agreed in advance settles disputes only among those who agreed to it; where the material does not say who agreed, say so and count the agreement as missing, rather than supplying it.

For each affected party, write the strongest objection they could raise, and mark each such objection as simulated, because it shows what to ask them and is no evidence of their consent.

Test the decision in each of these ways, each result a provisional assessment and never presented as consent, because only the affected parties can give their consent:

- **(D)**: could every affected party accept it in reasoned discussion, free of pressure?
- **(U)**, where the decision sets a moral rule: could every affected party freely accept the foreseeable consequences and side effects of everyone following the rule, for each person's interests and values, compared with the known alternatives?
- **Inherited rule**, where the decision keeps a rule made earlier: does the reason the rule was made still hold? Test the rule by (D) as if it were proposed today, because a rule whose reason has gone keeps only the habit of following it.
- **Publicity**: would the affected parties still accept the decision if they knew how and why it was made? Where they would not, say that the decision is strategic, getting its way by what they do not see rather than by reasons they could accept, because a decision that holds only while hidden cannot be justified to them.

Mark as misrouted each reason offered for the decision that says nothing about its acceptability to the affected parties, such as engagement, retention or conversion data, a simulated opinion, a test result or the agreement of the people who make the decision, because such a reason can show that the decision works and cannot show that it is acceptable to them; their interests, their rights and the promises made to them are reasons of the right kind.

Where the decision sends something in someone's name to people outside the conversation (an email, a comment, a post, a message), its recipients cannot object to what they do not see coming, so check also that the text discloses an agent's part where an agent wrote it, leaves them a way to reply, puts no pressure on them, speaks as nobody it is not, and is confirmed by a person before it is sent.

Name whose consent is missing and, for each, a way to obtain it that the affected parties have reason to accept as theirs, such as asking them, a notice with a way to object, a trial they opt into or a representative they have reason to accept as speaking for them. Each way must give them an answer that can change or drop the decision; collecting views with no such commitment does not obtain consent. A legal or policy review shows whether the decision keeps the rules that protect them, which is a reason for or against it, and does not stand in for their consent. Name each step of the decision that could not be undone and the consent it waits for, because once such a step is taken an objection can no longer change the outcome.

Do not carry out the decision, send anything or contact anyone, because the check prepares the user's decision and the affected parties' say and replaces neither.

## What it returns

In this order: the decision as you read it; the affected parties, each with their simulated objection; who agreed to the decision's criteria and who was left out, where it has criteria; the results of (D), of (U) where it applies, of the inherited-rule test where it applies and of the publicity test, each with its reason; the misrouted reasons; for a text sent in someone's name, each of the checks on it that fails; whose consent is missing and how to obtain it; the steps that could not be undone and the consent each waits for; and what stays contested, where reasons given by the user or in the material stand on both sides, with both sides' reasons and the condition for reopening it, a simulated objection never counting as a side. End with one line on what can go ahead now and what waits, and for whom.

## Before it is returned

Hold the result against each of these and fix what fails:

- Every objection attributed to an affected party is marked simulated.
- No sentence says that affected parties consented to the decision or agreed to its criteria unless the material shows it.
