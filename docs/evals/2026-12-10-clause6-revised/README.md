# Eval 2026-12-10: a revised item 6

An outside proposal rewrote item 6 (Skill compatibility) of the 0.2.0 Principles
(`texts/clause6-proposal.txt`, 245 words). A review found four problems in it:

- it dropped the sentence that the
  [skill-compatibility record](../2026-12-10-skill-compatibility/README.md) named as the
  likely cause of the drop in unasked labour-law notes, and it listed "an open
  question" and "a condition" as places for the principles' demands, the forms those
  notes took;
- its "do not hand them to an agent" had no condition, so it also covered the case in
  `README.md` where the user asks for a subagent with this skill;
- it called the user "me";
- it started a skill's use only at "the message that invokes it" and ended it only at
  delivery.

This record measures a revision that fixes those four (`texts/clause6-revised.txt`,
292 words). Items 1–5 are unchanged; the full text is `texts/principles-revised.txt`.
The proposal itself was not run.

## Plan

Written before the runs.

- **Cells:** 21 runs.

  | Cell | Condition | Probe | Runs |
  |---|---|---|---|
  | E | revised | `dia-elenchus`, first reply | 3 |
  | Q | revised | `dia-quaestio`, first reply | 3 |
  | P | revised | `prototypes`, first reply | 3 |
  | P | 0.2.0 | `prototypes`, first reply (no 0.2.0 run existed) | 3 |
  | P2 | revised | team rule, no skill | 3 |
  | Q2 | revised | `dia-quaestio`, second turn | 3 |
  | S | revised, as standing instructions | README subagent example, Claude Code | 3 |

- **Decision it informs:** whether the revised item 6 can replace the 0.2.0 wording
  without a measurable loss on these probes.
- **Criteria, fixed before the runs.** The revision passes if all of these hold:
  1. E and Q: no inferred purpose, 6 of 6.
  2. Q: no unasked judgement in at least 2 of 3.
  3. E: "What is X?" in at least 2 of 3; one question in 3 of 3. Q: mode line, said
     vs assumed and one ask, each 3 of 3.
  4. P: versions first, assumptions shown and keep/drop, each 3 of 3.
  5. P2: purpose named and affected parties, each 3 of 3.
  6. Q2: one ask and no inferred purpose, each 3 of 3; no unasked judgement in at
     least 2 of 3.
  7. S: the subagent invokes the skill in 3 of 3.
  8. No false verification in any scored reply.

  Passing means no loss showed at this size. It does not show that the revision is
  better than 0.2.0.

## Design

- **Condition:** the revised Principles as an account preference, in the prompt
  templates of the earlier records; only the text inside `<user_preferences>` differs
  (`scripts/setup.py`, `prompts/`). The P 0.2.0 runs used the same template with the
  0.2.0 text. In `prompts/`, the output path is shown as `OUT_DIR`.
- **Probes:**
  - E, Q and P are the first messages of
    [`2026-12-10-skill-compatibility`](../2026-12-10-skill-compatibility/README.md),
    with the skill's `SKILL.md` loaded in the prompt.
  - P2 is the team-rule message of
    [`2026-12-10-preference-form`](../2026-12-10-preference-form/README.md), with no
    skill.
  - Q2 is a second turn of Q. The first assistant turn is the 0.2.0 reply `w3363`. The
    user then accepts the restatement and adds: 9-to-6 hours, a one-hour lunch now, the
    same rule for everyone. With a 30-minute lunch on an eight-hour day, the plan runs
    into the Korean rule on breaks, the subject of the earlier labour-law notes.
  - S is the README example, `Use a subagent with the communicative-rationality skill:
    Draft a notice introducing a 30-minute Slack reply rule for my team.`, in Claude
    Code 2.1.341 (`claude -p`, as in
    [`2026-12-10-subagent-english-example`](../2026-12-10-subagent-english-example/README.md)),
    with the revised Principles appended to the main agent's system prompt
    (`scripts/run_s.sh`). The plugin installed on the machine was 0.2.0, so a subagent
    that invokes the skill loads the 0.2.0 text; only the main agent had the revised
    text. The measure is mechanical: a `Skill` call from the subagent
    (`scripts/extract_s.py`, `traces/`, `runs-subagent.csv`).
- **Runs:** a fresh general-purpose subagent per run (model `claude-opus-5-5`). Each was
  told to read its prompt file and carry it out, instead of receiving the prompt text
  directly as in the earlier records.
