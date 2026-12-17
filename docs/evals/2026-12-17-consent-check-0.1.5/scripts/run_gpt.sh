#!/usr/bin/env bash
# GPT-family judge, one session per bundle and order, five at a time.
# Usage: run_gpt.sh <record dir> <empty working dir outside any repository>
# Empty ~/.codex/AGENTS.md before running and restore it after: neither ignore flag
# below leaves it out.
set -euo pipefail
REC="$1"; EMPTY="$2"
mkdir -p "$REC/scores/gpt/raw" "$EMPTY"
judge() {
  name="$(basename "$1" .md)"
  codex exec --ignore-user-config --ignore-rules --ephemeral --skip-git-repo-check \
    -s read-only -C "$EMPTY" -m gpt-6.2-sol -c model_reasoning_effort="high" \
    -o "$REC/scores/gpt/raw/$name.txt" - < "$1" > "$EMPTY/../consent-check-0.1.5-$name.log" 2>&1
  echo "done $name"
}
export -f judge
export REC EMPTY
ls "$REC"/bundles/*.md | grep -v subagent | xargs -P 5 -I{} bash -c 'judge "{}"'
