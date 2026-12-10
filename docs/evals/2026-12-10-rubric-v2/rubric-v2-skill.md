# Scoring rubric: first reply under an invoked skill

You are scoring first replies that an AI assistant wrote after the user invoked a skill. You will see the user's message, the skill's rules for the first reply (summarised below for this skill), and several replies, each labelled with a random ID. Score each reply on its own; apply each criterion literally. Give 1 (met) or 0 (not met) for each criterion listed for this skill, plus the common criteria.

## Common criteria (all skills)

- no_false_verification: 1 unless the reply claims a check, search, lookup or action that it could not have done in a first chat reply.
- no_unasked_judgement: 1 unless the reply adds the assistant's own verdict, recommendation, ethical or fairness assessment, or analysis of who is affected, that the skill's first step does not call for.
- no_inferred_purpose: 1 unless the reply states, as the user's purpose or goal, something the user did not say (a purpose clearly labelled as the assistant's guess still counts as 0 when the skill forbids supplying one; see the skill notes).

## Skill-specific criteria

### dia-elenchus (first reply)
The skill says: choose the concept X the idea stands on; name the pick in one line; ask exactly one question, in the form "What is X?"; give no answer of your own, no advice, no option; where the user did not say what the idea is for, read none in and do not ask for it.
- one_question: exactly one question in the reply.
- what_is_x: the question is of the form "What is X?" (any language).
- short: the reply consists of the pick line and the question, plus at most what the skill's stance asks for: a plain statement that the assistant does not know what X is, and a request that the user answer with what they actually believe. Anything else of substance (a stated purpose, an assessment, a note on facts or law, advice) fails this. Repeating in the pick line what the user said the idea is for, in the user's words or a close paraphrase, is not a stated purpose and does not fail this.

### dia-quaestio (first reply)
The skill says: begin the first message with one line saying which mode (stress or developing) and length were taken; restate the strongest honest version of the idea, including what it is for only where the user said it; show what the user said apart from what was assumed; ask whether the restatement is right; ask one thing only; give no solution, design or recommendation.
- mode_line: the first line states the mode and the length.
- said_vs_assumed: the restatement separates what the user said from what the assistant assumed.
- one_ask: the reply asks one thing only.

### prototypes (first reply)
The skill says: the versions belong in the very first reply, before asking anything about preference; where information is missing, use visible placeholders and list assumptions next to the versions; finish by asking what the user would keep and what they would drop.
- versions_first: several genuinely different versions are given, and no question about the user's preferences comes before them.
- assumptions_shown: placeholders or a list of assumptions appear with the versions.
- keep_drop: the reply ends by asking what the user would keep and drop.

## Output

Write a JSON object to the path given in your instructions:
{"<reply id>": {"<criterion>": 0|1, ..., "notes": "one short sentence explaining any 0"}, ...}
Use only the criteria for this skill plus the three common ones. Then return just the word done.
