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

## Use as standing instructions

To keep the behaviour on in every conversation, without calling the skill, use the
same text as standing instructions. It is in
[`instructions/communicative-rationality.md`](instructions/communicative-rationality.md),
the Principles section of the skill without the Activation paragraph. Use one route
per host. Installing the skill as well loads the same text twice.

### claude.ai

Paste the file's contents into Settings → Instructions for Claude. This is the form
measured in the preference-form eval. claude.ai applies saved instructions when they
look relevant to the conversation. The text says "in every response" to cover that,
but how often it applies there has not been measured. To limit it to one project,
paste it into that project's instructions instead.

### Claude Code

For every project on your machine, save the file as a user rule. Claude Code loads
rules without `paths:` frontmatter at the start of every session:

```sh
mkdir -p ~/.claude/rules
curl -fsSL https://raw.githubusercontent.com/ajitta/communicative-rationality/v0.1.0/instructions/communicative-rationality.md -o ~/.claude/rules/communicative-rationality.md
```

For one repository and everyone who works in it, commit the file as
`.claude/rules/communicative-rationality.md`, or add an import line to the
repository's `CLAUDE.md`:

```text
@instructions/communicative-rationality.md
```

The import path is relative to the `CLAUDE.md` that contains it. Run `/memory` in a
session to check that the file was loaded.

### Codex

For every project, append the text to your global instructions:

```sh
mkdir -p ~/.codex
curl -fsSL https://raw.githubusercontent.com/ajitta/communicative-rationality/v0.1.0/instructions/communicative-rationality.md >> ~/.codex/AGENTS.md
```

For one repository, append it to the repository's `AGENTS.md`. Codex reads
`AGENTS.override.md` instead of `AGENTS.md` when both are in the same folder, so add
the text to the override file if you use one.

### One file for both

Claude Code reads a repository's `AGENTS.md` only when there is no `CLAUDE.md` or
`CLAUDE.local.md` in the working directory or above it. If the text lives in
`AGENTS.md` and the repository also has a `CLAUDE.md`, add `@AGENTS.md` to that
`CLAUDE.md` so both tools read it.

### Before you turn it on everywhere

The text was measured on chat requests, not on coding sessions. In a coding agent it
asks every reply to open with the purpose of the request and to report only checks
that actually ran. That may help or may just add a line. Try it in one project
before you add it globally.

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
- `instructions/communicative-rationality.md`: the Principles text alone, for use as
  standing instructions.
- `tests/`: manifest and provenance checks.

## License

MIT. See [LICENSE](LICENSE).
