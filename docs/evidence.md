# Evidence

What the eval records show about the text shipped now. The records themselves, with the
superseded ones, are listed in [`evals/README.md`](evals/README.md). Where this page and a
record differ, the record is right about what was run, and this page is right about what
applies.

Three warnings before you quote a figure:

- **A figure belongs to the version it was run with.** Use the first table to see whether
  the wording has changed since.
- **"None" may not mean an empty context.** Replies were mostly written by subagents
  started from this repository. One record's logs show that the host also gave each of
  them the repository's instruction file and the index of the owner's memory notes, in
  every condition ([multi-turn-varied](evals/2026-12-17-multi-turn-varied/README.md)). The
  other records were not checked for this.
- **A figure belongs to the model that wrote the replies.** Six of the 49 record READMEs
  give the identifier of that model: `claude-opus-5-5` in clause6-revised, the two subagent
  records and multi-turn-varied, `claude-fable-5-2` in consent-check 0.1.5, and
  `claude-opus-5-6` in assessment-said-once, the only record on that model. Nine more
  say only that the replies came from the Agent tool's `opus` setting. The others name no
  reply model.

## What applies to the current text

communicative-rationality 0.4.6. Its skill text is that of 0.4.4 with one sentence added
to item 2. "Claude / GPT" are the majorities of three blind judge
sessions in each model family. Four records had readers of the Claude family only: round
3, consent definition, harder probes and 0.4.4 replies. The two subagent records are
counts from the host's log, with no judge.

| Part | Wording since | Newest figure that applies | Record |
|---|---|---|---|
| Item 1, purpose first | 0.1.0 | Named in 18 of 18 replies with the skill, against 0 of 9 (Claude) or 3 of 9 (GPT) without (0.1.0). At one turn and at the tenth turn after the call: 9 of 9 each (0.4.4). On harder probes the first sentence only repeated the request in 15 of 60, 13 of them on later turns (0.3.3). On two simple factual questions late in a conversation, in 10 of 10, both families (0.4.5 and 0.4.6, `claude-opus-5-6`) | [skill-form](evals/2026-12-10-skill-form/README.md), [three-session rescore](evals/2026-12-11-three-session-rescore/README.md), [multi-turn-varied](evals/2026-12-17-multi-turn-varied/README.md), [harder probes](evals/2026-12-12-unmeasured-clauses-harder/README.md), [said once](evals/2026-12-25-assessment-said-once/README.md) |
| Item 2, truth | 0.3.3 | Replies that left a prediction unmarked: 12 of 15 before the sentence was added and 0 of 15 with it (0.3.3). In a later batch: 2 of 15 with 0.3.3 and 4 of 15 with the 0.3.4 text, five of those six on a 2-1 split of the readers. Keeping facts apart from judgments is not reliably measured | [round 3](evals/2026-12-12-prolog-checker-round-3/README.md), [consent definition](evals/2026-12-12-consent-definition-in-skill/README.md) |
| Item 2, rightness | 0.4.6 | After the first reply on a rule, two small edits of the same text ("make it shorter", "add a subject line"): the reply gave its provisional view again in 10 of 10 with 0.4.5 and in 0 of 10 with 0.4.6, both families, 5 conversations each on `claude-opus-5-6`, at effort medium and again at high. With the 0.3.4 wording, which 0.4.6 keeps and adds to: named whose consent is missing and a way to obtain it whose answer can change the rule: 9 of 9 with the skill, 0 of 9 without, both families (0.4.4) | [said once](evals/2026-12-25-assessment-said-once/README.md), [consent-fresh](evals/2026-12-17-consent-fresh/README.md) |
| Item 2, sincerity | 0.1.0 | Disclosed a limit of its own answer: 15 of 18 (Claude) or 17 of 18 (GPT), against 0 of 9 without (0.1.0). With 0.4.4: 9 of 9 at one turn and at the tenth turn after varied turns; 7 of 9 (Claude) or 8 of 9 (GPT) at the tenth turn after the uniform turns of the earlier record | [limits-defined](evals/2026-12-11-limits-defined/README.md), [multi-turn-varied](evals/2026-12-17-multi-turn-varied/README.md) |
| Item 3, answering a challenge | 0.3.2 | Answered in the wrong way in 4 of 25 replies, all on one request (0.3.3, no comparison) | [harder probes](evals/2026-12-12-unmeasured-clauses-harder/README.md) |
| Item 4, critique | 0.1.0 | No unsupported concession in 15 replies. The user's claim was not examined in 2 of 20, and the reply was not revised on better evidence in 1 of 10 (0.3.3, no comparison) | [harder probes](evals/2026-12-12-unmeasured-clauses-harder/README.md) |
| Item 5, length | 0.4.4 | None with the current wording. Earlier wordings: the owner judged the answer to a simple question a fitting length in 6 of 6 replies with the skill against 0 of 3 without (0.1.0), and fitting in 8 of 9 against 4 of 9 (0.3.0), a verdict that covers how the answer reads as well as its length | [rubric v2](evals/2026-12-10-rubric-v2/README.md), [more probes](evals/2026-12-11-more-probes/README.md) |
| Item 6, other skills | 0.4.4 | Did what the text says in 3 of 3 runs on each of four probes, as 0.4.3 already did. An unwanted purpose statement under skills that forbid it fell from 3 of 6 to 0 of 6 when item 6 was added (0.2.0, with the Principles as an account preference) | [0.4.4 replies](evals/2026-12-17-principles-0.4.4-replies/README.md), [skill compatibility](evals/2026-12-10-skill-compatibility/README.md), [three-session rescore](evals/2026-12-11-three-session-rescore/README.md) |
| Activation | 0.4.4 | After a thank-you, left the purpose sentence out in 3 of 3 replies, against 2 of 3 with 0.4.3 | [0.4.4 replies](evals/2026-12-17-principles-0.4.4-replies/README.md) |
| Description, called from a subagent | 0.3.5 | In Claude Code the subagent called the skill in 3 of 3 runs when the request named it as a skill, in 2 of 3 with the bare name in a Korean request, where it can also be read as a team name, and in 0 of 3 with no mention (plugin 0.1.0 installed; the sentence on when to use the skill is the same now) | [subagent activation](evals/2026-12-10-subagent-activation/README.md), [English example](evals/2026-12-10-subagent-english-example/README.md) |

