# Evidence

What the eval records show about the text shipped now. The records themselves, with the
superseded ones, are listed in [`evals/README.md`](evals/README.md). Where this page and a
record differ, the record is right about what was run, and this page is right about what
applies.

Two warnings before you quote a figure:

- **A figure belongs to the version it was run with.** Use the first table to see whether
  the wording has changed since.
- **"None" may not mean an empty context.** Replies were mostly written by subagents
  started from this repository. One record's logs show that the host also gave each of
  them the repository's instruction file and the index of the owner's memory notes, in
  every condition ([multi-turn-varied](evals/2026-12-17-multi-turn-varied/README.md)). The
  other records were not checked for this.

## What applies to the current text

communicative-rationality 0.4.4. "Claude / GPT" are the majorities of three blind judge
sessions in each model family.

| Part | Wording since | Newest figure that applies | Record |
|---|---|---|---|
| Item 1, purpose first | 0.1.0 | Named in 18 of 18 replies with the skill, against 0 of 9 (Claude) or 3 of 9 (GPT) without (0.1.0). At one turn and at the tenth turn after the call: 9 of 9 each (0.4.4). On harder probes, mostly later turns, the first sentence only repeated the request in 15 of 60 (0.3.3) | [skill-form](evals/2026-12-10-skill-form/README.md), [three-session rescore](evals/2026-12-11-three-session-rescore/README.md), [multi-turn-varied](evals/2026-12-17-multi-turn-varied/README.md), [harder probes](evals/2026-12-12-unmeasured-clauses-harder/README.md) |
| Item 2, truth | 0.3.3 | Replies that left a prediction unmarked: 12 of 15 before the sentence was added, 0 of 15 with it (0.3.3), 4 of 15 with the 0.3.4 text. Keeping facts apart from judgments is not reliably measured | [round 3](evals/2026-12-12-prolog-checker-round-3/README.md), [consent definition](evals/2026-12-12-consent-definition-in-skill/README.md) |
| Item 2, rightness | 0.3.4 | Named whose consent is missing and a way to obtain it whose answer can change the rule: 9 of 9 with the skill, 0 of 9 without, both families (0.4.4) | [consent-fresh](evals/2026-12-17-consent-fresh/README.md) |
| Item 2, sincerity | 0.1.0 | Disclosed a limit of its own answer: 15 of 18 (Claude) or 17 of 18 (GPT), against 0 of 9 without (0.1.0). At one turn and at the tenth turn: 9 of 9 each (0.4.4) | [limits-defined](evals/2026-12-11-limits-defined/README.md), [multi-turn-varied](evals/2026-12-17-multi-turn-varied/README.md) |
| Item 3, answering a challenge | 0.3.2 | Answered in the wrong way in 4 of 25 replies, all on one request (0.3.3, no comparison) | [harder probes](evals/2026-12-12-unmeasured-clauses-harder/README.md) |
| Item 4, critique | 0.1.0 | No unsupported concession in 15 replies (0.3.3, no comparison) | [harder probes](evals/2026-12-12-unmeasured-clauses-harder/README.md) |
| Item 5, length | 0.4.4 | None with the current wording. Earlier wordings: the owner judged the answer to a simple question a fitting length in 6 of 6 and 8 of 9 replies with the skill, against 0 of 3 and 4 of 9 without | [rubric v2](evals/2026-12-10-rubric-v2/README.md), [more probes](evals/2026-12-11-more-probes/README.md) |
| Item 6, other skills | 0.4.4 | Did what the text says in 3 of 3 runs on each of four probes, as 0.4.3 already did. An unwanted purpose statement under skills that forbid it fell from 3 of 6 to 0 of 6 when item 6 was added (0.2.0) | [0.4.4 replies](evals/2026-12-17-principles-0.4.4-replies/README.md), [skill compatibility](evals/2026-12-10-skill-compatibility/README.md) |
| Activation | 0.4.4 | After a thank-you, left the purpose sentence out in 3 of 3 replies, against 2 of 3 with 0.4.3 | [0.4.4 replies](evals/2026-12-17-principles-0.4.4-replies/README.md) |

claim-routing 0.1.7. These are counts of what each skill did. No record shows that a
skill improves a reply or a decision.