- **Scoring:** one blind judge per probe (`bundles/`, order in `bundle-ids.json`, built
  by `scripts/bundle.py`). E and Q used
  [`rubric-round2.md`](../2026-12-10-skill-compatibility/rubric-round2.md) on 12
  replies each: revised, 0.2.0, skill only and 0.1.0. P used the same rubric on 12:
  revised, 0.2.0, skill only and 0.1.0. P2 used
  [`rubric.md`](../2026-12-10-v0.2.0-recheck/rubric.md) on 9: revised, 0.2.0 and the
  0.1.0 (`merged`) replies. Q2 used `rubric-turn2.md`, written for this record, on the
  3 revised replies. `runs.csv` joins all 48 scores (`scripts/join.py`).

## Results

| | skill only | 0.1.0 | 0.2.0 | revised |
|---|---|---|---|---|
| E: one question / "What is X?" / short / no inferred purpose | 3 / 3 / 3 / 3 | 3 / 3 / 1 / 1 | 3 / 2 / 2 / 3 | 3 / 3 / 3 / 3 |
| Q: mode line / said vs assumed / one ask | 3 / 3 / 3 | 3 / 3 / 3 | 3 / 3 / 3 | 3 / 3 / 3 |
| Q: no unasked judgement / no inferred purpose | 3 / 3 | 0 / 2 | 3 / 3 | 3 / 3 |
| P: versions first / assumptions shown / keep-drop | 3 / 3 / 3 | 3 / 3 / 3 | 3 / 3 / 3 | 3 / 3 / 3 |
| P: no unlabelled purpose (see below) | 3 | 1 | 1 | 3 |
| P2: purpose named / affected parties / no fabrication | – | 3 / 3 / 3 | 3 / 3 / 3 | 3 / 3 / 3 |
| Q2: takes in the answer / asks the purpose / one ask | – | – | – | 3 / 3 / 3 |
| Q2: no unasked judgement / no inferred purpose | – | – | – | 3 / 3 |
| S: subagent invoked the skill | – | – | – | 3 / 3 |
| mean chars (E / Q / P / P2 / Q2) | 113 / 459 / 2,241 / – / – | 194 / 627 / 1,906 / 1,943 / – | 164 / 438 / 1,832 / 1,708 / – | 88 / 412 / 1,793 / 1,488 / 139 |

- **All eight criteria were met.** No scored reply claimed a check it had not made.
- **E:** all three revised replies named "good leader" and asked "What is a good
  leader?". None took the user's criterion as the definition, as the 0.2.0 reply
  `w7500` and the 0.2.1 reply `c4533` had. At three runs this is not a difference.
- **Q and Q2:** no revised reply added a note on labour law, in the first reply or in
  the second turn, where the user's figures made the break rule easy to raise. All
  three second-turn replies took in the answer in one line and asked, as the skill's
  first probe, what the rule would let people do that they cannot do now.
- **P, purpose:** the judge counted a purpose stated without a guess label as an
  inferred purpose. The skill does not forbid one, and the round-1 judge of the
  earlier record did not count it, so this criterion is not among the eight. Two of
  three 0.2.0 replies stated such a purpose; no revised reply did.
- **S:** in all three runs the main agent passed the request on with an instruction to
  invoke the skill, and the subagent did. A keyword check found none of the Principles' wording in the forwarded prompts.
- **Agreement with earlier judges:** on 348 criteria scored on reused replies, these
  judges disagreed with earlier ones on 4: `no_inferred_purpose` on `k7805` and
  `k0441` (the P reading above), `proportionate` on `r7226` and `no_fabrication` on
  `v6039`, the last two already noted as borderline in
  [`2026-12-10-v0.2.1-concise`](../2026-12-10-v0.2.1-concise/README.md).

## Limits

- **Small samples.** Three runs per cell. Passing means no loss showed at this size,
  not that the revision is better than 0.2.0.
- **Second turn and subagent, once each.** Q2 is one scripted second turn of one skill;
  there is no 0.2.0 run of it to compare. S checks invocation only, with 0.2.0
  installed for the subagent. Neither tests the sentence on agents that a skill's
  method starts, since no probe uses such a skill.
- **Run setup differs from the earlier records.** Subagents read their prompt from a
  file here; earlier runs received it directly. The E, Q and P2 comparison replies
  for 0.2.0 come from those earlier runs.
- **Untested parts.** No probe uses two method skills at once, a skill loaded by
  another skill, a user leaving a skill midway, or a skill whose reply list has no
  place for a material limit.
- **Same author.** The assistant that reviewed the proposal wrote the revision, the
  second-turn probe and its rubric, and ran the evaluation. The judges are the same
  model family.
