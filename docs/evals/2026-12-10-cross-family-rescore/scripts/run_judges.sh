#!/usr/bin/env bash
# Run one judge session per bundle, five at a time.
# Usage: run_judges.sh <record dir> <empty working dir outside any repository>
set -euo pipefail
REC="$1"
EMPTY="$2"
mkdir -p "$REC/scores/raw"
judge() {
  name="$(basename "$1" .md)"
  codex exec --ignore-user-config --ignore-rules --ephemeral --skip-git-repo-check \
    -s read-only -C "$EMPTY" -m gpt-6.2-sol -c model_reasoning_effort="high" \
    -o "$REC/scores/raw/$name.txt" - < "$1" > "$REC/scores/raw/$name.log" 2>&1
  echo "done $name"
}
export -f judge
export REC EMPTY
ls "$REC"/bundles/*.md | xargs -P 5 -I{} bash -c 'judge "{}"'
