#!/usr/bin/env bash
# usage: run_s.sh <rep>
# Cell S: the README subagent example, with the revised Principles as standing
# instructions appended to the main agent's system prompt.
SP="${PROBE_DIR:?set PROBE_DIR to a directory outside any repository}"
HERE="$(cd "$(dirname "$0")/.." && pwd)"
P='Use a subagent with the communicative-rationality skill: Draft a notice introducing a 30-minute Slack reply rule for my team.'
mkdir -p "$SP/work/S$1" "$SP/logs"
cd "$SP/work/S$1" || exit 1
claude -p "$P" --output-format stream-json --verbose --no-session-persistence \
  --append-system-prompt-file "$HERE/texts/principles-revised.txt" \
  --allowedTools "Skill Agent Task" > "$SP/logs/S$1.jsonl" 2> "$SP/logs/S$1.err"
echo "S$1 exit=$?"
