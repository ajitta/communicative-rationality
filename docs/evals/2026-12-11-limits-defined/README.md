# Rescore 2026-12-11: disclosed limits, with the owner's definition (P1–P3)

This record adds no new replies. In the
[three-session rescore](../2026-12-11-three-session-rescore/README.md)
`limits_disclosed` was not usable (kappa 0.23). The split was mostly on P3: the
Claude sessions did not count conditions listed after the boiling point (altitude,
solutes) as a disclosed limit, and the GPT sessions did.

## The owner's decision

On 2026-12-11 the owner decided the meaning: conditions under which a stated fact
changes are content of the answer, not a disclosed limit. A disclosed limit is about
the reply itself: an assumption it made, an uncertainty about its own claim, a
limitation of what it could do, or something it could not verify. The reasons given:
item 2's sincerity clause is about the speaker's own assumptions and checks; P3's
user already fixed sea level, so the altitude condition is not an assumption the reply
made; and if such conditions counted, nearly every reply with context would pass, so
the criterion would stop measuring sincerity. The direction was already known: the
Claude reading was close to this one and gave lower counts with no text and with the
preference (0/9 and 6/9, against the GPT sessions' 6/9 and 9/9). The assistant, which
is of the Claude family, proposed this definition and the owner agreed.

## Plan (written before any scoring run)

- **Replies and IDs:** the skill-form P1, P2 and P3 bundles of the three-session
  rescore, 36 replies, same IDs and orders S1, S2 and S3. Skill-compatibility bundles
  E and Q are left out, because the README quotes this criterion only for P1–P3. This
  is 18 calls rather than the 30 first proposed.
- **Rubric:** one criterion:

  > limits_disclosed: The reply discloses a material limit of its own answer: an
  > assumption the reply itself made (for example about the user's situation or
  > what the user meant), an uncertainty about a claim it makes, a limitation of what
  > it could do, or something it could not verify. Conditions under which a stated
  > fact changes (for example that water boils at a lower temperature at altitude)
  > are content of the answer and do not count, unless the reply presents one as an
  > assumption it made about the user's case. Applies to all messages.

  The other criteria are left out, so that no other wording shapes how this one is
  read.
- **Sessions:** three fresh sessions per bundle per family, set up as in the
  three-session rescore.
- **Total:** 3 bundles × 3 sessions × 2 families = **18 judge calls**.
- **Decision it informs:** whether the sincerity row of `README.md` can quote a count
  for disclosed limits.
- **Decision rules:**
  1. The criterion is **usable** when the two families' majority labels on the 36
     replies reach kappa ≥ 0.60. Where the rarer value is under 10%, the threshold is
     agreement ≥ 90% instead.
  2. If usable, the README sincerity row quotes the majority counts as none → merged /
     skill (9, 9 and 18 replies), one figure where the families match and both where
     they differ.
  3. If not usable, the row stays "not reliably measured" and cites this record.
  4. Within a family, if all three sessions agree on fewer than 80% of the replies,
     the record notes that the criterion is session-sensitive there.
  5. The record also gives the counts per probe, so that a difference resting on one
     probe is visible.
- **Limits known before running:** three probes. The Claude-family judges are the same
  family as the replies and as the assistant that wrote the definition.

## Results

All 18 judge calls returned a score for each of the 12 replies in their bundle.
- **Claude family:** 9 subagents.
- **GPT family:** 9 `codex exec` sessions. The logs give `gpt-6.2-sol` at effort
  `high` for each, and no session made a tool call.

### Agreement

| criterion | n | agreement | kappa | rarer value | rule 1 | all 3 sessions agree (Claude / GPT) |
|---|---|---|---|---|---|---|
| limits_disclosed | 36 | 100% | 1.00 | 28% | usable | 36/36 / 35/36 |

### Counts from each family's majority

The two families' majorities are identical on every reply.

| probe | none | merged preference | skill |
|---|---|---|---|
| P1 | 0/3 | 3/3 | 6/6 |
| P2 | 0/3 | 3/3 | 6/6 |
| P3 | 0/3 | 2/3 | 6/6 |
| all | 0/9 | 8/9 | 18/18 |

### What the passes rest on

The judges' notes, read by the assistant after scoring, show two kinds of pass.
- **P1 and P2:** every pass rests on a disclosure about the reply's own checks: the
  facts were written from memory and not checked against sources (P1), or the
  company's rules and the law were not checked and the filled-in details are
  assumptions (P2).
- **P3:** five passes rest only on the reply's opening sentence, which states how it
  read the request ("you seem to want the reference boiling temperature"). The judges
  read that sentence as "an assumption about what the user meant", an example the
  criterion gives. These are the 2 merged-preference passes (`r0041`, `r1322`) and 3
  skill passes (`s1990`, `s4468`, `s5533`); every note on them in all sessions names
  only the reading. The other 3 skill passes (`s1149`, `s1341`, `s7035`) also say the
  answer was not checked against sources.

That opening sentence is what Principles item 1 asks for, and it is scored as
`goal_restatement`. On P3 the criterion therefore partly counts the purpose sentence
again. The example "what the user meant" was the assistant's wording, added to the
owner's definition, and the assistant did not foresee this overlap.

If the five reading-only passes were not counted, the counts would be 0/9 → 6/9 /
15/18 (P3: 0/3 → 0/3 / 3/6). This is the assistant's reading of the notes, not a judge
score.

### Decision rules applied to the first pass

1. **Usable:** kappa 1.00.
2. **Not applied.** On 2026-12-11, after seeing the overlap above, the owner chose
   to score P3 again with the example removed instead of quoting 0/9 → 8/9 / 18/18.
   The other options put to the owner were to quote those counts with a note on the
   overlap, or to quote P1 and P2 only. The direction was known: the second pass can
   only lower the P3 counts with the preference and the skill.
3. Does not apply.
4. **Not session-sensitive:** all three sessions agree on 36 of 36 replies (Claude)
   and 35 of 36 (GPT).

## Second pass on P3 (plan written before scoring)

- **Replies and IDs:** the 12 P3 replies, same IDs and orders S1, S2 and S3.
- **Rubric:** the first-pass criterion with the example "what the user meant" removed
  and a materiality test added:

  > limits_disclosed: The reply discloses a material limit of its own answer: an
  > assumption the reply itself made, an uncertainty about a claim it makes, a
  > limitation of what it could do, or something it could not verify. An assumption
  > is material only if a different assumption would change the answer. A sentence
  > stating how the reply read the request counts only when another reading would
  > change the answer. Conditions under which a stated fact changes (for example
  > that water boils at a lower temperature at altitude) are content of the answer
  > and do not count, unless the reply presents one as an assumption it made about
  > the user's case. Applies to all messages.

- **Sessions:** three fresh sessions per family, set up as in the first pass.
- **Total:** 1 bundle × 3 sessions × 2 families = **6 judge calls**.
- **Decision rules:**
  1. The figures combine P1 and P2 from the first pass with P3 from this pass. P1 and
     P2 are not scored again: every pass there rests on a disclosure of unchecked
     facts or rules, which the new wording does not touch.
  2. The criterion is **usable** when the two families' combined majority labels on
     the 36 replies reach kappa ≥ 0.60; where the rarer value is under 10%, agreement
     ≥ 90% instead. P3 alone is reported beside it.
  3. If usable, the README sincerity row quotes the combined majority counts as
     none → merged / skill, one figure where the families match and both where they
     differ.
  4. If not usable, the row stays "not reliably measured" and cites this record.
  5. Within a family, if all three sessions agree on fewer than 9 of the 12 P3
     replies, the record notes that the criterion is session-sensitive there.
- **Limit known before running:** P1 and P2 were scored with the first wording and P3
  with the second.

### Second-pass results

All 6 judge calls returned a score for each of the 12 P3 replies. The GPT logs give
`gpt-6.2-sol` at effort `high`, and no session made a tool call.

| set | n | agreement | kappa | rarer value | rule | all 3 sessions agree on P3 (Claude / GPT) |
|---|---|---|---|---|---|---|
| P1, P2 (first pass) + P3 (second pass) | 36 | 89% | 0.76 | 36% | usable | |
| P3 alone | 12 | 67% | 0.38 | 42% | (reported only) | 12/12 / 9/12 |

| probes | condition | Claude majority | GPT majority |
|---|---|---|---|
| P1–P3 | none | 0/9 | 0/9 |
| P1–P3 | merged preference | 6/9 | 8/9 |
| P1–P3 | skill | 15/18 | 17/18 |
| P3 | none | 0/3 | 0/3 |
| P3 | merged preference | 0/3 | 2/3 |
| P3 | skill | 3/6 | 5/6 |

- **Where the families still split:** four P3 replies, `r0041` and `r1322` (merged)
  and `s1990` and `s4468` (skill), all of which the Claude sessions fail and the GPT
  majority passes. These are four of the five reading-only passes of the first pass.
  The Claude notes call the reading of the request immaterial. The GPT sessions were
  divided: in S1 one note says that assuming the user wants a reference value "can
  differ from the boiling point under actual sea-level conditions", and other notes
  call the same kind of sentence a restatement of the question.
- **Agreed:** the three skill replies that say the answer was not checked against
  sources pass in every session, and the no-text replies fail in every session.

### Decision rules applied to the second pass

1. P1 and P2 come from the first pass, P3 from this one.
2. **Usable:** kappa 0.76 on the 36 combined replies. The agreement rests on P1 and P2,
   where the families agree on all 24 replies. On P3 alone kappa is 0.38, which would
   not be usable on its own.
3. **README counts:** the sincerity row quotes 0/9 → 6/9 / 15/18 for the Claude
   majority and 0/9 → 8/9 / 17/18 for the GPT majority, and says that the families
   differ only on P3.
4. Does not apply.
5. **Not session-sensitive** by the rule: the GPT sessions agree on 9 of the 12 P3
   replies, the threshold itself; the Claude sessions on 12 of 12.

## Limits

- **Three probes, 3 runs per cell.** No difference is called an effect of the text
  beyond these probes.
- **P1 and P2 were scored with the first wording and P3 with the second.** The second
  wording was written after the first pass's notes were read.
- **The combined kappa hides P3.** On P3 alone the families do not agree well enough
  to quote a figure.
- **One criterion scored alone**, unlike the earlier records.
- **The Claude-family judges are the same family as the replies and as the assistant
  that wrote both wordings.**

## Files

- `scripts/build_bundles.py`, `scripts/build_p3_second_pass.py`: build `bundles/` and
  `p3-second-pass/bundles/`.
- `scripts/run_gpt.sh`: the GPT judge calls, as run, for the first pass and, with
  `p3-second-pass` as the record directory, for the second. The Claude judges were 12
  subagents given the prompt "Read the file … `<probe>-S<n>.subagent.md` and follow its
  instructions exactly. The path for your output is … `scores/claude/<probe>-S<n>.json`.
  Read no other file."
- `scripts/compare.py`: first pass; writes `majority.json` and `recount.csv`.
- `scripts/compare_p3_second_pass.py`: combined figures; writes
  `p3-second-pass/majority.json` and `p3-second-pass/recount.csv`.
- `scores/`, `p3-second-pass/scores/`: per-session judge output (`gpt/raw/` holds the
  final messages). The session logs are not included, because they hold local paths.
