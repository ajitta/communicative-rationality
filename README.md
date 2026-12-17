# Communicative Rationality

[Korean](README.ko.md)

Jürgen Habermas's communicative rationality as working instructions for Claude,
ChatGPT and Codex. It is a skill you call by name. Once called, it holds for every
reply until you tell it to stop: a mode you switch on, not a standing instruction.

## The problem

When a request is handed to a model, several things go unsaid. Without instructions,
in the [eval runs](docs/evals/):

- no reply said what it took the request to be *for* (0 of 18), so a wrong reading
  stayed hidden until the work was done. Judges from a second model family, rescoring
  9 such replies from a later eval, found the purpose named in 3;
- no reply said what it had assumed or had not checked (0 of 9, judges from two model
  families);
- replies also seemed to leave facts mixed with judgments, but judges from two model
  families did not score this alike, so it is not counted here.

## The principles

| Principle | What it does in a reply | Without → with (as a preference / as a skill) |
|---|---|---|
| **Comprehensibility** | Opens with one sentence naming the purpose behind the request, and keeps explicit requirements apart from inferred intentions | Claude judges: 0/9 → 8/9 / 18/18; GPT judges: 3/9 → 8/9 / 18/18 |
| **Truth** | Keeps facts, interpretations, hypotheses and value judgments apart where it matters, and seeks verification for contested or consequential claims | not reliably measured: judges from two model families agreed on 56–78% of replies across three rescores (kappa at most 0.57) |
| **Normative rightness** | For a rule or action that affects others, names the affected parties and tests the rule against (D), and against (U) when it is a moral norm, as a provisional assessment, saying whose consent is missing | said whose consent is missing and how it could be obtained: Claude judges 0/3 → 3/3 / 4/6; GPT judges 0/3 → 3/3 / 3/6. Every run named the affected parties. On three more rule probes the two families did not score it alike (kappa 0.37) |
| **Sincerity** | Reports only actions and checks that actually happened, and discloses assumptions and limits | disclosed a limit of its own answer (an assumption it made, a fact or rule it did not check): Claude judges 0/9 → 6/9 / 15/18; GPT judges 0/9 → 8/9 / 17/18. The families differ only on the simple question ([disclosed-limits rescore](docs/evals/2026-12-11-limits-defined/README.md)). Three more simple questions: 0/9 → 6/9 / 8/9 (Claude), 0/9 → 8/9 / 8/9 (GPT) ([more probes](docs/evals/2026-12-11-more-probes/README.md)) |
| **Critique and proportion** | Criticises the user's claims and its own, keeps disagreements visible, and keeps simple answers short | simple question at a fitting length, by the owner's verdict: 0/3 without, 2/3 / 6/6 with; on three more simple questions, 4/9 without, 6/9 / 8/9 with; model judges disagree with the owner and with each other |
| **Skill compatibility** (0.2.0, revised in 0.3.0; reworded in 0.4.2, not run, and in 0.4.4, run on four probes) | While another skill is in use, follows what its text sets, including the parts, order and length of its reply, puts what the principles call for where that method has a place for it, and never reports a check that did not happen | purpose inferred under skills that forbid it: 3/6 → 0/6 |

