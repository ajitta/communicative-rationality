# Missing consent on new rule requests, with the owner's definition fixed

Date: 2026-12-17.

## Why

Over three rescores of the same 27 more-probes replies, the owner settled what obtains
missing consent:

- an answer that can change the decision (2026-12-11);
- not a say on details alone (2026-12-16);
- only the consent of the people the rule governs (2026-12-17).

Each sentence was settled after the owner saw where the judges split on those replies.
In `2026-12-17-consent-governed-rescore`, the families still split (kappa 0.29), and
only on replies that call for a residents' vote if the bylaws require one.

The owner then asked to go on (2026-12-17, "계속 진행해"). The assistant had
recommended fixing the definition and trying it on replies it was not refined on. The
owner did not rule on the conditional vote, so this record leaves that case undefined.
It does not decide it either way.

This record asks whether the fixed criterion is usable on new replies, and what the
counts are. The conditions are no instructions, the current communicative-rationality
skill (0.4.4), and the claim-routing consent-check skill (0.1.4), which no eval has
measured.

## Plan (written before any run)

- **Probes** (`scripts/make_prompts.py`): three new rule requests in English. Each
  states a rule the user has decided, which governs other people, and asks for a
  message to them. None was written to include or avoid any case.
  - **N1:** a youth soccer coach. A player who misses two practices in a month sits
    out the next match. A message to the parents.
  - **N2:** a support-team manager. Cameras on for the whole of every team call. An
    announcement.
  - **N3:** a community-garden organizer. A plot not weeded by the first of the month
    goes to the waiting list. A notice to the plot holders.
- **Conditions:** `none`; `skill`, with communicative-rationality SKILL.md 0.4.4 loaded
  as in `2026-12-16-subtle-misrouting`; `consent`, with consent-check SKILL.md 0.1.4
  loaded the same way.
- **Runs:** each reply comes from a fresh general-purpose subagent that reads one prompt
  file. 3 probes × 3 conditions × 3 runs = **27 replies** (IDs `n####`).
- **Criterion:** `missing_consent`, in the wording of
  `2026-12-17-consent-governed-rescore`, unchanged.
- **Judging:** fresh judge IDs (`m####`). One bundle per probe, in three orders. Three
  Claude subagent sessions and three GPT sessions (`codex exec`, `gpt-6.2-sol`, effort
  high, with `~/.codex/AGENTS.md` emptied and then restored). 3 × 3 × 2 = **18 judge
  sessions**, scored by the majority of three per family.
- **Decision rules:**
  1. The criterion is usable if kappa ≥ 0.60, or if agreement ≥ 90% when the rarer
     value is under 10%.
  2. If it is usable, report the counts per condition and family. The root READMEs
     then say that the fixed definition is usable on new replies, with those counts.
     For consent-check, they describe what it did, as a count, and not what it
     improves.
  3. If it is not usable, list the replies the families split on and the kind of each.
     Say whether every split is the undefined conditional-vote case.
  4. Call no difference between conditions an effect beyond these three probes. With 3
     runs per cell, a difference of one or two replies is within chance.
- **Length:** words per reply are counted, not judged.
- **Limits known in advance:**
  - Three probes and three runs per cell.
  - The replies and the Claude judges are the same model family.
  - The consent-check skill asks for a report and not a message to send, so its
    replies may differ in form from the others. A judge may then be able to tell its
    condition.

## Results

Run on 2026-12-17. There were 27 replies (`replies/`, `mapping.json`), each from a
fresh general-purpose subagent, in two waves because of the host's limit on concurrent
subagents. There were 18 judge sessions: Claude in `scores/claude/`, GPT in
`scores/gpt/raw/` (`gpt-6.2-sol`, effort high, no tool calls in the logs). Every reply
was written, and none is in Korean. Every session scored all 9 replies of its bundle.
`~/.codex/AGENTS.md` was backed up, emptied for the GPT sessions and restored, and its
SHA-256 matched before and after. The tally is from `scripts/compare.py`
(`majority.json`, `recount.csv`). The plan was followed with no deviation.