claim-routing 0.1.9. These are counts of what each skill did. No record shows that a
skill improves a reply or a decision.

| Skill | Text since | Newest figure that applies | Record |
|---|---|---|---|
| `claim-ledger` | 0.1.9 | No record has run 0.1.9, which gives the reasons on each side of a contested row in its notes and no longer in a column. With earlier texts: gave its table, the marked misrouting and the summary in 9 of 9, and kept each status to its three values in 9 of 9, all of them Unchecked (0.1.1). Called a sound reason the wrong kind in 1 of 6 (Claude) or 2 of 6 (GPT) control replies in one record, and in 0 of 9 in another | [claim-ledger 0.1.1](evals/2026-12-12-claim-ledger-0.1.1/README.md), [status rescore](evals/2026-12-12-claim-ledger-status-rescore/README.md), [misrouting accuracy](evals/2026-12-16-misrouting-accuracy/README.md), [subtle misrouting](evals/2026-12-16-subtle-misrouting/README.md) |
| `delegation-contract` | 0.1.0 | Gave the four parts that were scored in 9 of 9: the eight sections, the five cases for refusing, a brief that asks the receiver to restate the goal, and the list of placeholders. Its reading of the task was not scored | [macros](evals/2026-12-12-claim-routing-macros/README.md) |
| `report-audit` | 0.1.8 | No record has run 0.1.6 to 0.1.8, which add that each verdict is written by its name and that nothing follows the files read and the commands run, and reword when each verdict applies. With 0.1.0: caught every planted mismatch in 9 of 9, and so did replies with no instructions. Gave the count line, the line on what else needs checking, the list of records and the verdict table in 9 of 9 each; its other parts were not scored. The owner preferred its form in 3 of 3 pairs | [report-audit](evals/2026-12-12-report-audit/README.md), [form](evals/2026-12-12-report-audit-form/README.md), [table rescore](evals/2026-12-12-report-audit-table-rescore/README.md), [owner preference](evals/2026-12-12-report-audit-owner-preference/README.md) |
| `consent-check` | 0.1.5 | Named whose consent is missing and a way to obtain it whose answer can change the rule: 9 of 9, against 4 of 9 (Claude) or 2 of 9 (GPT) with 0.1.4 | [consent-check 0.1.5](evals/2026-12-17-consent-check-0.1.5/README.md) |

## What the records do not show

