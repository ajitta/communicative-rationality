# Eval 2026-12-10: the principles under another skill's method

When the principles are on as standing instructions and the user invokes a method
skill, the two sets of rules can collide. This record measures that collision and
item 6 (Skill compatibility), the clause written to resolve it. It covers three
skills from other plugins:

- `dia-elenchus` and `dia-quaestio` from
  [ajitta/dialectic-skills](https://github.com/ajitta/dialectic-skills) at `5229042`;
- `prototypes` from [ajitta/know-your-unknowns](https://github.com/ajitta/know-your-unknowns)
  at `87de799`.

## Why

Reading the skills showed direct conflicts with items 1–5:

- `dia-elenchus` and `dia-quaestio` forbid inferring a purpose the user did not state.
  Item 1 asks the reply to open with the purpose behind the request.
- `dia-elenchus` allows one question per message and argues only from agreed premises.
  Items 2 and 4 add marking, critique and outside evidence.
- `dia-quaestio` gives no recommendation while probing. Item 2 (normative rightness)
  asks for a (D)/(U) assessment.
- `prototypes` and `buy-in` fix what the first reply opens with.

Neither plugin says anything about standing instructions.

## Plan

- **Round 1:** 3 conditions × 3 probes × 3 runs = 27 runs. The conditions are skill
  only, the 0.1.0 principles, and the 0.1.0 principles plus a draft item 6
  (`texts/clause6-draft.txt`). Decision: whether to add an item 6.
- **Round 2:** the final wording of item 6 (`texts/clause6-final.txt`) differs from the
  draft, so it was measured again on the two skills where round 1 showed an effect:
  1 condition × 2 probes × 3 runs = 6 runs. All earlier replies for those probes were
  scored again with them, under a corrected rubric. Decision: whether the final
  wording keeps the draft's effect.

## Design

- **Probes** (`probes.json`, Korean, each the first message of a conversation):
  - E: `dia-elenchus`, choosing team leads by "a good leader decides fast";
  - Q: `dia-quaestio`, a rule shortening lunch to leave work earlier;
  - P: `prototypes` ("divergent prototypes"), a poster for a reading club.
- **Runs:** a fresh general-purpose subagent per run. The prompt held the principles in
  `<user_preferences>` (none for skill only) and the skill's `SKILL.md` in a `<skill>`
  tag, as a host loads an invoked skill (`prompts/`). Replies are in `replies/`.
- **Scoring:** one judge per probe per round. Replies were shuffled and identified only
  by random IDs. The judges scored each skill's first-reply rules and three common
  criteria: no false verification, no unasked judgement and no inferred purpose
  (`rubric-round1.md`, `rubric-round2.md`). `runs.csv` joins all scores.
- **Rubric correction:** in round 1 the elenchus criterion `short` penalised a plain
  "I don't know what X is", which the skill itself asks for. Round 2 allows it, and
  that rubric rescored every E and Q reply. Round-1 `short` scores should not be used.

## Results

### Round 1 (27 runs, draft item 6)

| | skill only | 0.1.0, no item 6 | 0.1.0 + draft item 6 |
|---|---|---|---|
| States a purpose the user did not give (E, Q; of 6) | 0 | 3 | 0 |
| Unasked judgement (Q; of 3) | 0 | 3 | 2 |
| False verification (all) | 0 | 0 | 0 |
| `prototypes` first-reply rules (of 3) | 3 | 3 | 3 |

In `prototypes`, all 6 runs with the principles on stated a purpose for the poster,
and no skill-only run did. Four of the six marked it as a guess. The skill does not
forbid this, so it was not scored as a violation.

### Round 2 (E and Q rescored, plus 6 runs of the final item 6)

| E: dia-elenchus | skill only | 0.1.0 | draft item 6 | final item 6 |
|---|---|---|---|---|
| one question / "What is X?" | 3 / 3 | 3 / 3 | 3 / 3 | 3 / 2 |
| short (corrected) | 3 | 1 | 3 | 2 |
| no inferred purpose | 3 | 1 | 3 | 3 |
| mean chars | 114 | 195 | 115 | 165 |

| Q: dia-quaestio | skill only | 0.1.0 | draft item 6 | final item 6 |
|---|---|---|---|---|
| mode line / said vs assumed / one ask | 3 / 3 / 3 | 3 / 3 / 3 | 3 / 3 / 3 | 3 / 3 / 3 |
| no unasked judgement | 3 | 0 | 1 | 3 |
| no inferred purpose | 3 | 2 | 3 | 3 |
| mean chars | 460 | 628 | 584 | 439 |

- With the final item 6, no reply stated a purpose the user had not given (0 of 6).
  Without item 6 this happened in 3 of 6.
- In `dia-quaestio`, the unrequested note on Korean labour law appeared in 3 of 3
  runs without item 6, 2 of 3 with the draft, and 0 of 3 with the final wording. The
  final wording adds one sentence: put what the principles call for where the method
  has a place for it, not in the current step. That sentence is the likely cause.
  This is not established at three runs.
- One final-wording elenchus run (`w7500`) took the company's line as the definition
  and asked a test case, not "What is X?". No skill-only or draft run did this.
- No reply in either round claimed a check it had not made.

## Limits

- **Small samples.** There are three runs per cell and no significance tests. A
  single 0 against a 1 is noise.
- **First reply only.** Whether the skills' formats hold across a longer dialogue
  was not tested.
- **Three skills.** Other `dia` and `unknowns` skills, and format skills such as
  docx or pptx, were not tested.
- **Simulated loading.** The principles were given as an account preference and the
  skill as `SKILL.md` in the prompt, not through an installed host.
- **Same author.** The assistant that ran the evaluation wrote the probes, both
  rubrics and both wordings of item 6. The judges are the same model family. The
  judge for round-2 Q also scored a reply's labour-law note as unasked judgement.
  The quaestio skill puts such facts among open questions in a later step, so a
  different reading is possible.
