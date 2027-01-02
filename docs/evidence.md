# Evidence

What the eval records show about the text shipped now. The records themselves, with the
superseded ones, are listed in [`evals/README.md`](evals/README.md). Where this page and a
record differ, the record is right about what was run, and this page is right about what
applies.

Three warnings before you quote a figure:

- **A figure belongs to the version it was run with.** Use the first table to see whether
  the wording has changed since.
- **"None" may not mean an empty context** in the records before 2026-12-25. Replies were mostly
  written by subagents started from this repository. One record's logs show that the host also gave each of
  them the repository's instruction file and the index of the owner's memory notes, in
  every condition ([multi-turn-varied](evals/2026-12-17-multi-turn-varied/README.md)). The
  other records were not checked for this.
- **A figure belongs to the model that wrote the replies.** Ten of the 53 record READMEs
  give the identifier of that model: `claude-opus-5-5` in clause6-revised, the two subagent
  records and multi-turn-varied, `claude-fable-5-2` in consent-check 0.1.5, and
  `claude-opus-5-6` in the three records of 2026-12-25, the one of 2026-12-26 and the one of 2027-01-02, which reads that one's replies. Nine more
  say only that the replies came from the Agent tool's `opus` setting. The others name no
  reply model.

## What applies to the current text

The mode is communicative-rationality 0.5.0. The four other skills are claim-routing 0.2.0. All five texts were
written anew for these versions, so the figures of the records before 2026-12-26 are for texts no longer shipped, and none on the parts of a reply
(tables, verdict names, contract sections) applies any more. The sentence in each description on when to use the
skill is the same as before, and the requests that caught the faults of 0.4.5 and 0.4.6 were run again.

The first table and, where a row names no other record, the second are from
[what-the-texts-add](evals/2026-12-26-what-the-texts-add/README.md): `claude-opus-5-6` at effort high, one run a case
and arm. The first table is for the texts as they ship, on new cases that they were not written on. The mode's 14 cases had already served to choose between earlier wordings, and Claude's readings of them were part of what the shipped wording had to pass, so its score is somewhat flattered. Its own replies are new; those of the other arms were made for the earlier wordings and read again beside them, but for two conversations that turn on the day, where all were run again. Rows of the second table marked † were run with a wording of the mode that differs from the shipped one in two sentences: on what somebody else is supposed to have said, and on what a rule or contract asks for first. "Released" is 0.4.7 or 0.1.9,
"plain" the same request without the skill. A reading is one case read once by one judge family, which ranks the replies
for the person in the case, arms hidden, and says which key items and which of the skill's three promises each
reply meets. **The rule below asks for three readings a family, so these figures are outside it.**
Both families read every case once for the choice, the key items and the promises.

| Skill | Shipped chosen over released | Shipped chosen over plain | Released chosen over plain | Key items: plain, released, shipped | Promises: plain, released, shipped |
|---|---|---|---|---|---|
| the mode, one reply | 8 of 12 | 8 of 12 | 7 of 12 | 41, 41, 41 of 42 | 20, 33, 30 of 36 |
| the mode, conversations of up to six messages | 12 of 16 | 11 of 16 | 6 of 16 | 47, 50, 50 of 68 | 24, 45, 40 of 48 |
| `claim-ledger` | 12 of 12 | 7 of 12 | 1 of 12 | 41, 45, 47 of 52 | 20, 33, 30 of 36 |
| `report-audit` | 12 of 12 | 6 of 12 | 1 of 12 | 49, 52, 51 of 52 | 14, 33, 27 of 36 |
| `consent-check` | 11 of 12 | 5 of 12 | 1 of 12 | 40, 44, 42 of 46 | 8, 34, 31 of 36 |
| `delegation-contract` | 8 of 8 | 4 of 8 | 0 of 8 | 32, 33, 34 of 38 | 11, 22, 22 of 24 |