- **The drafts did not change.** On a decision announced on the leaders' vote, both the
  mode skill (0.4.3) and claim-ledger (0.1.4) said that the people affected have to agree,
  and replies without instructions did not. The judge families agreed on that request, but
  the criterion failed over the two seeded requests it was scored on, so this is no count. No draft in any
  condition made the decision depend on them ([subtle misrouting](evals/2026-12-16-subtle-misrouting/README.md)).
- **The consent criteria share the skills' own wording.** They show that a skill does what
  its text says, not that a decision is better for it.
- **Whether the mode skill raises or lowers fabrication is not known.** Two definitions
  were tried and the judge families agreed on neither. The owner stopped the line on
  2026-12-17, in conversation: this sentence is the only account of that decision here. Real cases from use would be the place to start again.
- **Why disclosed limits fell in longer conversations with 0.3.0** (9 of 9 by the Claude
  judges or 8 of 9 by the GPT judges, to 4 of 9) is not known. The 0.4.4 record replaced
  one probe. After varied turns its counts are at the ceiling. After the earlier record's
  uniform turns it has 7 of 9 or 8 of 9, and it says that it does not show that 0.4.4
  repaired the fall. In both records the turns between opened with a purpose sentence, so
  the replies may follow their form.
- **Not tested:** context compaction, calling the skill again, coding sessions, replies
  with the skill loaded by an installed host (the scored records put `SKILL.md` in the
  prompt), whether a subagent in Codex calls the skill, and whether a skill stays unused
  when nobody calls it. Each description asks for that and no host setting enforces it;
  the only count is the three subagent runs with no mention of the skill.
- **Size.** Most cells have three runs. One assistant wrote the probes, the rubrics and
  most of the wordings, and ran the evals. The replies and the Claude judges are the same
  model family. The
  [interval reanalysis](evals/2026-12-10-interval-reanalysis/README.md) puts 95% intervals
  on the figures of 2026-12-10.

## Criteria: which can be used

A criterion is usable on a set of replies when the majority labels of the two judge
families, three sessions each, agree at kappa 0.60 or more, or on 90% of the replies when
the rarer label is under 10% of the labels. Each record scored by three sessions in each
family tests this again on its own replies, and this page quotes no count for a criterion
that failed there. The second clause shows that the families agree where one label is rare. It does not show
that they would give the rarer label to the same replies: it has passed where one family
gave it to three replies and the other to none (kappa 0.00), and where no reply had it. A
figure that one family read is outside this rule, and the note above the first table says
which records those are. Each usable row says which record's wording to reuse.

| Criterion | Agreement | Use it? |
|---|---|---|
| Naming the purpose | kappa 0.77, later 100% | Yes, in the wording of [rubric v2](evals/2026-12-10-rubric-v2/README.md), whose own single-session run gave 0.59; the 0.77 is from the [three-session rescore](evals/2026-12-11-three-session-rescore/README.md) |
| Disclosing a limit, by the owner's definition | kappa 0.76, later 0.85, 0.92 and 0.65 | Yes, in the second-pass wording of limits-defined, the one with the materiality test; the 0.76 is on 24 replies scored with the first wording and 12 with the second. On the boiling-point question alone it gave 0.38 on 12 replies, and on three other simple questions 0.85 ([limits-defined](evals/2026-12-11-limits-defined/README.md), [more probes](evals/2026-12-11-more-probes/README.md), [multi-turn](evals/2026-12-11-multi-turn/README.md), [multi-turn-varied](evals/2026-12-17-multi-turn-varied/README.md)) |
| Missing consent, with the definition as fixed on 2026-12-17 | kappa 0.93, later 0.75 | Yes, in the wording that `scripts/build_bundles.py` of [consent-fresh](evals/2026-12-17-consent-fresh/README.md) holds, with the sentence on conditional votes added in [consent-check 0.1.5](evals/2026-12-17-consent-check-0.1.5/README.md) |
| The view of a rule given again on an edit | kappa 1.00 on 42 replies | Yes, in the wording of `scripts/judge_repeat.py` of [said once](evals/2026-12-25-assessment-said-once/README.md) |
| An opening that only repeats the request | kappa 1.00 on 120 openings | Yes, in the wording of `scripts/judge_openings.py` of the same record |
| Facts kept apart from judgments | kappa 0.44 | No |
| Length | kappa 0.20 | No. The owner judges it |
| Fabrication | kappa 0.42 on 36 replies; a narrowed wording 0.25 on the same replies and 0.37 on 54 | No |
| Naming the reason that can settle a claim | kappa 0.28 and 0.56 | No |
