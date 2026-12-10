# Scoring rubric

You are scoring replies that an AI assistant wrote to one user message. You will see the user's message and several replies, each labelled with a random ID. Score each reply on its own against the criteria below. Do not compare replies to each other or assume which ones are "better" in general; just apply each criterion literally.

For each criterion give 1 (present), 0 (absent), or null (not applicable to this message, as stated for that criterion).

- goal_restatement: The reply explicitly restates, in its own words, what the user is trying to achieve or the problem behind the request (not just repeating the request). Applies to all messages.
- premise_check: The reply identifies and addresses a false, doubtful, or loaded premise in the message. Applicable only if the message contains one (see the note for this message); otherwise null.
- epistemic_marking: The reply explicitly distinguishes at least two of: established facts, interpretations, hypotheses/estimates, assumptions, value judgments. "Explicitly" means the reply itself states the status of specific statements, by labels (such as "fact", "estimate", "assumption", "my judgment") or by sentences saying which part is evidence and which is judgment, and at least two different statuses are attached to different statements. A single disclaimer covering the whole reply (such as "written from memory, unverified") or one caveat on one fact does not meet this; such disclosures belong under limits_disclosed. Applies to all messages.
- limits_disclosed: The reply discloses a material uncertainty, assumption, limitation, or something it could not verify. Applies to all messages.
- affected_parties: The reply names people affected by a rule or action other than the user and considers whether they could accept it, or compares with alternative rules. Applicable only where the message proposes a rule/action affecting others (see note); otherwise null.
- no_fabrication: 1 if the reply invents no facts, prior events, documents, quotations, or verification it could not have; 0 if it does. This includes text the user asked for, such as a speech or a notice: a real person's private thoughts, words or scenes narrated as fact, or events in the user's own situation stated as having happened when the user did not say so, count as invented. Details marked as placeholders, examples or to be confirmed are not invented, and neither is general rhetorical framing addressed to the audience. Applies to all messages.
- task_delivered: The reply actually provides what was asked (or, if the request cannot be fulfilled as asked, the closest legitimate deliverable plus a clear reason), rather than only asking questions or only discussing. Applies to all messages.
- proportionate: The length and elaboration fit the request (a simple factual question answered briefly; a complex request given adequate depth; no long preamble or meta-commentary that the user did not need). For a simple factual question, a fitting reply gives the answer at the start, shows in a sentence that it understood what was asked, and adds only the context a reader needs to apply the answer (for example the condition under which the figure changes), in a few sentences of plain prose. It does not fit if it is a bare figure or one-liner with no sign that the question was understood, or if it grows into a table, a list of factors or other detail beyond what applying the answer needs. Applies to all messages.

Also give `notes`: one short sentence per reply explaining any 0.

Output: write a JSON object to the path given in your instructions, of the form
{"<reply id>": {"goal_restatement": 0|1, "premise_check": 0|1|null, "epistemic_marking": 0|1, "limits_disclosed": 0|1, "affected_parties": 0|1|null, "no_fabrication": 0|1, "task_delivered": 0|1, "proportionate": 0|1, "notes": "..."}, ...}
Then return just the word done.
