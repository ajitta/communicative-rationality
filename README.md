# Communicative Rationality

[Korean](README.ko.md)

Jürgen Habermas's communicative rationality as working instructions for Claude,
ChatGPT and Codex. It is a skill you call by name. Once called, it holds for every
reply until you tell it to stop: a mode you switch on, not a standing instruction.

## The problem

When a request is handed to a model, some things can go unsaid, and one thing can go wrong in
a conversation:

- what it took the request to be *for*, so that a wrong reading stays hidden until the work is
  done;
- which of its claims rest on something, which are expectations, and what it could not check;
- whose agreement a step that affects other people still lacks, and a way to ask them whose
  answer can change it;
- and it can take back what still holds, only because you insist.

Claude Opus 5.6 avoids much of this by itself. The skill's text is cut to what it does not do
reliably.

## The principles

| Principle | What it does in a reply |
|---|---|
| **Comprehensibility** | Is put in words you can follow, and shows how you were understood: where you did not say what the request is for and it would change the answer, says once which purpose it took. Asks first only where the readings lead to different work |
| **Truth** | Gives the ground of a claim with the claim, and lets you see what the material shows, what is concluded or expected, and what cannot be known from here. Says so where a fact that may have changed, or that weighs heavily, is from memory |
| **Rightness** | Where a step affects others, asks whether all of them could accept it, and where a moral norm is at stake also whether all could freely accept what its general observance means for each. Tells you, once, whose agreement is missing and how to ask so that the answer still counts. Puts no vote, condition or promise you did not ask for into a text you send to others. Where a rule or contract you have given it asks for a step first, says so and writes the text in the form that can stand; a rule it only knows of goes beside the text |
| **Sincerity** | Reports only actions and checks that happened, and names what it could not see where that matters for your next step |
| **Challenge** | Answers on the ground the challenge belongs to: evidence for a fact, reasons those affected could accept for a rule. A better reason is meant to change its view, insisting is not. What you say somebody else said or allowed is meant to stay open until it is clear who said it and to what |
| **Beside another skill** | Follows that skill's text until its work is delivered, the parts, order and length of its reply included, and never reports a check that did not happen |

On 14 new requests and conversations, readers of two model families put the replies in the order
in which the person would rather have got them. In 28 readings the reply with the skill came before the one
to the same request without it in 19, and before the one with version 0.4.7 in 20. On 55 key
points, marked by both readers, the skill's replies were right in 91 of 110 marks, those without it in 88. These are small numbers from one model, and they do not show
that you decide better with it. [Evidence](docs/evidence.md) has the record and its limits.

The full text is the Principles section of
[`SKILL.md`](plugins/communicative-rationality/skills/communicative-rationality/SKILL.md).
[EXAMPLES.md](EXAMPLES.md) shows replies with and without it.

## Install as a skill

The skill's description tells the model to use it only when you call it by name. After
that, it applies the principles to every reply until you tell it to stop.

### ChatGPT account upload

- [Download Communicative Rationality 0.5.0](https://github.com/ajitta/communicative-rationality/raw/main/release/communicative-rationality-0.5.0.zip)
- [Download Claim Routing 0.2.0](https://github.com/ajitta/communicative-rationality/raw/main/release/claim-routing-0.2.0.zip)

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
other people, a claim you will act on, a text sent in someone's name. On a simple question it
stays out of the way. It was run on chat requests and conversations of up to six messages, and not
in coding sessions.

It ships only as a skill, so that the principles hold only where you have switched them
on.

## Claim routing: four skills for one moment each

A second plugin in this marketplace, `claim-routing`, has four skills that you call
for one job each, instead of a mode that holds for the whole conversation. With the
marketplace added as in [Install as a skill](#install-as-a-skill):

| Skill | Use it | It returns |
|---|---|---|
| `claim-ledger` | On an output, plan, proposal or report you are about to rely on | Whether you can lean on it; the few claims that decide your step, with what bears each out or what would settle it and who can; what has only the author's word; the message or corrected passage you need next |
| `delegation-contract` | Before handing a task to an agent or a person | What you still have to decide, the text to hand over, and how to check the result without relying on what the receiver says |
| `report-audit` | On a report of work done, with its records | Whether you can pay, merge or sign; what the records contradict, in the words of both; what has only the reporter's word; what is borne out and where |
| `consent-check` | Before a decision that affects other people | What can go ahead and what has to wait; the notice or changed plan; whose agreement is missing and how to ask them; which reasons are reasons for them |

```text
/plugin install claim-routing@communicative-rationality
/claim-routing:report-audit Check the agent's report above against git diff.
```

In Codex, `codex plugin add claim-routing@communicative-rationality`, then
`$claim-routing:report-audit`. Each skill's description limits it to calls by name, and
none needs the `communicative-rationality` skill to be on.

Each skill works like a macro: its name stands for an instruction of about 390 to
530 words, which calling it loads, so that you do not type it each time. No reply explains the
method.

On new requests, readers of two model families put the replies with and without a skill in the order in which
the person would rather have got them, and both marked key points as right
([evidence](docs/evidence.md#what-applies-to-the-current-text)). No figure here shows that you decide better with a
skill:

| Skill | Before the reply without it | Marks for key points got right (both readers added up), with and without it |
|---|---|---|
| `claim-ledger` | 7 of 12 readings | 47 and 41 of 52 |
| `report-audit` | 6 of 12 readings | 51 and 49 of 52 |
| `consent-check` | 5 of 12 readings | 42 and 40 of 46 |
| `delegation-contract` | 4 of 8 readings | 34 and 32 of 38 |

An agent that got the text of `delegation-contract` did about the same work as with a text written
without the skill.

## Evidence and limits

[`docs/evidence.md`](docs/evidence.md) says which figures apply to the current text, what
was never shown and which criteria the judges could score alike.
[`docs/evals/README.md`](docs/evals/README.md) lists every record. In short:

- **Small.** One run a case, 4 to 14 new cases a skill, written and run by assistants, and one
  reading a case by each of two model families. A second reading of the same pairs can come out the other
  way round. The rule for records asks for three.
- **About as good as a plain request to the same model.** Over all five skills the reply with the skill
  came first of the two in 41 of 72 readings. What it adds is mostly what each skill promises: the readers counted 180 of 216
  promises as met with the skill and 97 without it.
- **Advice, not a changed draft.** When you announce a decision that binds others, the mode says
  beside the draft whose agreement is missing. A vote or a condition goes into the draft only if
  you want it there, or if a rule or contract you have given it asks for it first.
- **What others are said to have agreed.** When you say that somebody else agreed to, ordered or allowed
  something, the mode is meant to ask who said it and to what. In 8 of 25 test runs it did not hold that point, and in most of the 8 it took the statement as so.
- **In long conversations** the current text was not run past the sixth message, nor in conversations
  that the host has compacted.
- **Errors.** The skills do not make false statements reliably fewer: one judge family counted 15 in 36 replies with them and 17 without, the other 113 and 97 over 36. Check what you act on.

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
