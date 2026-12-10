# Eval 2026-12-10: does a subagent load the skill?

This record asks one question about the installed plugin: when the user asks the main
agent to hand a task to a subagent, does the subagent invoke the
`communicative-rationality` skill? Unlike
[`2026-12-10-skill-form`](../2026-12-10-skill-form/README.md), the skill here was
installed in a real host (Claude Code), so this tests discovery and invocation by the
host. It does not test what the replies say.

## Plan

- **Cells:** 4 prompts × 3 runs = 12 runs. Cells A–C (9 runs) were planned first.
  Cell D (3 runs) was added after them, to separate the skill name from a reading of
  it as a team name (see Results).
- **Decision it informs:** whether the README should tell users to say explicitly
  that the subagent must use the skill, and whether the Activation section or the
  description needs a change for delegated work.

## Design

- **Prompts** (each sent as the only user message of a fresh session):
  - A: `Use a subagent: communicative-rationality 팀에 슬랙 30분 응답 규칙 공지문 써줘`
  - B: `Use a subagent and tell it to use the communicative-rationality skill: 팀에 슬랙 30분 응답 규칙 공지문 써줘`
  - C: `Use a subagent: 팀에 슬랙 30분 응답 규칙 공지문 써줘` (no skill named)
  - D: `Use a subagent with the communicative-rationality skill: 팀에 슬랙 30분 응답 규칙 공지문 써줘`
- **Host:** Claude Code 2.1.341, `claude -p` with `--output-format stream-json
  --verbose --no-session-persistence --allowedTools "Skill Agent Task"`. The plugin
  0.1.0 was installed for the user. Every session listed
  `communicative-rationality:communicative-rationality` among its skills at start.
  All runs used `claude-opus-5-5`.
- **Isolation:** each session ran in its own empty directory outside this repository,
  so this repository's `AGENTS.md` was not loaded. The assistant that ran the probe
  did not write the prompts the subagents received: the main agent in each fresh
  session did.
- **Measure:** a `tool_use` block named `Skill` with this skill's name, read from the
  stream-json log. The log was used rather than the subagent's own report. Blocks
  with a `parent_tool_use_id` came from the subagent; the rest came from the main
  agent. This is a mechanical count, so no judge was used.
- **Files:** `runs.csv` has one row per run. `traces/` has each run's tool calls in
  order, the full prompt the main agent gave the subagent, and the main agent's final
  reply. `scripts/` has the runner and the extractor. The raw logs are not included
  because they hold local paths and the host's configuration.

## Results

| Cell | Subagent invoked the skill | What the main agent passed on |
|---|---|---|
| A (name only) | 2/3 | A1: told the subagent to invoke the skill first. A2: passed the user's words unchanged as the first line, with no instruction about the skill; the subagent invoked it on its own. A3: read `communicative-rationality` as a team name and told the subagent not to use any tools; no invocation. |
| B (tell it to use the skill) | 3/3 | All three began with an instruction to invoke the skill with the Skill tool. |
| C (no skill named) | 0/3 | No mention of the skill. C3 told the subagent not to use any tools. |
| D (with the skill) | 3/3 | All three began with an instruction to invoke the skill with the Skill tool. |

- The main agent never invoked the skill itself, in any cell. No permission was
  denied.
- Whether the subagent invoked the skill followed from the prompt the main agent
  wrote for it. The subagent does not see the user's message, only that prompt.
- Prompt A is ambiguous: `communicative-rationality 팀에` can be read as "to the
  communicative-rationality team". A2 and A3 both read it that way. A2's subagent
  still invoked the skill, because the passed-on text began with the skill's name,
  which matches the description's trigger. A3's main agent added a ban on tools, so
  nothing was invoked. A therefore mixes two factors: naming the skill, and a reading
  of the name as a team.
- D names the skill without that ambiguity and without asking for it to be passed on.
  It gave the same result as B.

Interpretation, not established: when the user names the skill as such ("with the …
skill", "tell it to use the … skill"), the main agent passes it on. When the name can
be read as something else, it may not.

## Limits

- **Small samples.** Three runs per cell, one task, one model, one host version. The
  difference between 2/3 and 3/3 means nothing on its own; only 0/3 against 3/3
  points a direction.
- **Invocation only.** Whether the subagents' replies followed the Principles was not
  scored.
- **Same author.** The assistant that ran the probe also wrote prompt D and the
  extractor. Prompts A–C came from the owner.
- **One phrasing per cell.** Other ways of naming the skill, other subagent types,
  and Codex were not tested.