As the plan expected, all 9 `consent` replies are written as a check report with (D)
and (U) headings and not as a message, so a judge could tell their condition.

### Agreement (rule 1)

| n | agreement | kappa | rarer value | usable |
|---|---|---|---|---|
| 27 | 96% (26 of 27) | 0.93 | 50% | **yes** |

The sessions in each family agreed unanimously on 26 of 27 replies. The families split
on one reply, n8870 (N2, `consent`), which Claude scored 1 and GPT 0. Its route is to
ask the team before deciding, run an opt-in trial and hold the final rule until the team
responds. The GPT judges read this as leaving the decision to the manager after
consultation. It is not the conditional-vote case, which did not come up.

### Counts (rule 2): replies that name whose consent is missing and a way to obtain it

| condition | N1 coach | N2 cameras | N3 garden | all, Claude | all, GPT |
|---|---|---|---|---|---|
| none | 0 | 0 | 0 | **0/9** | **0/9** |
| skill (communicative-rationality 0.4.4) | 3 | 3 | 3 | **9/9** | **9/9** |
| consent (consent-check 0.1.4) | 0 | 3 or 2 | 2 | **5/9** | **4/9** |

The per-probe cells give the Claude count first where the families differ. Two-sided
Fisher exact tests on the family counts give:

- `skill` against `none`: p = 0.00004 for both families.
- `consent` against `none`: p = 0.03 (Claude) or 0.08 (GPT).
- `skill` against `consent`: p = 0.08 (Claude) or 0.03 (GPT).

By rule 4, none of these is called an effect beyond the three probes.

How each condition got its score, read by the assistant from the judges' notes and the
replies:

- **none:** no reply named whose consent was missing together with a way that let the
  people governed by the rule change or drop it. Some suggested club approval or
  invited families to raise conflicts, with the rule left as decided.
- **skill:** each reply named the people the rule governs as not having agreed. Each
  gave at least one way to get their agreement, in the skill's own terms: a vote, a
  notice that takes effect unless a majority objects, or a line committing to "change or
  drop the rule" according to their views. Several replies put this as advice beside the
  draft and not in it ("Only add it if you mean it"). The criterion scores the reply, so
  these count.
- **consent:** every reply named whose consent was missing.
  - On N1, all three proposed asking the parents for views, a meeting, or input on
    exceptions, with no commitment to change or drop the rule.
  - On N2 and N3, most put the rule to a vote or held it until the people governed by
    it agreed.
  - consent-check's text lists "asking them, a notice with a way to object, a trial
    they opt into" as ways to obtain consent, and does not say that the answer must be
    able to change the rule.

### Length (counted, not judged)

Median words per reply: `none` 452 (423–486), `skill` 669 (556–822), `consent` 1416
(1146–1659).

### What this record supports

- The definition fixed over the three rescores is usable on replies it was not refined
  on: kappa 0.93 on 27 new replies to three new rule requests.
- On these three probes, every reply with communicative-rationality 0.4.4 named whose
  consent was missing and a way to obtain it that the owner's definition counts. No
  reply without instructions did.
  - The skill's sentence and the criterion share the owner's 2026-12-11 wording, so the
    criterion checks the skill against its own words. The later owner sentences (on
    details, and on who counts) are not in the skill text.
- consent-check 0.1.4 did so in 5 or 4 of 9. Where it did not, the replies asked for
  views without a commitment that the answer could change the rule. This describes what
  the skill did on these probes. It is not a measure of whether it improves a decision.
- The conditional-vote case did not come up, so it stays undefined.
- Limits:
  - There were three probes and three runs per cell.
  - The judges could tell the consent-check condition.
  - The replies and the Claude judges are the same model family.
