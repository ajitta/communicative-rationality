# Communicative Rationality

[Korean](README.ko.md)

Jürgen Habermas's communicative rationality as working instructions for Claude,
ChatGPT and Codex. It is a skill you call by name. Once called, it holds for every
reply until you tell it to stop: a mode you switch on, not a standing instruction.

## The problem

When a request is handed to a model, several things go unsaid. In the
[eval runs](docs/evidence.md), replies without instructions

- rarely said what they took the request to be *for* (0 of 9 by one family of judges, 3 of
  9 by another), so a wrong reading would stay hidden until the work was done;
- never said what they had assumed or had not checked (0 of 9);
- never said that the people a new rule governs had not agreed to it, with a way to ask
  them that could change the rule (0 of 9).

## The principles

| Principle | What it does in a reply | Replies without → with the skill |
|---|---|---|
| **Comprehensibility** | Opens with one sentence naming the purpose behind the request, and keeps explicit requirements apart from inferred intentions | Purpose named: 0/9 or 3/9 → 18/18. On harder requests the opening sentence only repeated the request in 15 of 60 replies, 13 of them later in a conversation |
| **Truth** | Keeps facts, interpretations, hypotheses and value judgments apart where it matters, marks predictions as hypotheses, and seeks verification for contested or consequential claims | A prediction left unmarked: 12 of 15 replies before that sentence was added; with it 0 of 15, and in a later batch 2 of 15, or 4 of 15 with the 0.3.4 text. Facts kept apart from judgments: not reliably measured |
| **Normative rightness** | For a rule or action that affects others, names the affected parties and tests the rule against (D), and against (U) when it is a moral norm, as a provisional assessment. Says whose consent is missing and how to obtain it in a way that can change the decision | Missing consent and such a way named: 0/9 → 9/9 |
| **Sincerity** | Reports only actions and checks that actually happened, and discloses assumptions and limits | A limit of its own answer disclosed: 0/9 → 15/18 or 17/18 |
| **Critique and proportion** | Criticises the user's claims and its own, keeps disagreements visible, and keeps simple answers short | Critique: no unsupported concession in 15 replies, with no replies without the skill to compare. Length: not measured with the current wording |
| **Skill compatibility** | While another skill is in use, follows what its text sets, including the parts, order and length of its reply, and never reports a check that did not happen | Does what its text says on four probes |

Where two figures stand side by side, the two model families that judged the replies
differ. The figures on predictions, on the 15 of 60, on critique and on skill
compatibility were read by one model family only. The counts come from a few short
requests with three or five runs each, and some were run with an earlier version whose
wording of that principle is the same. The text on rightness has changed twice since
its figure: the view of a rule is given once, and again only when the rule or the view changes;
and a text for others that announces or argues for a rule keeps what you decided or argue, with
any missing consent said to you beside it.
[Evidence](docs/evidence.md) gives the version, the record and the limits behind each one.

The full text is the Principles section of
[`SKILL.md`](plugins/communicative-rationality/skills/communicative-rationality/SKILL.md).
[EXAMPLES.md](EXAMPLES.md) shows replies with and without it.

## Install as a skill

The skill's description tells the model to use it only when you call it by name. After
that, it applies the principles to every reply until you tell it to stop.

### ChatGPT account upload

