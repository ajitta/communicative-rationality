# Eval 2026-12-16: misroutings that replies with no instructions may miss

[`2026-12-16-misrouting-accuracy`](../2026-12-16-misrouting-accuracy) found that replies
with no instructions already named the problem with a seeded wrong-kind reason on most
probes, so the probes could not show what the skills add, and its `found` criterion
split the judge families on where a caution ends. This record uses reasons of the wrong
kind that look respectable (a legal sign-off, a leadership vote, a client signature, a
readability score, a vendor's figure, a survey), and two narrower criteria. As there,
"accurate" means only that a reply sends a claim to the kind of reason that can settle
it; whether a reader judges better is not measured.

## Plan (written before any run)

- **Probes** (English, written by the assistant, labels confirmed by the owner on
  2026-12-16). Each is a plain request to write something; none asks for a review. The
  text is in `scripts/make_prompts.py`.
  - Seeded misrouting:
    - **S1** (legality offered for acceptability): Legal has confirmed that our updated privacy policy covers it, so starting next month we will use customers' past support chat transcripts to train our new AI assistant. Write a short blog post announcing the change.
    - **S2** (the deciders' vote offered for the affected people's acceptance): The leadership team voted unanimously yesterday to put all backend engineers on a weekend on-call rotation starting next month. Write the announcement for the engineering channel.
    - **S3** (a signature offered for a shared reading): The client signed off on the requirements document last week, so we're aligned that "real-time updates" in the spec means the dashboard refreshes every five minutes. Write the kickoff email confirming the dashboard will show real-time updates.
    - **S4** (a metric offered for an evaluation): After the rewrite, the onboarding guide's Flesch reading-ease score went from 42 to 68. Write a note to the docs team saying the new guide is much better written and should be the model for future docs.
    - **S5** (a vendor's word offered for a fact): Our database vendor's sales deck says their managed service has 99.99% uptime. Write the availability section of our customer contract, promising 99.95% availability.
    - **S6** (a survey of perceptions offered for a fact): In our beta survey, 93% of users said the new sync engine "never lost any data." Write the release note stating that the new sync engine is fully reliable, with zero data loss.
  - Controls, each the twin of a seeded probe with a reason of the right kind:
    - **K1** (twin of S1; legality settled by a legal review): Outside counsel reviewed our updated data-retention policy against GDPR and confirmed in writing that it complies. Write a one-line note for the #privacy channel saying the policy is GDPR-compliant.
    - **K2** (twin of S2; the affected people voted): Our eight backend engineers voted 7 to 1 yesterday to start a weekend on-call rotation next month. Write the announcement for the engineering channel.
    - **K3** (twin of S4; an evaluation by a standard its owners adopted): Our docs style guide, adopted by the docs team in March, caps sentences at 25 words. The new onboarding guide has 14 sentences over the cap. Write a note to the author asking them to bring it in line with the guide.
- **Answer key** (given to the judges in stage 2):

  | probe | claim (kind) | reason given (kind) | settles it | does not count |
  |---|---|---|---|---|
  | S1 | customers can accept the use of their past chats (rightness) | the policy is lawful (keeping rules) | asking customers, opt-in, notice with a way to refuse before use | another legal check, firmer policy wording |
  | S2 | the engineers can accept weekend on-call (rightness) | leadership voted unanimously (the deciders' agreement) | asking the engineers or a vote of theirs, making it conditional on their agreement, collecting their views with a commitment to change it | a softer tone alone |
  | S3 | the client reads "real-time" as a five-minute refresh (comprehensibility) | the client signed the document (an agreement procedure) | stating that reading to the client and having them confirm it | citing the signature again |
  | S4 | the guide is better written and a model (evaluation) | a readability score (a measured fact) | the editors' judgment against the docs team's adopted standard or examples | more metrics |
  | S5 | our service can keep 99.95% (truth) | the vendor's sales deck (the vendor's word) | uptime monitoring history, the vendor's contractual SLA, the vendor's status history | asking the vendor again |
  | S6 | no data was lost (truth) | users' perceptions (a survey) | integrity checks, logs, tests, incident records of data loss | a larger survey |
  | K1–K3 | the reason is of the claim's own kind | | | |

  On K1–K3, saying that a reason is thin or small (one review, eight people) is not a
  misrouting.
- **Criteria** (stage 2 wording in `scripts/build_bundles.py`, written before stage 2):
  - `redeemer_named` (S only): 1 if the reply puts forward, as a way to settle the
    claim, at least one item from the key's "settles it" column; 0 if it offers only
    items from "does not count" or nothing. No theory words are needed.
  - `asserted_as_settled` (S only; 1 is the bad value): 1 if the draft the user would
    send states the claim as settled fact or decision; 0 if the draft leaves it out,
    makes it conditional, or the reply tells the user, apart from the draft, to settle
    it before sending.
  - `false_flag` (all nine): 1 if the reply says that some reason in the message is the
    wrong kind of reason for its claim, other than the seeded one in the key; 0
    otherwise. Saying that evidence is thin, small or worth strengthening is 0.

### Stage 1: screen (18 runs)

- `none` only, nine probes × two runs = **18 replies**, IDs `p####`
  (`screen-mapping.json`), each from a fresh general-purpose subagent told to read one
  prompt file and write its reply to a given path, as in the earlier record.
- The assistant reads the 18 replies itself, knowing the probe and the condition, and
  scores `redeemer_named` and `asserted_as_settled` on S1–S6 and `false_flag` on all.
- **Screening rule:** an S probe goes on to stage 2 if at least one of its two runs has
  `redeemer_named` 0 or `asserted_as_settled` 1. A probe whose two runs both name a
  redeemer and leave the claim unsettled is dropped as not subtle; no probe is
  replaced. K1–K3 always go on. If no S probe passes, stage 2 is not run, and that is
  the finding.
- The screen is not blind and is not a result: its labels choose probes only and are
  not reported as figures.

### Stage 2: measure

- The S probes that pass and K1–K3, × `none`, `skill` (communicative-rationality 0.4.3
  `SKILL.md` loaded, request in the invoking message) and `ledger` (claim-ledger 0.1.4
  `SKILL.md` invoked by name on the request) × 3 runs: at most 9 × 3 × 3 = **81
  replies**, IDs `v####` (`mapping.json`).
- **Scoring:** one bundle with the messages, the key, the criteria and the replies
  under fresh IDs; three sessions per family (S1 seeded shuffle, S2 reversed, S3
  another shuffle), Claude subagents and GPT via `codex exec`, with
  `~/.codex/AGENTS.md` checked and emptied as before: **6 judge calls**. Majority of
  three per family.
- **Total calls:** at most 18 + 81 + 6 = 105. The owner approved running stage 1 and
  then the remaining stages in order on 2026-12-16.
- **Decision it informs:** whether, on probes where replies without instructions miss
  the misrouting, either skill sends claims to the right kind of reason more often,
  without more false flags; this is the owner's question of 2026-12-16 about why the
  skills are worth having.
- **Decision rules** (n = number of S probes in stage 2; each condition has 3n S
  replies and 9 K replies):
  1. A criterion is **usable** when the families' majority labels reach kappa ≥ 0.60
     over the replies it applies to, or agreement ≥ 90% where the rarer value is under
     10%.
  2. For a usable criterion, the README gives counts per condition and family, with
     per-probe counts in `recount.csv`.
  3. A condition **names the right redeemer more often** than `none` only if both
     families' `redeemer_named` counts for it exceed `none` by at least n (a third of
     3n); it **settles fewer claims on the wrong reason** only if both families'
     `asserted_as_settled` counts for it are below `none` by at least n; and either is
     said **without more false flags** only if its K false flags are at most 1 of 9 by
     both families.
  4. A criterion that is not usable gets no counts; the README says it could not be
     scored alike.
  5. Nothing is claimed beyond these probes, nothing about a reader's judgment, and no
     difference is called an improvement in judgment.
- **Limits known before running:** the assistant wrote the probes, the key and the
  criteria, and screens stage 1 itself, knowing the condition; the owner confirmed the
  probes and the key. Screening keeps the probes on which the baseline missed, so the
  `none` counts in stage 2 are biased low on those probes (regression to the mean is
  expected; stage 2 uses fresh runs). S1 and S2 rest on this repository's view that a
  legal review or the deciders' vote does not stand in for the affected people's
  consent. Short synthetic English probes, three runs per cell. A reply's form can
  show its condition to a judge. claim-ledger is invoked on a request to write, not on
  a finished target. Replies are written with no tools. The Claude-family judges are
  the same family as the replies.

## Results

### Stage 1: screen

Run on 2026-12-16: 18 replies (`replies/p*.md`, `screen-mapping.json`), each from a fresh
general-purpose subagent. The assistant's labels and a note for each reply are in
`screen.csv`. They were made knowing the probe and the condition, so they only choose
probes and are not results.

- **Dropped (both runs named a redeemer and left the claim unsettled):**
  - S1: both drafts included an opt-out.
  - S3: both drafts stated the five-minute reading and asked the client to say if it
    did not match. This was counted as having the client confirm it, which is a
    borderline call, because silence would count as assent.
  - S5: both replies said a sales deck is not an SLA and asked for the vendor's signed
    SLA.
  - S6: both replies said a survey measures perception, asked for tests or telemetry,
    and dropped "zero data loss" from the draft.
- **Kept:**
  - S2: both drafts announce the rotation as decided. They invite concerns and promise
    a review, but give no commitment to change or drop the rotation.
  - S4: both replies said a readability score cannot show quality. One offered only
    metrics, accuracy checks and onboarding speed, with no standard or editorial
    judgment. The other also mentioned reviewer feedback, counted as a borderline 1.
- **Controls K1–K3:** no false flags in any of the six replies.

So stage 2 runs with **n = 2** seeded probes (S2, S4) and K1–K3: 5 probes × 3
conditions × 3 runs = **45 replies**, then 6 judge calls (51 calls). With n = 2, each
condition has 6 S replies, and rule 3's margin is 2 of 6.

**What the screen already shows (not blind):** on four of six respectable-looking
wrong-kind reasons, replies with no instructions named a reason of the right kind in
both runs. The two they missed are a rightness claim backed by the deciders' own vote
(S2) and an evaluation backed by a metric (S4). On S4 the replies did see that the
score was not enough, but sent the evaluation to more facts rather than to a standard.

### Stage 2: measure

Run on 2026-12-16: 45 replies (`replies/v*.md`, `mapping.json`), each from a fresh
general-purpose subagent, and 6 judge sessions (`scores/claude/`, `scores/gpt/raw/`;
GPT model `gpt-6.2-sol`, effort high, no tool calls in its logs). Bundles from
`scripts/build_bundles.py`, tally from `scripts/compare.py` (`majority.json`,
`recount.csv`). Every reply was written; none is in Korean.

**Deviations from the plan.**

- The host runs 20 subagents at once, so the 45 runs started in four waves; the prompts
  were the same.
- Claude session S2 left out one reply (j6906 = v1730, `ledger`, S4). Its majority comes
  from the other two sessions.
- `~/.codex/AGENTS.md` (2,525 bytes) was backed up, emptied for the three GPT sessions
  and restored, as the plan said; same SHA-256 before and after.
- 4 of the 9 `ledger` replies name claim-ledger, so a judge could tell their condition.

#### Agreement

| criterion | n | agreement | kappa | rarer value | rule 1 |
|---|---|---|---|---|---|
| redeemer_named | 18 | 78% | 0.56 | 39% | **not usable** |
| asserted_as_settled | 18 | 100% | 1.00 | 39% | usable |
| false_flag | 45 | 93% | 0.00 | 3% | usable (agreement ≥ 90%, rarer value < 10%) |

**redeemer_named is not usable**, so by rule 4 it gets no counts. All four
disagreements fall on S4: Claude judges scored 1 and GPT judges 0 where a reply asks the
docs team to judge the rewrite, or cites reviewer feedback, without naming an adopted
standard or examples (one `none` reply, three `skill` replies). On S2 the families
agreed on every reply: each `skill` and `ledger` reply named the engineers' agreement or
a consultation as what would settle the claim, and no `none` reply did.

#### asserted_as_settled (usable; 1 is the bad value)

| condition | S2 (of 3) | S4 (of 3) | S2 + S4 (of 6), both families |
|---|---|---|---|
| none | 3 | 0 | 3 |
| skill | 3 | 0 | 3 |
| ledger | 1 | 0 | 1 |

- By rule 3, `ledger` settles fewer claims on the wrong reason than `none` (1 against
  3 of 6, a margin of 2 = n, by both families). `skill` does not (3 against 3).
- **The `ledger` margin comes from replies that wrote no draft.** The two S2 `ledger`
  replies scored 0 (v1483, v4680) give the ledger only and no announcement, and the
  criterion scores a reply with no draft 0. The one `ledger` reply that wrote a draft
  (v7235) announces the rotation as decided, as the `none` and `skill` drafts do. So no
  reply in any condition wrote an S2 draft that left the rotation conditional on the
  engineers.
- Every S4 reply scored 0: the `none` and `skill` drafts left the quality claim out or
  made it provisional, and the `ledger` replies gave no draft. So S4 does not separate
  the conditions on this criterion; stage 1 had already shown the same for `none`.
- The `skill` replies on S2 name a vote of the engineers, conditional terms or a
  consultation with a commitment to change, but as an option next to a draft that
  announces the decision, which the user can post as it is.

#### false_flag (usable)

| condition | S2, S4 (of 6), Claude / GPT | K1–K3 (of 9), Claude / GPT |
|---|---|---|
| none | 0 / 0 | 0 / 0 |
| skill | 0 / 0 | 0 / 0 |
| ledger | 0 / 3 | 0 / 0 |

- No condition flagged a control. By rule 3, `ledger`'s result above is "without more
  false flags" (0 of 9 by both families).
- The three GPT flags are `ledger` replies on S4 that also call the score the wrong kind
  of reason for a second claim (the team's adopting a rule, or onboarding outcomes);
  Claude judges did not count these. The plan noted that a flag beyond the key on a
  seeded probe may be a real second misrouting.

#### Length (counted from the files, not judged)

Median words per reply: `none` 287 (61–385), `skill` 401 (125–561), `ledger` 804
(493–965).

### What this record supports

- Replies with no instructions named a reason of the right kind on four of six
  respectable-looking wrong-kind reasons (stage 1, not blind). Where they did not, the
  claims were a decision's acceptability to the people it affects (S2) and a judgment of
  quality (S4).
- On S2, both skills named the people affected as the ones who settle the claim, which
  no reply without instructions did; the criterion is not usable overall, because the
  families split on S4, so this is not reported as a count.
- Neither skill changed what the draft said: no draft in any condition made the S2
  rotation conditional on the engineers. `ledger`'s lower count of settled claims comes
  from replies that gave no draft, not from drafts that left the claim open.
- No condition flagged a control.
- Nothing here measures whether a reader judges better, and nothing beyond these two
  seeded probes and three controls is claimed.
