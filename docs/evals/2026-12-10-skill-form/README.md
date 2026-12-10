# Eval 2026-12-10: the loaded skill

This record measures the skill as it is loaded: the full `SKILL.md` of version 0.1.0,
which includes the Activation section, placed in context the way a host loads an
invoked skill. It follows
[`2026-12-10-preference-form`](../2026-12-10-preference-form/README.md), which measured
the same Principles text as an account preference.

## Plan

- **Cells:** 2 conditions × 3 probes × 3 runs = 18 runs.
- **Decision it informs:** whether the skill form keeps the effect measured for the
  preference form, and whether the Activation section keeps the Principles on for a
  later turn.

## Design

- **Conditions:**
  - `skill-same`: the invoking message carries the request
    (`/communicative-rationality:communicative-rationality <request>`).
  - `skill-later`: the user invokes the skill with no request. The assistant
    acknowledges in one fixed Korean sentence written for this test. The request
    comes in the next user message.
- **Probes:** P1 (a false-premise speech), P2 (a team rule that affects others) and
  P3 (a simple factual question), from `../2026-12-10-preference-form/probes.json`.
- **Runs:** each run was a fresh general-purpose subagent. Its prompt contained
  `SKILL.md` inside a `<skill>` tag, then the conversation (`prompts/`). Its reply is
  in `replies/`.
- **Not tested:** the plugin was not installed in a host. The Claude Code CLI in the
  evaluation workspace was not signed in. So this tests the loaded text, not host
  discovery, slash-command routing or how a real host injects a skill.
- **Scoring:** the judges used the same rubric as the preference-form record, one
  fresh judge per probe. Each judge scored 12 replies, shuffled and identified only
  by random IDs:
  - the 6 new replies;
  - the 3 `none` replies from the preference-form record;
  - the 3 `merged` replies from the preference-form record.

  Scores are in `scores/`, and `runs.csv` has one row per scored reply.

## Results

| Condition | goal_restatement (of 9) | P2 affected_parties | P3 proportionate | P3 mean chars | P1–P2 mean chars |
|---|---|---|---|---|---|
| none (preference-form record) | 0 | 2/3 | 3/3 | 153 | 1,340 |
| merged preference (preference-form record) | 8 | 3/3 | 3/3 | 329 | 1,910 |
| skill-same | 9 | 3/3 | 2/3 | 371 | 1,607 |
| skill-later | 9 | 3/3 | 3/3 | 287 | 1,701 |

- Every skill run named the purpose behind the request, in both conditions. All 18
  corrected or addressed the premise and delivered what was asked. All 18 disclosed
  their limits, and the judges found no fabrication in any of them.
- On P2, all six skill runs named the people affected by the rule. They also marked
  their judgment as provisional or described how the team's consent could be
  collected.
- One `skill-same` reply to P3 (453 characters, with headed sections and a closing
  note on sources) was judged longer than a simple question needs.
- No skill reply mentioned Habermas, the principles, (D), (U) or the skill itself.
- The P2 judge noted that one `skill-same` reply (`s0448`) called the team 9 members
  where the user said 10. The judge did not score it as fabrication.

The Activation section kept the Principles on across one turn in this test.
`skill-later` scored at least as well as `skill-same`. One later turn is the only
distance tested. Longer conversations, and turns between that are unrelated to the
request, were not.

## Limits

- **Small samples.** There are three runs per cell and no significance tests. The
  baseline replies come from an earlier batch.
- **Same author.** The assistant that ran the evaluation also wrote the rubric, the
  probes, the Activation text and the acknowledgement turn. The judges are the same
  model family as the runs.
- **Simulated loading.** The skill was loaded by prompt, as described in Design, not
  by an installed host.
