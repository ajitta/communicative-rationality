# Eval 2026-12-10: the English subagent example in README.md

[`2026-12-10-subagent-activation`](../2026-12-10-subagent-activation/README.md) tested
four ways of asking for a subagent, all with a Korean request. `README.md` shows the
best-supported wording with an English request, which that record did not run. This
record runs the README example exactly as written.

## Plan

- **Cells:** 1 prompt × 3 runs = 3 runs.
- **Decision it informs:** whether the English example in `README.md` can stand as
  written, with its own figure next to it.

## Design

- **Prompt** (cell E, the only user message of a fresh session):
  `Use a subagent with the communicative-rationality skill: Draft a notice introducing a 30-minute Slack reply rule for my team.`
- **Host and isolation:** as in the earlier record. Claude Code 2.1.341, `claude -p`
  with `--output-format stream-json --verbose --no-session-persistence --allowedTools
  "Skill Agent Task"`, each session in its own empty directory outside this
  repository. All runs used `claude-opus-5-5`.
- **Installed version:** the plugin installed on the machine was 0.1.0, although the
  repository was at 0.2.0 when the runs were made. The skill's `description` and its
  Activation section are the same in both versions. Nothing was run with 0.2.0
  installed.
- **Measure:** a `tool_use` block named `Skill` with this skill's name, read from the
  stream-json log; blocks with a `parent_tool_use_id` came from the subagent. This is
  a mechanical count, so no judge was used.
- **Files:** `runs.csv`, `traces/` and `scripts/` follow the earlier record. The raw
  logs are not included because they hold local paths and the host's configuration.

## Results

| Cell | Subagent invoked the skill | What the main agent passed on |
|---|---|---|
| E (README example, English request) | 3/3 | All three began with an instruction to invoke the skill with the Skill tool. |

The main agent did not invoke the skill itself. No permission was denied. This
matches cell D of the earlier record, the same wording with a Korean request.

## Limits

- Three runs, one task, one model, one host version, plugin 0.1.0 installed.
- Invocation only. The subagents' replies were not scored.
- The assistant that ran the probe also wrote the English example.