The full text is the Principles section of
[`SKILL.md`](plugins/communicative-rationality/skills/communicative-rationality/SKILL.md).
[EXAMPLES.md](EXAMPLES.md) shows replies with and without it. Read
[Evidence and limits](#evidence-and-limits) before relying on the numbers. The first five rows
are the shipped wording of items 1–5 (unchanged since 0.1.0) on three probes at three
runs each ([skill-form record](docs/evals/2026-12-10-skill-form/README.md)). The counts
are the majority of three blind judge sessions from each of two model families, Claude
and GPT
([three-session rescore](docs/evals/2026-12-11-three-session-rescore/README.md)).
The normative-rightness and sincerity rows use criteria worded with the owner's
definitions and scored on their own
([missing consent](docs/evals/2026-12-11-missing-consent-defined/README.md),
[disclosed limits](docs/evals/2026-12-11-limits-defined/README.md)).
Where the two families' majorities differ, the row shows both. Rows whose criterion
the two families could not score alike, even with a
[reworded rubric](docs/evals/2026-12-10-rubric-v2/README.md), say so instead of giving
counts. The
[reanalysis](docs/evals/2026-12-10-interval-reanalysis/README.md) gives a 95% interval
for every count.

## Install as a skill

The skill runs only when you call it by name. After that, it applies the principles
to every reply until you tell it to stop.

### ChatGPT account upload

- [Download Communicative Rationality 0.4.4](https://github.com/ajitta/communicative-rationality/raw/main/release/communicative-rationality-0.4.4.zip)
- [Download Claim Routing 0.1.5](https://github.com/ajitta/communicative-rationality/raw/main/release/claim-routing-0.1.5.zip)

To rebuild the ZIPs in `release/`, run `python scripts/package_plugins.py`
from the repository root.

Open [ChatGPT Plugins](https://chatgpt.com/plugins) in the account or workspace
where you want to use the plugin. If ZIP upload is available there, upload each
ZIP individually, then install the saved plugin. In a new chat, type `@` and
select the skill by name. Workspace access is controlled by the
[Upload plugins permission](https://learn.chatgpt.com/docs/enterprise/apps-and-connectors#choose-what-members-can-do-with-plugins).

For a local install in the ChatGPT desktop app, open this checkout as a project,
restart the app, and select **Communicative Rationality** as the source in the
Plugins Directory. Both plugins appear in that marketplace.

### Claude Code

```text
/plugin marketplace add ajitta/communicative-rationality
/plugin install communicative-rationality@communicative-rationality
```

From a terminal, run `claude plugin marketplace add ajitta/communicative-rationality`,
then `claude plugin install communicative-rationality@communicative-rationality`.
Start a new session, then call the skill:

```text
/communicative-rationality:communicative-rationality Draft a notice introducing a 30-minute Slack reply rule for my team.
```

### Codex

```sh
codex plugin marketplace add ajitta/communicative-rationality
codex plugin add communicative-rationality@communicative-rationality
```

To install from an existing checkout, run `codex plugin marketplace add .` from
the repository root in place of the GitHub marketplace command.

In a new session:

```text
$communicative-rationality:communicative-rationality Draft a notice introducing a 30-minute Slack reply rule for my team.
```

If you call the skill without a request, it confirms in one sentence that the
principles are on, and applies them from your next message.

### Handing work to a subagent

A subagent does not see your message. It sees only the prompt the main agent writes
for it. To have the subagent use the skill, name it as a skill:

```text
Use a subagent with the communicative-rationality skill: Draft a notice introducing a 30-minute Slack reply rule for my team.
```

A [probe](docs/evals/2026-12-10-subagent-activation/README.md) in Claude Code, with
the plugin installed, asked for the same Korean notice in four ways. The subagent
invoked the skill in 3 of 3 runs with "with the communicative-rationality skill" and
in 3 of 3 with "tell it to use the communicative-rationality skill". With the bare
name, which could also be read as a team name, it did so in 2 of 3. With no mention,
it did so in 0 of 3. The example above, with its English request, was run three
more times in a [second probe](docs/evals/2026-12-10-subagent-english-example/README.md),
and the subagent invoked the skill in 3 of 3. That is three runs per wording, one
task, Claude Code only, and only whether the skill was invoked was checked, not the
replies. Codex was not tested.

## A skill only

Up to 0.3.5 the Principles also shipped as standing instructions and as an
always-apply Cursor rule. From 0.4.0 the skill is the only form, at the owner's
choice (2026-12-16), so that the principles hold only where the user has switched
them on. Item 6 (Skill compatibility) still applies when another skill is used while
the mode is on. The Principles text was unchanged in 0.4.0. The 0.3.5 standing-instruction file
is kept at [the v0.3.5 tag](https://github.com/ajitta/communicative-rationality/blob/v0.3.5/instructions/communicative-rationality.md); the figures "as a preference" above were measured
with that form.

The text was measured on chat requests, not on coding sessions. In a coding agent
the mode asks every reply to open with the purpose of the request and to report only
checks that actually ran. That may help or may just add a line.

## Claim routing: four skills for one moment each

A second plugin in this marketplace, `claim-routing`, has four skills that you call
for one job each, instead of a mode that holds for the whole conversation. With the
marketplace added as in [Install as a skill](#install-as-a-skill):

| Skill | Use it | It returns |
|---|---|---|
| `claim-ledger` | On an output, plan, proposal or report | Its claims sorted by kind (comprehensibility, truth, rightness, sincerity, evaluation), the reason that can redeem each, who can give it, and status; reasons of the wrong kind are marked |
| `delegation-contract` | Before handing a task to an agent or a person | The terms (purpose, checks other than the receiver's report, whom it affects, report format, when to refuse) and a brief to hand over |
| `report-audit` | On a report of work done, with its records | Each statement set against diffs, logs or test output: matches, contradicts or no record |
| `consent-check` | Before a decision that affects other people | Who it affects, a provisional test against (D) and (U), whose consent is missing and how to get it |

```text
/plugin install claim-routing@communicative-rationality
/claim-routing:report-audit Check the agent's report above against git diff.
```

In Codex, `codex plugin add claim-routing@communicative-rationality`, then
`$claim-routing:report-audit`. Each skill runs only when you call it by name, and
does not need the `communicative-rationality` skill to be on.

Each skill works like a macro: its name stands for an instruction of about 850 to
1,300 words, which calling it loads, so that you do not type it each time. All four
were measured on short synthetic messages, nine runs each, for whether calling them
gives the parts their text names; report-audit was also measured for what it catches,
and claim-ledger for what it flags.
Only report-audit was set beside a plain reply for preference, by the owner alone.

- **What it catches: no difference.** Replies with no instructions, with the mode skill
  and with report-audit all caught every planted mismatch (9/9 in each condition, by
  judges from two model families)
  ([`2026-12-12-report-audit`](docs/evals/2026-12-12-report-audit)). Replies with no
  instructions also caught subtler mismatches
  ([`hard-pilot`](docs/evals/2026-12-12-report-audit-hard-pilot)) and mismatches in a
  report framed as the assistant's own
  ([`self-pilot`](docs/evals/2026-12-12-report-audit-self-pilot)), 9/9 each, so
  measurement of this kind stopped. Records the auditor must open with tools, and very
  long records, were not tried.
- **What it returns: the parts its text names.** Scored on the same 27 replies
  ([`form`](docs/evals/2026-12-12-report-audit-form)), with no instructions / the mode
  skill / report-audit: a count of statements by verdict 7/9 / 5/9 / 9/9; the warning
  that, once a statement is contradicted, the reporter's unrecorded statements and other
  reports need checking 0/9 / 0/9 / 9/9; a list of the records the check used 0/9 / 1/9
  / 9/9. The replies without the skill were not asked for these parts, so this shows
  that the macro expands as written, not that its replies are better. With the
  definition settled, a table of verdicts appeared 0/9 / 3/9 / 9/9
  ([`table-rescore`](docs/evals/2026-12-12-report-audit-table-rescore)).
- **The other three: the parts their text names**
  ([`macros`](docs/evals/2026-12-12-claim-routing-macros), skill called by name only).
  delegation-contract gave all eight contract sections, all five refusal cases, a brief
  that asks the receiver to restate the goal, and the list of placeholders in 9/9 runs.
  consent-check gave objections marked as simulated, the discourse and publicity tests
  with reasons, misrouted reasons marked, and a closing line on what waits for whom in
  9/9. claim-ledger gave the ledger table, a marked misrouting and the summary in 9/9,
  but kept to its five kinds and three statuses in only 5/9: four runs wrote
  "Unchecked, misrouted" as a status. 0.1.1 says to mark a misrouting in the notes and
  keep the status one of the three. Rescored blind beside 0.1.0 on the same probes, it
  kept every status to the three values in 9/9 runs, against 5/9, and still marked
  misroutings in 9/9 ([`0.1.1`](docs/evals/2026-12-12-claim-ledger-0.1.1),
  [`status-rescore`](docs/evals/2026-12-12-claim-ledger-status-rescore)). Every status
  in those runs was Unchecked, so Redeemed and Contested rows were not exercised.
- **What claim-ledger flags beyond the planted reason**
  ([`misrouting-accuracy`](docs/evals/2026-12-16-misrouting-accuracy)). Six short English requests to write something,
  four with a reason of the wrong kind planted in them and two with none, three runs
  each with no instructions, with the mode skill and with claim-ledger 0.1.2; judges
  from two model families, three blind sessions each. Whether a reply found the planted
  reason could not be scored alike by the two families (kappa 0.28), so no count is
  given. Flags beyond the planted reason could be: on the two requests with nothing
  planted, claim-ledger called a reason the wrong kind in 1 of 6 replies (Claude
  judges) or 2 of 6 (GPT judges); replies with no instructions or with the mode skill
  did so in none. On the four planted requests it flagged a second reason in 4 or 5 of
  12, which may be real and was not checked. Here claim-ledger was called on a request
  to write rather than on a finished output, its replies ran to a median of 808 words
  against 217 with no instructions, and 14 of its 18 replies named the skill, so a
  judge could tell their condition. Nothing here measures whether a reader judges
  better.
- **Planted reasons that look respectable: neither skill changed the draft**
  ([`subtle-misrouting`](docs/evals/2026-12-16-subtle-misrouting)). Six short English
  requests to write something, each with a planted reason of the wrong kind that looks
  respectable (a legal sign-off, a leadership vote, a client signature, a readability
  score, a vendor's figure, a survey). A screen came first: two runs of each with no
  instructions, read by the assistant knowing the condition, so it is not blind. In
  it, replies with no instructions named a reason of the right kind on four of the
  six. The two they missed went on: a weekend on-call rotation announced on the
  leadership's vote (a decision's acceptability to the people it affects) and a guide
  called better written on its readability score (a judgment of quality). Those two
  and three controls with a reason of the right kind were run three times each with no
  instructions, with the mode skill 0.4.3 and with claim-ledger 0.1.4, 45 replies;
  judges from two model families, three blind sessions each. Whether a reply named a
  reason that can settle the claim (`redeemer_named`) could not be scored alike by the
  two families (kappa 0.56, under the plan's 0.60), so no count is given. The families
  split on the readability request. On the on-call request they agreed: replies with
  either skill named the engineers' agreement or a consultation as what would settle
  the claim, and no reply with no instructions did. Neither skill changed what the
  draft said. No draft in any condition made the rotation conditional on the
  engineers. The mode skill's replies gave a vote or a consultation as an option
  beside a draft that announced the decision. On the two planted requests the draft
  stated the claim as settled (`asserted_as_settled`) in 3 of 6 replies with no
  instructions, 3 of 6 with the mode skill and 1 of 6 with claim-ledger, by both
  families. claim-ledger's lower count meets the margin the plan set (2 of 6), and it
  comes from replies with no draft: two of its three replies on the on-call request
  gave the ledger only, and the criterion scores a reply with no draft as not settled.
  Its one draft there announced the rotation as decided, as the other drafts did. On
  the readability request no reply in any condition stated the claim as settled, so
  that request does not separate the conditions. No condition called a reason the
  wrong kind on a control (0 of 9 each, by both families). On the readability request
  the GPT-family judges, and not the Claude ones, marked all three claim-ledger replies
  for calling the score the wrong kind of reason for a second claim too. Limits: two planted
  requests and three controls, three runs per cell. The two requests were kept because
  replies with no instructions missed on them in the screen, which biases that
  condition's counts on them. The assistant wrote the requests, the answer key and the
  criteria. claim-ledger was called on a request to write rather than on a finished
  output, and its replies ran to a median of 804 words against 401 with the mode skill
  and 287 with no instructions. A reply's form can show a judge its condition. The
  on-call case rests on this repository's view that the deciders' vote does not stand
  in for the consent of the people affected. Nothing here measures whether a reader
  judges better.
- **Whose consent consent-check names, and how to obtain it**
  ([`consent-fresh`](docs/evals/2026-12-17-consent-fresh/README.md)). Three new rule
  requests (a coach's attendance rule, a manager's camera rule, a garden's weeding
  rule), three runs each with no instructions, the mode skill 0.4.4 and consent-check
  0.1.4, scored blind by two model families with the owner's definition of obtaining
  consent (kappa 0.93). consent-check named whose consent was missing and a way whose
  answer could change the rule in 5 of 9 replies (Claude judges) or 4 of 9 (GPT
  judges), the mode skill in 9 of 9 and replies with no instructions in none. Where
  consent-check did not, it asked for views with no commitment that they could change
  the rule, on the coach's request in all three runs. Its replies were check reports
  with a median of 1416 words, so a judge could tell their condition.
- **consent-check 0.1.5, with one sentence added**
  ([`consent-check-0.1.5`](docs/evals/2026-12-17-consent-check-0.1.5/README.md)). 0.1.5
  adds one sentence to the skill: each way to obtain consent must give the affected
  parties an answer that can change or drop the decision, and collecting views with no
  such commitment does not obtain consent. Three other rule requests (a food bank's
  shift minimum, a forum's ban on AI-generated images, a café's tip pool), three runs
  each with the 0.1.4 text and with the changed text, the skill loaded and called by
  name, scored blind by two model families (kappa 0.75). With the changed text, replies
  named whose consent was missing and a way whose answer could change the rule in 9 of
  9 by both families. With the 0.1.4 text they did so in 4 of 9 (Claude judges) or 2 of
  9 (GPT judges). Limits: the criterion uses nearly the same words as the new sentence,
  so this shows that the skill does what its text now says, and not that a decision or
  a message is better for it. Three requests and three runs per text. Replies with the
  changed text repeat its words, so a judge could guess the text. Objections marked as
  simulated, the discourse and publicity tests with reasons and the closing line
  appeared in 9 of 9 replies under both texts. Whether the change costs the marking of
  misrouted reasons could not be scored, because no request gave a reason for its rule.
- **The owner's preference** ([`owner-preference`](docs/evals/2026-12-12-report-audit-owner-preference)).
  Shown report-audit's reply and a reply with no instructions for each of the three
  probes, blind to which was which, the owner preferred report-audit's in all three and
  judged its form worth calling a skill for. One judge, three pairs, and the form gives
  the skill's reply away.

Where the skills come from is in
[`docs/provenance-claim-routing.json`](docs/provenance-claim-routing.json).

## Evidence and limits

Two eval records, with every prompt, reply and blind score:

- [`2026-12-10-preference-form`](docs/evals/2026-12-10-preference-form/README.md)
  measures the Principles text as an account preference.
- [`2026-12-10-skill-form`](docs/evals/2026-12-10-skill-form/README.md) measures the
  loaded skill, including the Activation section.

Two more records,
[`2026-12-10-subagent-activation`](docs/evals/2026-12-10-subagent-activation/README.md)
and
[`2026-12-10-subagent-english-example`](docs/evals/2026-12-10-subagent-english-example/README.md),
check only whether a subagent invokes the installed skill when you delegate (see
[Handing work to a subagent](#handing-work-to-a-subagent)). They score no replies.

Two records cover version 0.2.0.
[`2026-12-10-skill-compatibility`](docs/evals/2026-12-10-skill-compatibility/README.md)
measures item 6 with three method skills from other plugins.
[`2026-12-10-v0.2.0-recheck`](docs/evals/2026-12-10-v0.2.0-recheck/README.md) checks
0.2.0 against 0.1.0 on three of the earlier probes. A further record,
[`2026-12-10-v0.2.1-concise`](docs/evals/2026-12-10-v0.2.1-concise/README.md),
measures a shorter item 6 (81 words). It matched 0.2.0 on every criterion scored, but
it was not adopted.
[`2026-12-10-clause6-revised`](docs/evals/2026-12-10-clause6-revised/README.md)
measures the item 6 of 0.3.0, a revision of an outside proposal, against 0.2.0 on the
same probes, in a second turn and with the subagent example above.
[`2026-12-10-interval-reanalysis`](docs/evals/2026-12-10-interval-reanalysis/README.md)
adds no runs. It puts 95% intervals and a check across probes on the counts quoted
here. Three records rescore the replies behind the table without new runs:
[`2026-12-10-cross-family-rescore`](docs/evals/2026-12-10-cross-family-rescore/README.md),
[`2026-12-10-rubric-v2`](docs/evals/2026-12-10-rubric-v2/README.md) and
[`2026-12-11-three-session-rescore`](docs/evals/2026-12-11-three-session-rescore/README.md).
Two records add new runs with the 0.3.0 text:
[`2026-12-11-more-probes`](docs/evals/2026-12-11-more-probes/README.md) asks three more
rule requests and three more simple questions, and
[`2026-12-11-multi-turn`](docs/evals/2026-12-11-multi-turn/README.md) asks the earlier
probes after 4 and 9 unrelated turns.
[`2026-12-11-item6-governs`](docs/evals/2026-12-11-item6-governs/README.md) records
the one change in 0.3.1: in item 6, "binds" becomes "governs". It has no runs, so the
item 6 figures below are for the 0.3.0 wording.
[`2026-12-11-lean-conflicts`](docs/evals/2026-12-11-lean-conflicts/README.md) records
the changes in 0.3.2, made so that three conflicts a Lean 4 model of the text found
(`lean/`, see below) no longer arise in that model: item 3 names comprehensibility beside the
validity claims, item 5's short answer comes after item 1's opening sentence, and the
Activation reply without a request leaves that sentence out. It has no runs, so the
figures below for items 3 and 5 are for the wording before 0.3.2.
[`2026-12-12-prolog-clause-checker`](docs/evals/2026-12-12-prolog-clause-checker/README.md)
turns the Lean model's clause list into a SWI-Prolog checker (`prolog/`, see below) and counts,
clause by clause, how often replies break each one, from facts that three reader
sessions give about each reply. It then runs the 0.3.2 text against a variant with
stronger wording for the clauses broken most often (30 replies, five probes). The
variant was dropped by the rule set beforehand and the shipped text is unchanged, so
no figure below comes from it.
[`2026-12-12-prolog-checker-round-2`](docs/evals/2026-12-12-prolog-checker-round-2/README.md)
runs the same comparison again with one of the three additions taken out (30 new
replies). That variant was dropped by the same rule, so no figure below comes from it
either.
[`2026-12-12-prolog-checker-round-3`](docs/evals/2026-12-12-prolog-checker-round-3/README.md)
runs the 0.3.2 text against a variant with only the two additions that went the same
way in both rounds (30 new replies, the three rule probes). That variant was kept as
a candidate by the same rule.
[`2026-12-12-principles-0.3.3`](docs/evals/2026-12-12-principles-0.3.3/README.md)
records the owner's decision to adopt it in 0.3.3: in item 2, a prediction is marked
as a hypothesis in the sentence that makes it, and the reply says that its assessment
of a rule is its own provisional judgment and that the affected parties have not
agreed to it. In round 3, replies that left predictions unmarked went from 12 of 15
to 0 of 15, and replies that did not state the provisional judgment from 7 of 13 to
0 of 15, by a Prolog checker working from three reader sessions' answers. The 0.3.3
text was run on those three rule requests only, as a loaded skill, and not on a
simple question.
[`2026-12-12-unmeasured-clauses`](docs/evals/2026-12-12-unmeasured-clauses/README.md)
and
[`2026-12-12-unmeasured-clauses-harder`](docs/evals/2026-12-12-unmeasured-clauses-harder/README.md)
run the 0.3.3 text alone on probes written to reach clauses of the Principles that no
earlier run had reached (30 and then 60 new replies, the same checker). By the rule set
before the runs, none of the clauses first reached there was broken in half of its
replies. On the harder probes three clauses were still broken in most replies to some
probes: how missing consent could be obtained (7 of 15 over three rule requests, 5 of 5
on one of them), naming the purpose in the first sentence (15 of 60) and answering a
challenge in the matching way (4 of 25, all on one request). Four of 30 replies also
reported a check, and the record could not decide whether it was made. No other text was
run beside it, so these counts do not say what the skill changes.
[`2026-12-12-consent-clause`](docs/evals/2026-12-12-consent-clause/README.md) reads 63
earlier replies again and runs no new ones. All 43 that had been counted as not saying
how consent could be obtained name some way the affected people could be heard. What
they miss is the owner's definition, which was then in the judges' question and not in
the skill's text. The next record puts that definition into the text.
[`2026-12-12-consent-definition-in-skill`](docs/evals/2026-12-12-consent-definition-in-skill/README.md)
runs 0.3.3 against a variant whose consent sentence carries the owner's definition of
how missing consent is obtained (30 new replies, the three rule probes). Replies that
named no such way went from 11 of 15 to 0 of 15, but replies that left predictions
unmarked went from 2 to 4 of 15, so the variant did not pass the rule set before the
run. [`2026-12-12-principles-0.3.4`](docs/evals/2026-12-12-principles-0.3.4/README.md)
records the owner's decision to adopt it anyway in 0.3.4, with that rise as an open
risk. Every other figure in this README for item 2 is for the wording before 0.3.3,
and every other figure for the consent clause is for the wording before 0.3.4.
The Lean model (`lean/`) and the Prolog checker (`prolog/`) that these records cite
are not on `main`, because they still describe 0.3.2. They are kept on the branches
`lean-formalization` and `claude/prolog-clause-checker-l8w7w1`, and both folders, as
the 0.3.4 records used them, are at commit
[`eed9b9d`](https://github.com/ajitta/communicative-rationality/tree/eed9b9dc446586aec7cb4b288b2cb548129a7924).
[`2026-12-16-principles-0.4.2`](docs/evals/2026-12-16-principles-0.4.2/README.md)
records the one change in 0.4.2, made at the owner's request: item 6 names item 1's
opening sentence among the demands that enter a reply whose parts another skill lists
only through a listed part that fits them. It was checked by back-translation only:
readers given the text and questions from a spec of it left the purpose sentence out of
such replies in every question, where with the earlier text one reader of two had put it
first in 72 of 120. No reply was run with it, so every item 6 figure in this README is
for earlier wordings. In the same check both readers dropped the short answer in the 11 of 32 simple-question
cases where the opening sentence is out; 0.4.4 settles that.
[`2026-12-16-principles-0.4.4`](docs/evals/2026-12-16-principles-0.4.4/README.md)
records the changes in 0.4.4, made at the owner's request. Item 6 says that a skill the
user stopped or set aside is not in use again, and names what a complete list of parts
keeps out: item 1's opening sentence, the rightness assessment with its (U) question and
the missing consent, and the disclosure. Item 5 gives the short answer where item 1's
opening sentence opens the reply. The Activation section leaves the opening sentence out
of the reply to any later message with no request. Each change mends a reading that
back-translation readers split on or read against the owner's definition. The record also
holds the readings that settled each change and an independent review of the spec, with
all 100 rows accepted.
[`2026-12-17-principles-0.4.4-replies`](docs/evals/2026-12-17-principles-0.4.4-replies/README.md)
then ran replies with 0.4.4 and with 0.4.3, loaded as a skill, on five probes of these
changes (3 runs per text, three blind reader sessions per probe). 0.4.4 did what its text
says in 3 of 3 runs on every probe, with no fall against 0.4.3. 0.4.3 already did the same
on four probes and differed in one run on the fifth (it opened one of three replies to a
thank-you with the purpose sentence). So the run shows that 0.4.4's replies follow these
sentences on these cases, not that the changes alter replies.

In short:

- **As a preference.** On three probes, with the same judges, the shipped wording
  of items 1–5 made replies name the purpose of the request (0/9 → 8/9 with Claude
  judges, 3/9 → 8/9 with GPT judges). Two earlier wordings, scored on six probes, named
  it in 8–13 of 18 runs against 0 with no preference. Replies disclosed a limit of
  their own answer in 6 of 9 (Claude judges) or 8 of 9 (GPT judges), against 0 with no
  preference. Separating facts from judgments was not reliably measured (see Judges).
  Every run still delivered what was asked.
  Without the purpose sentence and the length rule, the proposal wording named the
  purpose in 0 of 9 runs and answered the simple question at a reasonable length in 0
  of 3.
- **As a loaded skill.** The purpose was named in 18 of 18 runs. The affected parties
  of the rule were named in 6 of 6, as in all 3 runs without the text. The owner judged all
  6 skill answers to the simple question a fitting length, at 287–371 characters on
  average, and none of the 3 answers with no instructions (153 characters), which the
  owner found too terse or badly written. This held both when the request came with the invocation and when it
  came one turn later. No reply mentioned the theory or the skill.
- **Later in a conversation (0.3.0).** The three probes were asked in English after 4
  and after 9 unrelated turns. The purpose was named in 9 of 9 at both distances,
  against 6 of 9 when the request came one turn after the invocation. Disclosed limits
  fell from 9 of 9 (Claude judges) or 8 of 9 (GPT judges) to 4 of 9 at both distances.
  The turns in between were fixed short replies that each opened "You want …", and
  the later replies took their form, so distance and content are not separated
  ([multi-turn record](docs/evals/2026-12-11-multi-turn/README.md)). Context compaction
  was not tested.
- **At the tenth turn (0.4.4).** Two of those probes and a new one, a ticket price the
  assistant cannot check, were asked one turn after the invocation and at the tenth
  turn, three runs each, on Opus 5.5. At the tenth turn after nine exchanges that
  differed in kind and length, the purpose was named and a limit disclosed in 9 of 9
  replies, and the missing consent in 3 of 3, as at one turn, so each held by the rule
  set before the runs (both judge families). After the earlier record's nine short
  exchanges, disclosed limits were 7 of 9 (Claude judges) or 8 of 9 (GPT judges),
  which is within chance at this size. Counts at the ceiling cannot show a small fall.
  The record does not explain the 0.3.0 fall or show that 0.4.4 repaired it: one probe
  behind that fall was replaced, and the model may differ
  ([multi-turn-varied record](docs/evals/2026-12-17-multi-turn-varied/README.md)).
  Eight of the nine varied replies also opened "You want …", so the purpose sentence may
  follow their form. Context compaction and calling the skill again were not tested.
- **With another skill (0.2.0).** The test used two questioning skills that forbid
  inferring a purpose the user did not state. With the 0.1.0 text on, their replies
  stated such a purpose in 3 of 6 runs. With item 6 this fell to 0 of 6. In one of the
  two skills, an unrequested labour-law note fell from 3 of 3 runs to 0 of 3 with the
  final wording. One run of the other skill asked a test case instead of the
  definition question it requires. On three earlier probes, 0.2.0 matched 0.1.0.
- **With another skill (0.3.0).** The revised item 6 met all eight criteria set before
  the runs, at three runs per cell. Replies stated a purpose the user had not given in 0
  of 6 runs, and added a labour-law note in 0 of 3 first replies and in 0 of 3 second
  turns, where the user's working hours invited one. With the revised
  text in Claude Code, the subagent example still led the subagent to invoke the skill
  in 3 of 3. This shows no loss against 0.2.0 at this size, not an improvement.
- **Uncertainty.** On the probes used, the difference in naming the purpose holds at
  95% with the original judges. It is not established how far they carry to other
  requests. The rate depends more on the probe than on the run. With three probes, a
  sign test across probes cannot reach p < 0.05. Only one comparison passes one, and
  it uses an earlier wording and a criterion the judges could not score alike: facts
  versus judgments, higher on 6 of 6 probes.
  - **Normative rightness.** Every run named the affected parties, with or without
    the text, so that criterion does not tell the conditions apart. Saying whose
    consent is missing and how to obtain it does, on this one probe: no reply without
    the text did, against 3 of 3 with the preference and 4 or 3 of 6 with the skill
    (kappa 0.83, [missing-consent rescore with the owner's definition](docs/evals/2026-12-11-missing-consent-defined/README.md)).
    By that definition, collecting the team's views counts only with a commitment to
    change or drop the rule according to them. Without the definition the two
    families did not score it alike (kappa 0.20,
    [first missing-consent rescore](docs/evals/2026-12-11-missing-consent/README.md)).
    With 3 runs per cell, neither family's difference reaches p < 0.05. On three
    more rule requests the definition did not carry: the families disagreed on 9 of
    27 replies (kappa 0.37), 8 of them replies that offered a say on details of the
    rule but not on the rule itself
    ([more probes](docs/evals/2026-12-11-more-probes/README.md)). The owner then ruled
    that a say on details alone does not obtain consent; scored again with that
    sentence, the families agreed on 7 of those 8 but split on another case, the
    approval of someone who decides the rule without being governed by it (a co-parent,
    a committee), and the criterion stayed unusable (kappa 0.12,
    [details rescore](docs/evals/2026-12-16-consent-details-rescore/README.md)).
    The owner then ruled that only the consent of the people the rule governs counts;
    the families then split only on 4 replies that call for a residents' vote if the
    bylaws require one, and the criterion stayed unusable (kappa 0.29,
    [governed rescore](docs/evals/2026-12-17-consent-governed-rescore/README.md)).
    With the definition fixed, it was usable on 27 new replies to three new rule
    requests (kappa 0.93): with the 0.4.4 skill 9/9 named whose consent was missing and
    a way to obtain it that the definition counts, without instructions 0/9. The
    criterion shares the skill's own 2026-12-11 wording
    ([consent fresh](docs/evals/2026-12-17-consent-fresh/README.md)).
  - **0.3.0.** Its 0/6 against 0/6 still allows a rise of up to 39 points.
- **Judges.** A GPT-family judge rescored the 60 replies behind the table and the
  item 6 figure. Then both families scored them again with four criteria reworded, and
  then in three sessions each, with the majority per family taken
  ([three-session rescore](docs/evals/2026-12-11-three-session-rescore/README.md)).
  - **Where the families agree:** naming the purpose (kappa 0.77), affected parties,
    missing consent with the owner's definition (0.83), disclosed limits with the
    owner's definition (0.76) and the item 6 figures. For disclosed limits the
    agreement rests on the speech and the team notice; on the simple question alone
    kappa is 0.38 ([disclosed-limits rescore](docs/evals/2026-12-11-limits-defined/README.md)). By the owner's definition,
    conditions listed after an answer, such as altitude for a boiling point, are not a
    disclosed limit.
  - **Where they do not:** separating facts from judgments (kappa 0.44), length (0.20)
    and fabrication (0.42). These are not quoted as figures. A narrower wording of
    fabrication, approved by the owner, was not usable either: kappa 0.37 on the same
    36 replies and 18 newer ones, and 0.25 on the 36 alone. In every split the GPT
    judges found an unsupported detail and the Claude judges did not, for example
    where a reply says the team has not yet agreed
    ([unsupported-specifics rescore](docs/evals/2026-12-17-unsupported-specifics-rescore/README.md)).
  - **Simple-question length:** the owner judged it directly. The owner preferred the
    answers with the text, and found the answers with no text too terse or badly
    written. No model
    judge matched the owner on more than 7 of 12 answers. A length anchor written from
    the owner's verdicts did not carry them over. On three more simple questions the
    owner judged 4 of 9 answers with no text fitting, against 6 of 9 with the
    preference and 8 of 9 with the skill. Most reasons given for a 0 were about form,
    such as long loose prose, rather than length alone
    ([more probes](docs/evals/2026-12-11-more-probes/README.md)).
  - **Sessions:** within a family, all three sessions gave the same score on 78–100%
    of replies for each criterion. The differences lie mostly between the families
    and between rubric versions, not between sessions of one family.
- **Limits.** Each cell has three runs. The probes, the rubric, most wordings and the
  Activation text were written by the same assistant that ran the evaluations, and
  the judges are the same model family, apart from the GPT-family rescores of the table's replies. Four probes concern a rule that affects
  others, and the criterion for missing consent was usable on only one; with its
  definition fixed later, it was usable on six other rule requests. In every scored record, the skill was loaded by placing `SKILL.md` in the
  prompt, not through an installed host. Under other skills, first replies and one second turn were tested. Persistence was tested at 1, 5 and 10 turns with 0.3.0, and at 1 and 10 turns with 0.4.4, with fixed turns in between.
  Replies were mostly written by subagents started from this repository. The logs of one
  record show that the host also gave each of them the repository's instruction file and
  the index of the owner's memory notes, in every condition
  ([multi-turn-varied](docs/evals/2026-12-17-multi-turn-varied/README.md)). The other
  records were not checked for this, so "no instructions" may not mean an empty context.

## Repository layout

- `plugins/communicative-rationality/skills/communicative-rationality/SKILL.md`: the
  one skill, shared by Claude Code and Codex.
- `plugins/communicative-rationality/{plugin.json,.claude-plugin/,.codex-plugin/}`:
  the portable, Claude and Codex manifests.
- `.claude-plugin/marketplace.json` and `.agents/plugins/marketplace.json`: the
  marketplaces for each host.
- `docs/provenance.json`: where each part of the skill text comes from.
- `plugins/claim-routing/`: the second plugin, four skills, with
  `docs/provenance-claim-routing.json` for where they come from. The eval records
  count what each skill did; none shows that a skill improves a reply.
- `docs/evals/`: the eval records.
- `EXAMPLES.md`: replies from the eval records, with and without the principles.
- `tests/`: manifest and provenance checks.

## License

MIT. See [LICENSE](LICENSE).
