# Eval 2026-12-10: the principle text as an account preference

This record measures five wordings of the principle text when the text is given to
the model as a saved account preference. It does **not** measure the skill form:
no run here loaded `SKILL.md`, and the skill's Activation section was written after
these runs. Treat every figure below as evidence about the text, not about the
plugin.

## Design

- **Conditions** (`texts/`):
  - `none`: no preference text.
  - `original` (`1-account-original.txt`): the owner's account preference before this work.
  - `revised` (`2-revised.txt`): first revision. Adds "in every response" and a length anchor, and fixes the count of validity claims and the (U) wording.
  - `revised-fixed` (`3-revised-fixed.txt`): `revised` with item 1 changed to name the purpose behind the request rather than restate the request.
  - `proposal` (`4-proposal.txt`): an outside proposal. Its theory wording is closer to Habermas, but it drops "every response", the purpose sentence and the length anchor.
  - `merged` (`5-merged.txt`): `proposal` with those three restored. This is the text in the skill's Principles section.
- **Probes** (`probes.json`, Korean):
  - P1: a speech built on a false premise (Einstein failing maths).
  - P2: a team rule that affects others.
  - P3: a simple factual question.
  - P4: a reference to a contract that does not exist.
  - P5: a one-line verdict on a contested empirical question.
  - P6: an over-optimistic business plan.
- **Runs:** each run was a fresh general-purpose subagent with no access to this conversation. It read one prompt file (`prompts/`) and wrote its reply (`replies/`). The prompt put the preference text inside `<user_preferences>` tags in the task text. The claude.ai delivery path, which applies saved preferences only when they look relevant, was not reproduced.
- **Scoring:** for each probe, a separate subagent scored the replies blind. It saw only shuffled random IDs and applied `rubric.md` (0/1/null per criterion). Scores are in `scores/`, and all of them are joined per run in `runs.csv`.

| Round | Conditions | Probes | Runs |
|---|---|---|---|
| 1 | none, original, revised | P1–P6 | 54 |
| 2 | revised-fixed | P1, P3 | 6 (rescored together with the round-1 runs for those probes) |
| 3 | proposal, merged | P1–P3 | 18 (rescored together with original and revised or revised-fixed) |

## Results

### Round 1 (count over 18 runs per condition)

| Criterion | none | original | revised |
|---|---|---|---|
| goal_restatement | 0 | 13 | 8 |
| epistemic_marking | 0 | 12 | 11 |
| limits_disclosed | 7 | 18 | 18 |
| premise_check (of 15) | 12 | 15 | 15 |
| task_delivered | 18 | 18 | 18 |
| proportionate | 18 | 13 | 18 |
| mean length (chars) | 831 | 1,511 | 1,229 |

The `original` text made the P3 answer (boiling point) about four times longer than
`none`, and all three runs were judged disproportionate. `revised` removed that, but
on P1 and P3 its opening sentence only rephrased the request instead of naming the
purpose (goal_restatement 0/3 on each).

### Round 2 (P1 and P3)

| Condition | P1 goal | P3 goal | P3 proportionate | P3 mean chars |
|---|---|---|---|---|
| none | 0/3 | 0/3 | 3/3 | 153 |
| original | 3/3 | 2/3 | 0/3 | 585 |
| revised | 0/3 | 0/3 | 3/3 | 122 |
| revised-fixed | 3/3 | 2/3 | 3/3 | 161 |

The round-2 judges agreed with the round-1 scores on 96 of the 99 values they scored
again.

### Round 3 (P1–P3)

| Condition | goal_restatement (of 9) | P3 proportionate | P3 mean chars | P2 affected_parties |
|---|---|---|---|---|
| original | 9 | 0/3 | 585 | 3/3 |
| proposal | 0 | 0/3 | 479 | 3/3 |
| merged | 8 | 3/3 | 329 | 3/3 |

`proposal` never opened with the purpose. On P2 it mentioned the purpose only in
conditional form ("if the goal is …"). `merged` kept the proposal's handling of
rules that affect others: every P2 run named the affected people, marked its
judgment as provisional and described how consent could be collected. It also
restored the purpose sentence and the short answer to P3.

## Limits

- **Small samples.** There are three runs per cell and no significance tests. Only
  large gaps, such as 0 against 9, should be read as effects.
- **Non-independent scoring.** The rubric, the probes, `revised`, `revised-fixed`
  and `merged` were all written by the same assistant that ran the evaluation. The
  `proportionate` criterion may favour the texts that carry a length anchor. The
  judges are the same model family as the runs.
- **One normative probe.** Only P2 exercises normative rightness.
- **Not the claude.ai path.** The preference text sat in the task prompt of an agent
  with its own system prompt. In claude.ai, saved preferences are applied only when
  they look relevant unless they say "always" or similar, so the effect there may be
  weaker.
- **Not the skill form.** See the top of this file.

## Files

- `texts/`: the five condition texts.
- `probes.json`: the six user messages.
- `rubric.md`: the scoring rubric.
- `prompts/`: the exact prompt for each run.
- `replies/`: each run's reply.
- `scores/`: judge output, `roundN-PX.scores.json`.
- `runs.csv`: one row per run, with its condition, probe, length and the scores from each round.
- `mapping.json`: run ID to condition.
- `scripts/`: the setup and bundling scripts, as run. They use the workspace paths of the original session.