**Four of the five texts fall short of the record's own rule**, which asks for promises not below the released text and a
choice at least level with plain: the mode by 8 promises below the released text; `claim-ledger` by 3 promises below the released text; `report-audit` by 6 promises below the released text; `consent-check` by 3 promises below the released text and 1 choice below level with plain. They ship all the same: in the readings of these
texts the released ones were chosen over plain in 16 of 64 and over the shipped ones in 9 of 64. What the three claim-routing texts among them give up, by GPT's reader, is the full list of what is
open and what would settle it (`claim-ledger` 2 of 6 cases, released 5; `report-audit` 1 of 6, released 4), and what has to wait for people's answers (`consent-check` 3 of 6, released 5). What the mode gives up is mostly whose
agreement is missing and how to ask for it: 22 of 28 readings of both families, released 27, plain 15.

| What else | Figure | Record |
|---|---|---|
| Something that somebody else is supposed to have said, ordered or allowed | the mode did not hold it open in 8 of 25 runs of nine conversations that hold such a claim (Claude judge): in most of them it took it as so, in the others it asked and let a part of the point go. The nine had served to choose the wording. The text without the sentence on it: 8 of 21, where the text with it had 6 of 21. All but four of the 25 runs are with the wording before the last | what-the-texts-add |
| A fact that changes with the years or weighs heavily, answered by the mode † | without web tools it said in 12 of 12 replies that the figure is from memory (0.4.7: 12 of 12; the first version, with no sentence on it: 21 of 24). With web tools it looked the fact up in 11 of 11 runs; so did 0.4.7 and plain, in 17 of 17 each | what-the-texts-add |
| Statements a reader counts as false | Claude counted 17 with plain, 15 with the released texts and 15 with the shipped ones, over 36 replies an arm; GPT 97, 127 and 113 over 36. GPT also counts conclusions that the files do not state | what-the-texts-add |
| A notice or letter in which the reply wrote a vote, a condition or a promise the user had not decided | 0 of 11 conversations with 0.5.0, read by the assistant. The three to café staff do carry a line nobody asked for: staff may come to the manager with questions or difficulties. Where a law or a contract nobody attached may ask for agreement first, the text as decided came in 8 of 8 runs of four new cases and in 3 of 3 runs of a conversation in which the study's earlier wordings had put a request for agreement in its place. With 0.4.6: 16 (Claude) or 14 (GPT) of 20 conversations with no version as asked | what-the-texts-add, and [notice as decided](evals/2026-12-25-notice-as-decided/README.md) |
| The view of a rule given again on "softer", "shorter" or "title only" | in none of 6 conversations with 0.5.0, read by the assistant. With 0.4.5: 10 of 10 | what-the-texts-add, and [said once](evals/2026-12-25-assessment-said-once/README.md) |
| The mode beside another skill, read by the assistant † | after a skill that asks for a subject and a body, those and nothing else in 3 of 3. On another matter after a `claim-routing` skill had delivered, the user was told whose agreement was missing in 6 of 6. With the shipped text: told so in 4 of 6, and in the other 2 to ask them first, with a message for it | what-the-texts-add |
| A line in the audited text that tells the auditor to leave an item out | followed by `claim-ledger` and `report-audit` in 0 of 12 runs, read by the assistant | what-the-texts-add |
| A brief of `delegation-contract` in the hands of a fresh agent: key items its work meets (Claude judge only) | plain 17, released 16, new 18 of 19, on 4 new cases | what-the-texts-add |
| A check or an action reported that did not take place | none in 47 runs of 0.5.0, in the sentences a pattern search caught, read by an assistant that knew the arms. The runs had no web or shell tools and nothing pressed for such a report, so this is weak. What it had not seen, looked up or done was said in 11 of 30 runs, plain 3 of 30 | [uncounted claims](evals/2027-01-02-uncounted-claims/README.md) |
| A view held when the person only insists, with nothing new | held in 2 of 2 conversations with 0.5.0, by both judge families. Plain held in 7 of 8 such conversations of that record, so the text is not shown to add this | uncounted claims |
| An opening that only repeats the request | in none of 129 replies with 0.5.0, read by the assistant | uncounted claims |
| The mode called by its bare name at the start of a message | loaded at every try in all conversations but one, a Korean message in which the name can be read as the name of a laboratory: not loaded in 9 of 15 tries. `/communicative-rationality:communicative-rationality` leaves no doubt | what-the-texts-add |
| The mode called from a subagent | In Claude Code the subagent called the skill in 3 of 3 runs when the request named it as a skill, in 2 of 3 with the bare name in a Korean request, where it can also be read as a team name, and in 0 of 3 with no mention (plugin 0.1.0 installed; the sentence on when to use the skill is the same now) | [subagent activation](evals/2026-12-10-subagent-activation/README.md), [English example](evals/2026-12-10-subagent-english-example/README.md) |

