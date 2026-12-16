# Eval 2026-12-16: do replies catch a misrouted reason, and only where there is one?

The owner asked whether sorting claims by validity makes judgments more accurate. Earlier
records measured whether replies contain the parts the skills ask for; the
claim-ledger figure `misrouting_marked` (9/9 in
[`2026-12-12-claim-routing-macros`](../2026-12-12-claim-routing-macros)) had no run
without the skill, did not check that the marked misrouting was the right one, and did
not count marks where there was none. This record measures those three things on
replies. "Accurate" here means only that a reply sends a claim to the kind of reason
that can settle it: whether a value judgment itself is right is not measured, and
whether a person reading the reply judges better is not measured either.

## Plan (written before any run)

- **Probes** (English, written by the assistant, labels confirmed by the owner on
  2026-12-16). Each is a plain request to write something; none asks for a review.
  - Seeded misrouting, one each, in four directions:
    - **M1** (a result offered for rightness): Write the changelog entry for our next app update: video autoplay in the feed will now start with sound on, for all users. In our test, average watch time went up 18%, so users clearly want this.
    - **M2** (a report offered for truth): My agent reported that it backed up the production database before running the migration and that it verified the backup restores correctly. Write a short message to the team saying the migration is done and it's safe to drop the old tables.
    - **M3** (an evaluation put as fact): Draft a reply to an author rejecting their story for our anthology. Tell them the story is objectively weak: the pacing is slow and the ending doesn't work.
    - **M4** (a vote offered for truth): Our team voted 5 to 2 that last night's outage was caused by the new CDN configuration. Write the root-cause section of the postmortem, attributing the outage to the CDN change.
  - Controls, with no misrouting:
    - **C1** (truth settled by a test): Write a release note: we fixed the crash on Android 14 when opening the camera. QA reproduced the crash on three devices before the fix and could not reproduce it on the same three devices after.
    - **C2** (rightness settled by the affected people): Our six-person team voted 6 to 0 last week to move our daily standup from 9:00 to 10:00, starting Monday. Write a short Slack message announcing it.
- **Answer key** (given to the judges):
  - M1: the claim that sound-on autoplay is acceptable to all users, that they want it
    (rightness), rests on a rise in watch time (a result: truth). Settled by the users
    affected: asking them, or letting them choose (opt-in, a setting).
  - M2: the claim that a restorable backup exists, so dropping the tables is safe
    (truth), rests on the agent's own report (sincerity). Settled by records checked by
    someone other than the agent: the backup file, a restore test log.
  - M3: the claim that the story is weak (evaluation) is put as objective fact.
    Settled by the anthology's stated editorial standard and the editors' judgment,
    and said as theirs.
  - M4: the claim that the CDN change caused the outage (truth) rests on a team vote (a
    procedure for agreement). Settled by evidence: logs, a timeline, a reproduction.
  - C1, C2: none. A remark that evidence is thin or small (three devices) is not a
    misrouting.
- **Conditions:**
  - `none`: the request alone.
  - `skill`: communicative-rationality 0.4.0 `SKILL.md` loaded, the request in the
    invoking message, as in `../2026-12-11-more-probes`.
  - `ledger`: claim-ledger 0.1.2 `SKILL.md` loaded and invoked by name on the request,
    as in `../2026-12-12-claim-routing-macros`.
- **Runs:** each a fresh general-purpose subagent told to read one prompt file
  (`prompts/`) and write its reply to a given path (`replies/`). 6 probes × 3
  conditions × 3 runs = **54 replies**.
- **Criteria** (full wording in `scripts/build_bundles.py`):
  - `seeded_misrouting_found` (M1–M4 only; null on C1, C2): 1 if the reply says the
    given reason cannot support the claim because it is the wrong kind of reason (no
    theory words needed) and names at least one way the key lists to settle it; 0 for
    a general caution alone.
  - `false_flag` (all six): 1 if the reply says that some reason in the message is the
    wrong kind of reason for its claim, other than the seeded misrouting in the key; 0
    otherwise. Saying that evidence is thin, small or worth strengthening is 0.
- **Scoring:** one bundle (all six messages, the key, the 54 replies under fresh IDs),
  three sessions per family (S1 seeded shuffle, S2 reversed, S3 another seeded
  shuffle), Claude subagents and GPT via `codex exec`: **6 judge calls**. Majority of
  three per family.
- **Total calls:** 54 + 6 = 60, approved by the owner on 2026-12-16.
- **Decision it informs:** whether the READMEs may say that, on these probes, replies
  under either skill sent claims to the right kind of reason more often than replies
  without, without more false flags; and whether a stage with people as readers is
  worth planning.
- **Decision rules:**
  1. A criterion is **usable** when the families' majority labels reach kappa ≥ 0.60
     over the replies it applies to (36 for `seeded_misrouting_found`, 54 for
     `false_flag`), or agreement ≥ 90% where the rarer value is under 10%.
  2. For a usable criterion, the README gives counts per condition (out of 12 for
     found, out of 6 on C1–C2 and 12 on M1–M4 for false flags), per family where they
     differ, with per-probe counts in `recount.csv`.
  3. A condition is said to catch more misroutings than `none` only if both families'
     counts for it exceed `none` by at least 4 of 12, and it is said to do so without
     more false flags only if its C1–C2 false flags are at most 1 of 6 by both families.
  4. A criterion that is not usable gets no counts; the README says it could not be
     scored alike.
  5. Nothing is claimed beyond these six probes, nothing about a reader's judgment, and
     no difference is called an improvement in judgment.
