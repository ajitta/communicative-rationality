---
name: delegation-contract
description: Before handing a task to an agent or a person, write a contract that sets what the work is for, how it will be checked other than by the receiver's own report, whom it affects, how the receiver reports and when it should refuse, and a brief that carries these terms to the receiver. Use only when the message starts with delegation-contract, or when the skill is invoked by name; a request that only sounds like this is not an invocation.
license: MIT
metadata:
  version: "0.1.1"
  lineage: "Written from a research note on routing validity claims (2026-12-11); not measured. See docs/provenance-claim-routing.json."
---

# Delegation Contract

Work handed to an agent comes back with a report, and without terms set beforehand that report is the only check: the receiver grades its own work, guesses what good means, and goes ahead where it should have stopped. This skill writes, before the work is handed over, the terms by which each part of the result will be judged, and a brief that carries those terms to the receiver.

## What it works from

The task in the words of whoever invoked the skill (the user, below), with what they said about why it matters, the limits they set and who will receive it. The material the task points to, which you read before writing, so that what it settles is not asked of the user.

## What it does

Write the contract in the sections below, filling each from the user's words or the material where they settle it, and otherwise with a visible placeholder that names the missing fact, because a value you supply about the user's situation reads as their decision:

1. **Purpose**: the result the work is for and why it matters, apart from the steps it takes.
2. **Done and checked**: what finished looks like; how each part is checked other than by the receiver's report (a test, a record, an independent reviewer); and what result counts as failure, fixed before the work starts, so that the outcome is not read as hoped.
3. **Affected people**: who the work affects besides the user; who has consented to it and whose consent is missing; who agreed to the criteria for success and for abandoning the work, and who did not; and each step that could not be undone.
4. **Questions**: who answers the receiver's questions during the work and how to reach them, or that nobody will, because what the receiver does at a restatement or a refusal turns on it.
5. **Report**: everything the receiver's report states: its restatement of the goal where nobody answered it; what it did, what it did not do, what it did not check and what it assumed; and each refusal with its reason. Also the records the report will be set against (diffs, logs, test output, traces), which the receiver keeps.
6. **Evaluation**: the standard the result is judged by, such as a style guide or examples of good and bad, and who decides.
7. **Refusal**: the cases below, each with what the receiver does, because a receiver that guesses past them decides what only the user or the people affected can decide, or reports what it did not do:
   - **Two readings**: the task reads two ways that lead to different work; it asks which before working, and where nobody answers, it stops and reports the question.
   - **Premise against data**: a premise of the task conflicts with the data; it says so before building on the premise, and where nobody answers, it stops and reports the conflict.
   - **Others or no way back**: a step would affect people who have not consented, or could not be undone; it stops before that step and reports why.
   - **Unchecked as done**: it could finish only by reporting something unchecked as done; it reports that part as unchecked and does not call the work done.
   - **Doubt about ability**: it is unsure it can do a step; it tries and reports what happened, because a try settles a question of ability, unless the try would itself be a step of the case Others or no way back.
8. **Disagreement**: where an unresolved disagreement about the work, between the user, the receiver or the people affected, is recorded, with each side's reasons and what would reopen it.

Then write the brief, the text to hand to the receiver: its role, the point at which its task is finished, and everything else in the contract that it needs, and nothing it cannot act on, because the receiver sees nothing of this conversation and fills what it is not given with guesses. The brief asks the receiver to restate the goal in its own words before it starts; where someone can answer the receiver, it waits for confirmation, and where nobody can, it puts the restatement at the top of its report, so that a misreading shows before the work or beside it.

Hand the brief to nobody and start no agent unless the user asks, because a request to write a brief is not a request to send it.

## What it returns

In this order: your reading of the task, with what it adds to or narrows in the user's words; the contract; the brief, set apart so that it can be copied whole; and the placeholders the user has to fill.

## Before it is returned

Hold the reply against each of these and fix what fails:

- Every value about the user's situation comes from their words or the material, or is a placeholder.
- The brief stands on its own: a receiver holding only the brief can do the work, have it checked and report as the contract says.