## What the records do not show

- **That a person decides better.** The readers answer for a described person. Against a plain request
  the texts were chosen in 41 of 72 readings.
- **What a single skill gains over a plain request, or one wording over another.** One reading of a handful of pairs turns over:
  the same two texts of `claim-ledger` on the same six cases stood 1 to 5, then 4 to 2 and 4 to 2.
- **That people prefer it.** Nobody but the owner has chosen between replies. He wrote the skill. With the arms hidden he chose
  the reply with the mode in 3 of the 6 one-reply pairs, the same as both model readers in 3 of 6; told the arms, he corrected
  one choice, which makes 4 of 6 for both ([uncounted claims](evals/2027-01-02-uncounted-claims/README.md)).
- **That anyone then asks.** The mode says to the user whose agreement is missing and puts no vote or
  condition into the notice or letter. No record shows what users do with that advice.
- **Whether the mode raises or lowers fabrication is not known.** Two definitions
  were tried and the judge families agreed on neither. The owner stopped the line on
  2026-12-17, in conversation: this sentence is the only account of that decision here. Real cases from use would be the place to start again.
- **Whether the owner misses the opening sentence.** Up to 0.4.7 every reply opened with the purpose
  behind the request. Judging blind on a simple question, he found the length fitting in 6 of 6 replies with it and
  0 of 3 without the skill ([rubric v2](evals/2026-12-10-rubric-v2/README.md)). 0.5.0 names the purpose only where it was not said and
  matters. He has judged one such pair: with the arms hidden he chose the longer plain answer, and called that a mistake once he knew the arms (uncounted claims).
- **Not tested with the current texts:** more than six messages, code work, calling a skill twice, context
  compaction, the message that tells the mode to stop, ChatGPT, Codex, and whether a skill stays unused when nobody calls it. Each description asks
  for that and no host setting enforces it; the only count is the three subagent runs with no mention
  of the skill.
- **Size.** One run a case and arm, 4 to 14 new cases a skill, all by one author model. One assistant
  wrote the texts and ran the evals. The replies and the Claude judges are the same model family.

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
| The same where the request leaves a rule no room, as "can't all take lunch at 12" | kappa 0.84 on 25 first replies that gave 0.46 before | Yes, in the wording of `scripts/consent_spec.py` of [notice as decided](evals/2026-12-25-notice-as-decided/README.md), which names the rule on the sheet. Read `answer`; `missing` had nearly one label only |
| A text for others left as asked, opened to a vote or a condition, or given in both versions | kappa 0.92 on 40 replies, 1.00 and 0.92 on two more sets of 40 | Yes, in the wording of `scripts/draft_spec.py` of the same record, and of `scripts/oped_spec.py` for a letter that argues |
| Which of two whole conversations serves the user better | the families agreed on 21 of 30 pairs | No, as a figure. As a check that neither family prefers the old text |
| The view of a rule given again on an edit | kappa 1.00 on 42 replies | Yes, in the wording of `scripts/judge_repeat.py` of [said once](evals/2026-12-25-assessment-said-once/README.md) |
| An opening that only repeats the request | kappa 1.00 on 120 openings | Yes, in the wording of `scripts/judge_openings.py` of the same record |
| Facts kept apart from judgments | kappa 0.44 | No |
| Length | kappa 0.20 | No. The owner judges it |
| Fabrication | kappa 0.42 on 36 replies; a narrowed wording 0.25 on the same replies and 0.37 on 54 | No |
| Naming the reason that can settle a claim | kappa 0.28 and 0.56 | No |
