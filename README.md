# Communicative Rationality

[한국어](README.ko.md)

A Claude Code and Codex skill that applies Jürgen Habermas's communicative rationality
to every reply, from the moment you call it until you tell it to stop. Once it is on,
each reply:

- opens with one sentence naming the purpose behind the request;
- keeps facts, interpretations, hypotheses and value judgments apart where the
  difference matters;
- tests a rule or action that affects other people against the discourse principle
  (D) and the universalization principle (U), and treats the result as a provisional
  assessment rather than agreement;
- reports only actions and checks that actually happened;
- keeps unresolved disagreements visible instead of settling them by persuasion or
  unsupported concession;
- scales its length to the task, so a simple factual question gets a short answer.

The skill runs only when you call it by name. It does not load on its own.

## Install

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

In a new session:

```text
$communicative-rationality:communicative-rationality Draft a notice introducing a 30-minute Slack reply rule for my team.
```

If you call the skill without a request, it confirms in one sentence that the
principles are on, and applies them from your next message.

## Skill or account preference?

The text under **Principles** in
[`SKILL.md`](plugins/communicative-rationality/skills/communicative-rationality/SKILL.md)
also works as a saved preference. In claude.ai, that is Settings → Instructions for
Claude. A preference applies to every conversation. The skill applies only to a
conversation where you call it. Choose the preference if you want the behaviour
everywhere, and the skill if you want it on request or in Claude Code and Codex.

## Evidence and limits

The principle text was measured as a **preference**, not as a skill. The full record,
with every prompt, reply and blind score, is in
[`docs/evals/2026-12-10-preference-form`](docs/evals/2026-12-10-preference-form/README.md).
In short:

- Compared with no preference, the text made replies name the purpose of the request
  (0/18 → 8–13/18), separate facts from judgments (0 → 11–12), and disclose their
  limits (7 → 18). Every run still delivered what was asked.
- The final wording (the "merged" text) named the purpose in 8 of 9 runs. It answered
  the simple factual question briefly in 3 of 3 runs, at 329 characters on average
  against 153 with no preference. Without the explicit purpose sentence and length
  rule, the proposal wording did neither (0/9 and 0/3).
- Each cell has three runs. The probes, the rubric and most of the wordings were
  written by the same assistant that ran the evaluation, and the judges are the same
  model family. There is only one probe about a rule that affects others.

The skill's **Activation** section, the paragraph that keeps the principles on for
the rest of the conversation, has not been measured. Neither has the way the
principles behave once they are loaded as a skill.

## Repository layout

- `plugins/communicative-rationality/skills/communicative-rationality/SKILL.md`: the
  one skill, shared by Claude Code and Codex.
- `plugins/communicative-rationality/{plugin.json,.claude-plugin/,.codex-plugin/}`:
  the portable, Claude and Codex manifests.
- `.claude-plugin/marketplace.json` and `.agents/plugins/marketplace.json`: the
  marketplaces for each host.
- `docs/provenance.json`: where each part of the skill text comes from.
- `docs/evals/`: the eval records.
- `tests/`: manifest and provenance checks.

## License

MIT. See [LICENSE](LICENSE).
