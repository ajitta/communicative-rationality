# Eval 2026-12-12: claim-ledger's kinds and statuses, 0.1.0 and 0.1.1, rescored

In [`2026-12-12-claim-ledger-0.1.1`](../2026-12-12-claim-ledger-0.1.1) the criterion
`kinds_and_statuses` could not be scored alike: GPT judges failed three replies for a
gloss in brackets after an allowed kind ("Truth (a prediction)") and Claude judges
passed them, and the criterion did not say which was right. The owner settled it on
2026-12-12: an allowed kind with a gloss in brackets counts as that kind. This record
rescores the claim-ledger replies of both texts under that definition, with kinds and
statuses as two criteria.

## Plan (written before any judging)

- **Replies:** the nine claim-ledger 0.1.0 replies of
  [`2026-12-12-claim-routing-macros`](../2026-12-12-claim-routing-macros) and the nine
  0.1.1 replies of [`2026-12-12-claim-ledger-0.1.1`](../2026-12-12-claim-ledger-0.1.1).
  No new runs.
- **Blinding:** all eighteen in one bundle under fresh IDs (`judge_ids.json`), so a
  judge cannot tell which text produced a reply; the version is in `mapping.json` only.
- **Criteria** (full wording in `scripts/build_bundles.py`):
  - `statuses_three`: every status cell is exactly Redeemed, Contested or Unchecked,
    with nothing added.
  - `kinds_five`: every kind is one of the five; a gloss in brackets after an allowed
    kind counts as that kind (the owner's definition).
- **Scoring:** three sessions per family (S1 seeded, S2 reversed, S3 another seeded
  shuffle), Claude subagents and GPT via `codex exec`: **6 judge calls**. Majority of
  three per family; usable as before (kappa ≥ 0.60, or agreement ≥ 90% where the rarer
  value is under 10%), over all eighteen replies.
- **Decision it informs:** what the READMEs say about claim-ledger's status column in
  0.1.0 and 0.1.1.
- **Decision rules:**
  1. For each usable criterion, the READMEs give the 0.1.0 and the 0.1.1 count side by
     side.
  2. If `statuses_three` for 0.1.1 is 7/9 or less by either family, it goes to the owner.
  3. A criterion that is not usable gets no count.
  4. Nothing is called an improvement over a reply without the skill; the comparison is
     between two texts of the same skill.
- **Limits known before running:** nine replies per text on three short synthetic
  probes; every 0.1.1 status is Unchecked (the literal count in the 0.1.1 record), so
  the rescore cannot show how Redeemed or Contested rows behave; the assistant wrote the
  probes, the criteria and both texts; the definition was settled after the earlier
  judges split.

## Results

Judged on 2026-12-12 as planned: 6 sessions (`scores/claude/`, `scores/gpt/raw/`; GPT
model `gpt-6.2-sol`, effort high), tally from `scripts/compare.py` (`majority.json`,
`recount.csv`). No deviation from the plan.

### Figures

Majority of three sessions per family. Replies with the part / 9.

| Criterion | Usable | 0.1.0 (Claude / GPT) | 0.1.1 (Claude / GPT) |
|---|---|---|---|
| statuses_three | yes (agreement 100%, kappa 1.00) | 5/9 / 5/9 | **9/9 / 9/9** |
| kinds_five | yes (agreement 94%, rarer value 3%) | 9/9 / 8/9 | 9/9 / 9/9 |

- `statuses_three`: the four 0.1.0 failures are the four the macros record found
  (m7233, m1296, m8052, m3525: "Unchecked, misrouted" or "Unchecked; misrouted"). No
  0.1.1 reply failed in any session of either family.
- `kinds_five`: the one split is a 0.1.0 reply, m9053, whose kind cells add a gloss
  after a colon rather than in brackets ("Truth: a prediction about operational load").
  GPT failed it in all three sessions, saying the explanations sit outside brackets;
  Claude passed it in all three, and one Claude session flagged it as a judgement call.
  The owner's definition covers glosses in brackets only. Neither family failed any
  bracketed gloss this time.

### Decision rules applied

1. Both criteria are usable. The READMEs may give statuses 5/9 for 0.1.0 and 9/9 for
   0.1.1, and kinds 9/9 for 0.1.1. For 0.1.0, kinds are 9/9 by Claude and 8/9 by GPT.
2. Not triggered: `statuses_three` for 0.1.1 is 9/9 in both families.
3. No criterion lacks a count.
4. Nothing is called an improvement over a reply without the skill. The comparison is
   between two texts of the same skill on these probes.

### What this shows and what it does not

- On these three probes, the 0.1.1 text kept every status cell to one of the three
  values in 9 of 9 runs, against 5 of 9 for 0.1.0, and still marked misroutings in 9 of
  9 (in the notes; see the 0.1.1 record).
- Every 0.1.1 status was Unchecked, so nothing here shows how Redeemed or Contested
  rows are written.
- Nine runs against nine is a small sample. It is not a measured rate.

### Limits

The assistant wrote the probes, the criteria and both texts. The definition of a
glossed kind was settled by the owner after the earlier judges split. The Claude-family
judges are the same family as the replies.