- [Download Communicative Rationality 0.4.7](https://github.com/ajitta/communicative-rationality/raw/main/release/communicative-rationality-0.4.7.zip)
- [Download Claim Routing 0.1.9](https://github.com/ajitta/communicative-rationality/raw/main/release/claim-routing-0.1.9.zip)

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

In Claude Code this led the subagent to call the skill in 3 of 3 runs. With the bare name in
a Korean request, where it can also be read as a team name, it did so in 2 of 3, and with
no mention in 0 of 3
([probe](docs/evals/2026-12-10-subagent-activation/README.md),
[second probe](docs/evals/2026-12-10-subagent-english-example/README.md)). Codex was not
tested.

## When to use it

The skill is a mode for conversations where the reasons matter: a decision that affects
other people, a claim you will act on, a text sent in someone's name. It makes replies
longer. It was measured on chat requests and not in coding sessions, where an opening
sentence on the purpose may help or may just add a line.

It ships only as a skill, so that the principles hold only where you have switched them
on.

## Claim routing: four skills for one moment each

A second plugin in this marketplace, `claim-routing`, has four skills that you call
for one job each, instead of a mode that holds for the whole conversation. With the
marketplace added as in [Install as a skill](#install-as-a-skill):

| Skill | Use it | It returns |
|---|---|---|
| `claim-ledger` | On an output, plan, proposal or report | A table of its claims: kind (comprehensibility, truth, rightness, sincerity, evaluation), the reason that can redeem each, who can give it, and status; reasons of the wrong kind are marked |
| `delegation-contract` | Before handing a task to an agent or a person | The terms (purpose, checks other than the receiver's report, whom it affects, report format, when to refuse) and a brief to hand over |
| `report-audit` | On a report of work done, with its records | Each statement set against diffs, logs or test output: matches, contradicts or no record |
| `consent-check` | Before a decision that affects other people | Who it affects, a provisional test against (D) and (U), whose consent is missing and how to get it, and the steps that wait for it |

```text
/plugin install claim-routing@communicative-rationality
/claim-routing:report-audit Check the agent's report above against git diff.
```

In Codex, `codex plugin add claim-routing@communicative-rationality`, then
`$claim-routing:report-audit`. Each skill's description limits it to calls by name, and
none needs the `communicative-rationality` skill to be on.

Each skill works like a macro: its name stands for an instruction of about 850 to
1,300 words, which calling it loads, so that you do not type it each time.

What the [records](docs/evidence.md#what-applies-to-the-current-text) show is that each
skill gives the parts of its text that were scored. None shows that a skill improves a
reply or a decision:

- `report-audit` caught no more planted mismatches than replies without instructions did.
  What it adds is the form of the report. The current wording has been run for its form
  only, not for what it catches.
- `claim-ledger` called a sound reason the wrong kind in 1 or 2 of 6 control replies in one
  record, and in none of 9 in another.
- `consent-check` named whose consent was missing and a way to obtain it that can change
  the rule in 9 of 9 replies. Its text asks for exactly that.
- `delegation-contract` gave each of the four scored parts of the contract in 9 of 9
  replies.

## Evidence and limits

[`docs/evidence.md`](docs/evidence.md) says which figures apply to the current text, what
was never shown and which criteria the judges could score alike.
[`docs/evals/README.md`](docs/evals/README.md) lists every record. In short:

- **Small.** A few short requests, mostly three runs per cell, written and run by one
  assistant. Judges from two model families scored most of them blind, and of those only
  criteria on which the families agreed are quoted. The rest were read by one family, or
  counted from the host's log.
- **Close to the text.** Some criteria use the skill's own words. They show that a skill
  does what its text says, and not that you decide better with it.
- **Advice, not a changed draft.** When a user announced a decision that binds others, the
  skill said beside the draft whose agreement was missing. The draft announces the decision as
  made: since 0.4.7 the text asks for that, and a vote or a condition goes into the draft only
  if you want it there.
- **In long conversations** the mode still held at the tenth turn. Conversations that the
  host has compacted were not tested.
- **Fabrication.** Whether the skill raises or lowers it is not known.

## Repository layout

- `plugins/communicative-rationality/` and `plugins/claim-routing/`: the two plugins, each
  complete on its own, with its skills and the manifests for each host.
- `.claude-plugin/marketplace.json` and `.agents/plugins/marketplace.json`: the
  marketplaces for each host.
- `release/`: the ZIPs for upload, built by `scripts/package_plugins.py`.
- `docs/evidence.md`: what the eval records show about the current text.
- `docs/evals/`: the eval records, with an index that says which are superseded.
- `docs/provenance.json` and `docs/provenance-claim-routing.json`: where each part of the
  skill texts comes from, and what changed in each version.
- `docs/researches/`: the research note behind the claim-routing skills, in Korean.
- `docs/plugin-evals/`: suites for `claude plugin eval`, kept out of the plugins.
- `EXAMPLES.md`: replies from the eval records, with and without the principles.
- `tests/`: checks on the manifests, the provenance and these documents.
- `AGENTS.md`: the rules for changing this repository.

## License

MIT. See [LICENSE](LICENSE).
