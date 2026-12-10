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

Two eval records, with every prompt, reply and blind score:

- [`2026-12-10-preference-form`](docs/evals/2026-12-10-preference-form/README.md)
  measures the Principles text as an account preference.
- [`2026-12-10-skill-form`](docs/evals/2026-12-10-skill-form/README.md) measures the
  loaded skill, including the Activation section.

In short:

- **As a preference.** Compared with no preference, the text made replies name the
  purpose of the request (0/18 → 8–13/18), separate facts from judgments (0 → 11–12)
  and disclose their limits (7 → 18). Every run still delivered what was asked.
  Without the purpose sentence and the length rule, the proposal wording named the
  purpose in 0 of 9 runs and answered the simple question at a reasonable length in 0
  of 3.
- **As a loaded skill.** The purpose was named in 18 of 18 runs, and the rule that
  affects others was handled in 6 of 6. The simple question got a reasonable-length
  answer in 5 of 6 runs, at 287–371 characters on average against 153 with no
  instructions. This held both when the request came with the invocation and when it
  came one turn later. No reply mentioned the theory or the skill.
- **Limits.** Each cell has three runs. The probes, the rubric, most wordings and the
  Activation text were written by the same assistant that ran the evaluations, and
  the judges are the same model family. Only one probe concerns a rule that affects
  others. The skill was loaded by placing `SKILL.md` in the prompt, not through an
  installed host. Persistence was tested for one later turn only.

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