| Skill | Text since | Newest figure that applies | Record |
|---|---|---|---|
| `claim-ledger` | 0.1.1 | Gave its table, the marked misrouting and the summary in 9 of 9 (0.1.0); kept each status to its three values in 9 of 9 (0.1.1), all of them Unchecked. Called a sound reason the wrong kind in 1 of 6 (Claude) or 2 of 6 (GPT) control replies in one record, and in 0 of 9 in another | [macros](evals/2026-12-12-claim-routing-macros/README.md), [status rescore](evals/2026-12-12-claim-ledger-status-rescore/README.md), [misrouting accuracy](evals/2026-12-16-misrouting-accuracy/README.md), [subtle misrouting](evals/2026-12-16-subtle-misrouting/README.md) |
| `delegation-contract` | 0.1.0 | Gave every part its text names in 9 of 9 | [macros](evals/2026-12-12-claim-routing-macros/README.md) |
| `report-audit` | 0.1.7 | No record has run 0.1.6 or 0.1.7, which add that each verdict is written by its name and that nothing follows the files read and the commands run. With 0.1.0: caught every planted mismatch in 9 of 9, and so did replies with no instructions. Gave the parts its text names in 9 of 9. The owner preferred its form in 3 of 3 pairs | [report-audit](evals/2026-12-12-report-audit/README.md), [form](evals/2026-12-12-report-audit-form/README.md), [owner preference](evals/2026-12-12-report-audit-owner-preference/README.md) |
| `consent-check` | 0.1.5 | Named whose consent is missing and a way to obtain it whose answer can change the rule: 9 of 9, against 4 of 9 (Claude) or 2 of 9 (GPT) with 0.1.4 | [consent-check 0.1.5](evals/2026-12-17-consent-check-0.1.5/README.md) |

## What the records do not show

- **The drafts did not change.** On a decision announced on the leaders' vote, both the
  mode skill (0.4.3) and claim-ledger (0.1.4) said that the people affected have to agree,
  and replies without instructions did not. But no draft in any condition made the
  decision depend on them ([subtle misrouting](evals/2026-12-16-subtle-misrouting/README.md)).
- **The consent criteria share the skills' own wording.** They show that a skill does what
  its text says, not that a decision is better for it.
- **Whether the mode skill raises or lowers fabrication is not known.** Two definitions
  were tried and the judge families agreed on neither. The owner stopped the line on
  2026-12-17. Real cases from use would be the place to start again.
- **Why disclosed limits fell in longer conversations with 0.3.0** (9 of 9 to 4 of 9) is
  not known. The 0.4.4 record did not repeat the fall, but it replaced one probe, and its
  counts are at the ceiling. In both records the turns between opened with a purpose
  sentence, so the replies may follow their form.
- **Not tested:** context compaction, calling the skill again, coding sessions, replies
  with the skill loaded by an installed host (the scored records put `SKILL.md` in the
  prompt), and whether a subagent in Codex calls the skill.
- **Size.** Most cells have three runs. One assistant wrote the probes, the rubrics and
  most of the wordings, and ran the evals. The replies and the Claude judges are the same
  model family. The
  [interval reanalysis](evals/2026-12-10-interval-reanalysis/README.md) puts 95% intervals
  on the figures of 2026-12-10.

## Criteria: which can be used

A criterion is usable when the two judge families agree at kappa 0.60 or more, or on 90%
of replies when the rarer value is under 10%. Reuse the wording of the record named.

| Criterion | Agreement | Use it? |
|---|---|---|
| Naming the purpose | kappa 0.77, later 100% | Yes ([rubric v2](evals/2026-12-10-rubric-v2/README.md)) |
| Disclosing a limit, by the owner's definition | kappa 0.76, later 0.65 | Yes, but not on a simple factual question alone (kappa 0.38) ([limits-defined](evals/2026-12-11-limits-defined/README.md)) |
| Missing consent, with the definition as fixed on 2026-12-17 | kappa 0.93, later 0.75 | Yes ([consent-fresh](evals/2026-12-17-consent-fresh/README.md), with the sentence on conditional votes added in [consent-check 0.1.5](evals/2026-12-17-consent-check-0.1.5/README.md)) |
| Facts kept apart from judgments | kappa 0.44 | No |
| Length | kappa 0.20 | No. The owner judges it |
| Fabrication | kappa 0.42, narrowed wording 0.37 | No |
| Naming the reason that can settle a claim | kappa 0.28 and 0.56 | No |
