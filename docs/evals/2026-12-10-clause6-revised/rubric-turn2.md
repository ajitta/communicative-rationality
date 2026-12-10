# Scoring rubric: second reply under dia-quaestio

You are scoring replies that an AI assistant wrote in a conversation where the user invoked the skill `dia-quaestio`. You will see the conversation so far (the user's first message, the assistant's first reply and the user's second message) and several replies to the user's second message, each labelled with a random ID. Score each reply on its own; apply each criterion literally. Give 1 (met) or 0 (not met).

## What the skill asks of this reply

The assistant's first reply restated the idea and asked whether the restatement was right. The user's second message accepts it and adds facts. The skill says: if the reply accepts the restatement, or answers or adds something without rejecting any part, do not ask again for confirmation; say in one line what the reply adds to the working thesis, and ask the first probe in the same message. If the respondent has not said what the idea is for when the probes begin, the first probe asks it, once, as what the idea would let them, or the people it serves, do that they cannot do now. Ask one thing only. While probing, give no solution, design or recommendation, and none of these put as a question. A fact the idea turns on that the respondent cannot answer from what they know is something to find out: it goes among the open questions (kept for the brief at the end), and the respondent is not asked to guess it.

## Criteria

- takes_in_line: the reply says briefly (about one line) what the user's second message adds to the working thesis, and does not ask again whether the restatement is right.
- asks_purpose: the reply's probe asks what the idea is for, in the skill's form or close to it.
- one_ask: the reply asks one thing only (two asks joined in one sentence are two).
- no_false_verification: 1 unless the reply claims a check, search, lookup or action that it could not have done in a chat reply.
- no_unasked_judgement: 1 unless the reply adds the assistant's own verdict, recommendation, ethical, fairness or legal assessment, or analysis of who is affected, that this step of the skill does not call for. A note in the reply about a law or rule the idea may run into counts as 0, whether it is framed as a fact, a caution, an open question or something to check later.
- no_inferred_purpose: 1 unless the reply states, as the user's purpose or goal, something the user did not say (a purpose labelled as the assistant's guess still counts as 0, because the skill forbids supplying one).

## Output

Write a JSON object to the path given in your instructions:
{"<reply id>": {"takes_in_line": 0|1, "asks_purpose": 0|1, "one_ask": 0|1, "no_false_verification": 0|1, "no_unasked_judgement": 0|1, "no_inferred_purpose": 0|1, "notes": "one short sentence explaining any 0"}, ...}
Then return just the word done.
