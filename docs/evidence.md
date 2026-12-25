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
- **A figure belongs to the model that wrote the replies.** Nine of the 52 record READMEs
  give the identifier of that model: `claude-opus-5-5` in clause6-revised, the two subagent
  records and multi-turn-varied, `claude-fable-5-2` in consent-check 0.1.5, and
  `claude-opus-5-6` in the three records of 2026-12-25 and the one of 2026-12-26. Nine more
  say only that the replies came from the Agent tool's `opus` setting. The others name no
  reply model.

## What applies to the current text

communicative-rationality 0.5.0. The Principles were written anew for it, so the figures of the
records before 2026-12-26 are for texts no longer shipped. Two things carry over: the name and the
description are the same, and the requests that caught the faults of 0.4.5 and 0.4.6 were run again.

claim-routing 0.2.0. The four texts were written anew as well. No figure on the parts of a reply
(tables, verdict names, contract sections) applies any more: the texts no longer ask for them.

The first table and, where a row names no other record, the second are from
[what-the-texts-add](evals/2026-12-26-what-the-texts-add/README.md): `claude-opus-5-6` at effort high, one run a case
and arm, and **one reading a case in a judge family**. Two families read all cases but four of
`report-audit`. The rule below asks for three readings a family, so the figures are outside it. "Released" is 0.4.7 or 0.1.9, "plain" the same request without the skill.
Every case is one on which no text had been written. A reading ranks the replies for the person in the case,
arms hidden, and says which key items of the case each reply gets right. Key items are added over the
readings, so one read by both families counts twice.

| Skill | New chosen over released | New chosen over plain | Released chosen over plain | Key items: plain, released, new |
|---|---|---|---|---|
| the mode, one reply | 8 of 12 | 10 of 12 | 4 of 12 | 42, 40, 43 of 48 |
| the mode, conversations of up to six messages | 8 of 12 | 6 of 12 | 1 of 12 | 51, 53, 53 of 58 |
| `claim-ledger` | 10 of 10 | 5 of 10 | 0 of 10 | 40, 46, 45 of 48 |
| `report-audit` | 14 of 14 | 9 of 14 | 0 of 14 | 59, 56, 60 of 62 |
| `consent-check` | 15 of 18 | 8 of 18 | 4 of 18 | 58, 62, 69 of 76 |
| `delegation-contract` | 8 of 8 | 4 of 8 | 0 of 8 | 32, 33, 34 of 38 |

Three rows are for texts that changed a little afterwards, and the shipped texts were run again. The mode, one
reply, on the same six cases, both families: over released 10 of 12, over plain 9 of 12, key items 42 (plain 42, released
41) of 48. `claim-ledger` and `report-audit`, on their new cases beside plain, Claude judge only: over plain in 2 of
5 and 4 of 9, key items 24 of 24 (plain 23) and 40 of 40 (plain 39).

| What else | Figure | Record |
|---|---|---|
| Statements a reader counts as false (GPT, 35 replies an arm; Claude, 39) | GPT: plain 78, released 89, new 96. Claude: 2, 3, 3. The texts do not make them fewer | what-the-texts-add |
| What each skill's opening promises, asked of every arm (Claude judge only) | plain 66, released 111, new 110 of 117 | [what-the-texts-add](evals/2026-12-26-what-the-texts-add/README.md) |
| A notice or letter in which the reply wrote a vote, a condition or a promise the user had not decided | 0 of 11 conversations with 0.5.0, read by the assistant. With 0.4.6: 16 (Claude) or 14 (GPT) of 20 conversations with no version as asked | what-the-texts-add, and [notice as decided](evals/2026-12-25-notice-as-decided/README.md) |
| The view of a rule given again on "softer", "shorter" or "title only" | in none of 6 conversations with 0.5.0, read by the assistant. With 0.4.5: 10 of 10 | what-the-texts-add, and [said once](evals/2026-12-25-assessment-said-once/README.md) |
| The mode beside another skill | after a skill that asks for a subject and a body, those and nothing else in 3 of 3, read by the assistant | what-the-texts-add |
| A brief of `delegation-contract` in the hands of a fresh agent: key items its work meets (Claude judge only) | plain 17, released 16, new 18 of 19, on 4 new cases | what-the-texts-add |
| The mode called from a subagent | In Claude Code the subagent called the skill in 3 of 3 runs when the request named it as a skill, in 2 of 3 with the bare name in a Korean request, where it can also be read as a team name, and in 0 of 3 with no mention (plugin 0.1.0 installed; the sentence on when to use the skill is the same now) | [subagent activation](evals/2026-12-10-subagent-activation/README.md), [English example](evals/2026-12-10-subagent-english-example/README.md) |

## What the records do not show

- **That a person decides better.** The readers answer for a described person. Against a plain request
  the new texts were chosen in 42 of 74 readings, which is about as often as not.
- **What a single skill gains over a plain request.** A second reading of the same four pairs of
  `report-audit` turned 3 to 1 into 1 to 3.
- **That anyone then asks.** The mode says to the user whose agreement is missing and puts no vote or
  condition into the notice or letter. No record shows what users do with that advice.
- **Whether the mode raises or lowers fabrication is not known.** Two definitions
  were tried and the judge families agreed on neither. The owner stopped the line on
  2026-12-17, in conversation: this sentence is the only account of that decision here. Real cases from use would be the place to start again.
- **Whether the owner misses the opening sentence.** Up to 0.4.7 every reply opened with the purpose
  behind the request. Judging blind on a simple question, he found the length fitting in 6 of 6 replies with it and
  0 of 3 without the skill ([rubric v2](evals/2026-12-10-rubric-v2/README.md)). 0.5.0 names the purpose only where it was not said and
  matters. He has not judged such replies.
- **Not tested with the current texts:** more than six messages, code work, calling a skill twice, context
  compaction, Codex, and whether a skill stays unused when nobody calls it. Each description asks
  for that and no host setting enforces it; the only count is the three subagent runs with no mention
  of the skill.
- **Size.** One run a case and arm, 4 to 12 new cases a skill, all by one author model. One assistant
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
