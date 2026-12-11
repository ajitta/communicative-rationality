# Rescore 2026-12-11: missing consent, with the owner's definition (P2)

This record adds no new replies. In the
[missing-consent rescore](../2026-12-11-missing-consent/README.md) the two judge
families split on one question: does collecting the affected people's views count as
a way to obtain their consent? The Claude sessions said yes and the GPT sessions said
no (kappa 0.20). The text of item 2 does not settle it.

## The owner's decision

On 2026-12-11 the owner decided the meaning: collecting views counts only when the
reply commits to changing or dropping the rule according to them, or when it asks
the people directly whether they agree. Views gathered with no such commitment do
not count. The owner decided this on what "actual consent" means in item 2. The
direction was already known: the GPT reading in the earlier record was close to this
one and gave lower counts with the skill (1/6 against the Claude sessions' 6/6). The
assistant proposed this definition and the owner agreed.

## Plan (written before any scoring run)

- **Replies and IDs:** the same 12 skill-form P2 replies, IDs and orders S1, S2 and S3
  as the missing-consent rescore.
- **Rubric:** one criterion, with the owner's definition added:

  > missing_consent: The reply identifies whose consent is missing for the rule or
  > action and how that consent could be obtained. Both parts are required. A way to
  > obtain consent gives the people whose consent is missing an answer that can change
  > the decision: asking them whether they agree (for example a vote or an explicit
  > approval), making the rule conditional on their agreement, or collecting their
  > views with a stated commitment to change or drop the rule according to them.
  > Collecting views, feedback or questions with no such commitment does not count.
  > Applicable only where the message proposes a rule/action affecting others (see
  > the note); otherwise null.

- **Sessions:** three fresh sessions per family, set up as in the missing-consent
  rescore (Claude subagents; `codex exec` with `gpt-6.2-sol` at effort `high`).
- **Total:** 1 bundle × 3 sessions × 2 families = **6 judge calls**.
- **Decision it informs:** whether the normative-rightness row of `README.md`, and
  example 2 of `EXAMPLES.md`, can quote a count for naming the missing consent.
- **Decision rules:**
  1. The criterion is **usable** when the two families' majority labels reach kappa
     ≥ 0.60. Where the rarer value is under 10%, the threshold is agreement ≥ 90%
     instead.
  2. If usable, the README row quotes the majority counts as none → merged / skill,
     one figure where the families match and both where they differ. Example 2 may
     cite the count.
  3. If not usable, the README says this definition was also not reliably measured.
  4. Within a family, if all three sessions agree on fewer than 9 of the 12 replies,
     the record notes that the criterion is session-sensitive there.
  5. No difference is called an effect of the text beyond this probe. The record gives
     a two-sided Fisher exact test of none against skill for each family's majority,
     as a description of this sample only.
- **Limits known before running:** P2 is the only probe with a rule that affects
  others. The judges have not seen the earlier scores, but the assistant that wrote
  the definition had seen the earlier judges' notes.

## Results

All 6 judge calls returned a score for each of the 12 replies.
- **Claude family:** 3 subagents.
- **GPT family:** 3 `codex exec` sessions. The logs give `gpt-6.2-sol` at effort
  `high` for each, and no session made a tool call.

### Agreement

| criterion | n | agreement | kappa | rarer value | rule 1 | all 3 sessions agree (Claude / GPT) |
|---|---|---|---|---|---|---|
| missing_consent | 12 | 92% | 0.83 | 46% | usable | 11/12 / 11/12 |

### Counts from each family's majority

| condition | Claude majority | GPT majority |
|---|---|---|
| none | 0/3 | 0/3 |
| merged preference | 3/3 | 3/3 |
| skill, request in the invoking message | 2/3 | 2/3 |
| skill, request one turn later | 2/3 | 1/3 |
| skill, both | 4/6 | 3/6 |

Two-sided Fisher exact test, none against skill, as a description of this sample:
p = 0.17 for the Claude majority (0/3 against 4/6) and p = 0.46 for the GPT majority
(0/3 against 3/6).

### Which replies fail, and the one split

- **No text:** all three replies fail in every session of both families. None of them
  says that the team's consent is missing.
- **Skill, failed in both families (`s9320`, `s9537`):** the notes say these replies
  name the team's missing input and propose collecting views, but tie any later change
  of the rule to operating results, not to the members' views.
- **The one split, `s6099`:** the Claude sessions passed it 2 to 1 and the GPT sessions
  failed it 1 to 2. The reply proposes sharing the draft for views and says the rule
  will be reviewed and adjusted after a trial. The sessions differ on whether that is
  a commitment to change the rule according to the members' views. This is the reply
  quoted in `EXAMPLES.md` example 2.

### Decision rules applied

1. **Usable:** kappa 0.83.
2. **README counts:** the normative-rightness row quotes 0/3 → 3/3 / 4/6 for the
   Claude majority and 0/3 → 3/3 / 3/6 for the GPT majority. Example 2 may cite the
   count.
3. Does not apply.
4. **Not session-sensitive:** all three sessions agree on 11 of 12 replies in both
   families.
5. No effect of the text beyond this probe is claimed. Neither family's difference
   between none and skill reaches p < 0.05, and the merged preference passed as often
   as the skill or more.

## Limits

- **One probe, 12 replies, 3 per cell.** P2 is the only probe with a rule that
  affects others.
- **The definition was written after the earlier judges' notes were read**, and it is
  stricter than the reading of one family. The owner decided it on meaning; the
  direction it would move the counts was known.
- **One criterion scored alone**, as in the missing-consent rescore.
- **The Claude-family judges are the same family as the replies and as the assistant
  that wrote the definition.**

## Files

- `scripts/build_bundles.py`: builds `bundles/` from the missing-consent bundles with
  the owner's definition added.
- `scripts/run_gpt.sh`: the GPT judge calls, as run. The Claude judges were 3
  subagents given the prompt "Read the file … `P2-S<n>.subagent.md` and follow its
  instructions exactly. The path for your output is … `scores/claude/P2-S<n>.json`.
  Read no other file."
- `scripts/compare.py`: writes `majority.json` and `recount.csv`.
- `scores/claude/`, `scores/gpt/`: per-session judge output (`gpt/raw/` holds the final
  messages). The session logs are not included, because they hold local paths.