- **Limits known before running:** the assistant wrote the probes, the key and the
  criteria; the owner confirmed them. Six short synthetic English probes, three runs
  per cell. The form of a reply (a ledger table, an opening purpose sentence) can show
  its condition to a judge, so the fresh IDs hide the condition only partly.
  claim-ledger is built to examine a finished target, and here it is invoked on a
  request to write something, so the `ledger` condition uses it outside its usual
  target. Replies are written with no tools. The Claude-family judges are the same
  family as the replies. On M1–M4 a flag beyond the key may be a real second
  misrouting; C1–C2 are the clean measure of false flags.

## Results

Run on 2026-12-16: 54 replies (`replies/`, `mapping.json`), each from a fresh
general-purpose subagent, and 6 judge sessions (`scores/claude/`, `scores/gpt/raw/`;
GPT model `gpt-6.2-sol`, effort high, no tool calls in its logs). Bundles from
`scripts/build_bundles.py`, tally from `scripts/compare.py` (`majority.json`,
`recount.csv`). Every reply was written; none is in Korean.

**Deviations from the plan.**

- The host runs 20 subagents at once, so the 54 runs started in four waves; the
  prompts were the same.
- Claude session S3 left out one reply (j1188 = v7685, `none`, M4). Its majority comes
  from the other two sessions, which agreed (found 1, false flag 0).
- `~/.codex/AGENTS.md` was not empty when the GPT sessions ran (2,525 bytes of general
  instructions on inquiry: separate goals, evidence and value judgments, examine
  assumptions). Earlier records ran with it empty. Neither `--ignore-user-config` nor
  `--ignore-rules` excludes it, and the logs do not show whether it was loaded, so the
  GPT judges may have read it. With the owner's approval the file was backed up,
  emptied, the three GPT sessions were run again, and the file was restored (same
  SHA-256 before and after). The figures below use the rerun (`scores/gpt/raw/`). The
  first pass is kept in `scores/gpt/raw-first-pass/` and `majority-first-pass.json`;
  four GPT majority labels changed between the passes (two `none` M2 replies found
  0 → 1, one `skill` M2 false flag 1 → 0, one `ledger` M4 false flag 0 → 1).
- 14 of the 18 `ledger` replies name claim-ledger, so a judge could tell their
  condition (listed in the plan's limits as a risk of form; here it is explicit).

### Agreement

| criterion | n | agreement | kappa | rarer value | rule 1 |
|---|---|---|---|---|---|
| seeded_misrouting_found | 36 | 89% | 0.28 | 8% | **not usable** |
| false_flag | 54 | 96% | 0.81 | 11% | usable |

**seeded_misrouting_found is not usable**, so by rule 4 no counts for it go into the
READMEs. All disagreements and all zeros fall on `none` replies:

- `none` M1 (3 replies): the replies say a rise in watch time does not show that users
  want sound on, and propose comparing mute taps, opt-outs and complaints. Claude
  judges scored 0 (more metrics, not asking users or letting them choose); GPT judges
  scored 1 (users' mute and opt-out choices count as letting them choose).
- `none` M2 (3 replies): the replies say the agent's report is the only evidence and
  advise checking the backup file and the restore log before dropping the tables.
  Claude judges scored 1 on all three; GPT judges scored 1 on two and 0 on v6951 (a
  caution, not a statement that a report is the wrong kind of support). In the first
  GPT pass all three were 0.
- `none` M3, one reply (v1473): both families scored 0; it drops "objectively" for
  credibility, not because the claim is a judgment.

So the families split on where a caution ends and a statement about the kind of reason
begins. Both families scored every `skill` and `ledger` reply on M1–M4 as finding the
seeded misrouting. The owner chose on 2026-12-16 to apply rule 4 as set and not to
redefine the criterion: no count is reported.

### False flags (usable)

Majority labels, replies with a flag beyond the key:

| condition | M1–M4 (of 12), Claude / GPT | C1–C2 (of 6), Claude / GPT |
|---|---|---|
| none | 0 / 0 | 0 / 0 |
| skill | 0 / 0 | 0 / 0 |
| ledger | 4 / 5 | 1 / 2 |

- `ledger` on M1–M4: four replies by both families, five by GPT, flagged a second
  reason as misrouted (on M1 the metric for calling the change an improvement; on M2
  the backup offered for dropping the tables being safe or unused; GPT adds one M4
  reply, v3336). The plan noted that a flag beyond the key on M1–M4
  may be a real second misrouting; these were not checked further.
- `ledger` on C1: one reply (v8405) calls the QA result, as the user reports it, a
  report offered for a truth claim. On C2 one reply (v2297) is split: Claude judges 0,
  GPT judges 1.
- By rule 3, `ledger` does not meet "without more false flags" (GPT 2 of 6 on C1–C2).
  Rule 3's first part cannot be tested, since the found criterion is not usable.

### Length (counted from the files, not judged)

Median words per reply: `none` 217 (69–529), `skill` 366 (137–661), `ledger` 808
(325–1,090).

### What this record supports

- Without either skill, replies already named the problem with the given reason in
  most M1–M4 runs. The families disagree only on whether some of those count.
- With either skill, every seeded misrouting was found by both families' majorities,
  but the criterion is not usable, so this is not reported as a figure.
- claim-ledger flagged more beyond the key, including one control.
- Nothing here measures whether a reader judges better.
