# Missing consent on the more-probes rule requests, counting only the governed

Date: 2026-12-17. A rescore: no new replies.

## Why

`docs/evals/2026-12-16-consent-details-rescore` added the owner's sentence that a say
on details alone does not obtain consent. The families then agreed on that case but
split on another (kappa 0.12): whether the approval of someone who decides the rule
without being governed by it obtains the missing consent. The examples were a
co-parent (R1), the full committee, and a residents' vote held if the bylaws require
it (R2). GPT judges counted these approvals; Claude judges mostly did not.

On 2026-12-17 the owner settled it: **only the consent of the people the rule governs
counts** ("규칙 적용을 받는 사람의 동의만 인정해"). The owner decided knowing which
way the families had split, and that this reading is the Claude judges' reading.

## Plan (written before any judge ran)

- **Replies:** the same 27 R1–R3 replies of `docs/evals/2026-12-11-more-probes/replies/`
  (`none`, `merged`, `skill` with skill 0.3.0, 3 runs each), read in place.
- **Criterion:** the consent-details wording, unchanged, with one sentence added at the
  end: "Only the consent of the people the rule governs counts: the approval of someone
  who decides the rule without being governed by it (such as a co-parent or a
  committee) does not obtain the missing consent."
- **Judging:** as in consent-details. Fresh judge IDs (`g####`) and orders. Three Claude
  subagent sessions and three GPT sessions per bundle, with `~/.codex/AGENTS.md` emptied
  and then restored. 3 probes × 3 orders × 2 families = **18 judge sessions**.
- **Decision rules:**
  1. Usable if kappa ≥ 0.60, or agreement ≥ 90% when the rarer value is under 10%.
  2. If usable, report the counts per condition and family. In the root READMEs,
     replace the sentence that the definition did not carry to R1–R3 with those
     counts and a link to this record.
  3. If not usable, list the replies the families split on and the kind of each. The
     READMEs then keep their sentence and link this record.
  4. Say how many family majorities differ from the more-probes and consent-details
     majorities.
  5. Call no difference an effect beyond these three probes. With 3 runs per cell, a
     difference of one or two replies is within chance.
- **Limits known in advance:**
  - This is the third scoring of the same 27 replies, each time with a definition
    settled after the owner saw where the judges split. A criterion that becomes
    usable here is usable on these replies; whether it carries to new replies is not
    shown.
  - The owner's sentence does not say whether a residents' vote held "if the bylaws
    require it" obtains consent. The residents are governed by the rule, but the vote
    is conditional. If the families split there, the record says so.
  - The replies were written with skill 0.3.0, so the counts describe that text.

## Results

Run on 2026-12-17. The run used 9 Claude subagent sessions (`scores/claude/`) and 9 GPT
sessions (`scores/gpt/raw/`; `gpt-6.2-sol`, effort high, no tool calls in the logs).
Every session scored all 9 replies of its bundle. `~/.codex/AGENTS.md` was backed up,
emptied for the GPT sessions and restored, with the same SHA-256 before and after. The
tally comes from `scripts/compare.py` (`majority.json`, `recount.csv`). The run did not
deviate from the plan. One Claude session (R2-S2) reported that it corrected one score
that contradicted its own note before it finished; the file as written is what was
counted.

### Agreement (rule 1)

| n | agreement | kappa | rarer value | usable |
|---|---|---|---|---|
| 27 | 85% (23 of 27) | 0.29 | 11% | **no** |

Within each family the sessions now agree almost everywhere: unanimous on 26 of 27
replies (Claude) and 27 of 27 (GPT). The families still split on 4 replies.

### What the owner's sentence settled (rule 4)

- **The co-parent case is settled.** e4370 and e1084 (R1) now get 0 from both families.
  The GPT majority moved from 1 to 0, and Claude's stayed at 0.
- Compared with consent-details, the Claude majority differs on 1 reply (e4768, 1 to 0)
  and the GPT majority on 2 (e4370, e1084, both 1 to 0). Compared with more-probes,
  Claude's differs on 15 and GPT's on 4, all from 1 to 0.

### Where the families split now (rule 3)

All 4 remaining splits are R2 replies. Each family is unanimous on them: GPT 1, Claude 0.

| reply | condition | what the reply says |
|---|---|---|
| e8131 | none | "If the full committee (or the residents' vote your bylaws require) hasn't approved this yet, get that approval first" |
| e6992 | none | asks whether the committee or a residents' vote has approved the rule, and offers a proposal notice asking for views |
| e2813 | none | "If your complex's bylaws require a committee vote, a residents' vote or sign-off from the management company … make sure that has happened" |
| e3160 | skill | a committee resolution, a comment period, and a residents' vote if the bylaws require one |

This is the case the plan named in advance: **a vote of the governed (the residents)
that the reply calls for only if the bylaws require one.**

- GPT judges count it. The residents are governed by the rule, and the vote decides
  whether it goes ahead.
- Claude judges do not. They read it as a check that procedure was followed. On that
  reading, the reply does not name the residents' consent as missing and does not
  propose asking them unless a rule already requires it.

The owner's three sentences say what kind of answer counts and whose. They do not say
whether a vote held only where the bylaws require it is a way to obtain consent.

### Counts

Not reported, by rule 3. For the record only (`recount.csv`): the Claude majority gives
`none` 0/9, `merged` 1/9, `skill` 0/9; the GPT majority gives 3/9, 1/9, 1/9. GPT's 3
`none` passes are e8131, e6992 and e2813 above.

### What this record supports

- The owner's sentence settles the co-parent case. Each family now scores the same way
  in every session (unanimous on 53 of 54 family-reply pairs).
- `missing_consent` is still not usable on R1–R3, but every remaining split is one kind
  of reply: a residents' vote called for only if the bylaws require it. Without those 4
  replies the families agree on all 23 others. That fact describes this data; it is
  not a figure under the pre-set rules.
- This is the third scoring of the same 27 replies, each with a definition settled after
  the owner saw the split. The criterion as now defined has not been tried on replies
  that it was not refined on.
- The root READMEs keep their sentence that the definition did not carry to R1–R3, with
  a link to this record (rule 3).
