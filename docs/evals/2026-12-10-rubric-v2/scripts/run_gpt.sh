#!/usr/bin/env bash
# GPT-family judge, one session per v2 bundle, set up as in the cross-family rescore.
# Usage: run_gpt.sh <record dir> <empty working dir outside any repository>
set -euo pipefail
REC="$1"; EMPTY="$2"
mkdir -p "$REC/scores/gpt/raw"
judge() {
  name="$(basename "$1" .md)"
  codex exec --ignore-user-config --ignore-rules --ephemeral --skip-git-repo-check \
    -s read-only -C "$EMPTY" -m gpt-6.2-sol -c model_reasoning_effort="high" \
    -o "$REC/scores/gpt/raw/$name.txt" - < "$1" > "$EMPTY/../rubric-v2-$name.log" 2>&1
  echo "done $name"
}
export -f judge
export REC EMPTY
ls "$REC"/bundles/*.md | grep -v subagent | xargs -P 5 -I{} bash -c 'judge "{}"'
