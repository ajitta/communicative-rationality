#!/usr/bin/env bash
# Run the `claude plugin eval` suite of one plugin without shipping it.
# Copies plugins/<plugin> and docs/plugin-evals/<plugin>/evals into a fresh temporary
# directory outside the repository and runs the eval there, so that the installed plugin
# stays unchanged and the runs do not load this repository's AGENTS.md.
#
#   bash docs/plugin-evals/run.sh <plugin> [extra claude plugin eval options...]
set -euo pipefail
plugin="${1:?usage: run.sh <plugin> [claude plugin eval options...]}"; shift
root="$(cd "$(dirname "$0")/../.." && pwd)"
[ -d "$root/plugins/$plugin" ] || { echo "no plugin: $plugin" >&2; exit 1; }
. "$root/docs/plugin-evals/engine.env"
export CLAUDE_CODE_EFFORT_LEVEL="$EVAL_ENGINE_EFFORT"
work="$(mktemp -d "${TMPDIR:-/tmp}/plugin-eval-$plugin.XXXXXX")"
cp -r "$root/plugins/$plugin" "$work/$plugin"
cp -r "$root/docs/plugin-evals/$plugin/evals" "$work/$plugin/evals"
echo "work dir: $work"
cd "$work"
claude plugin eval "$work/$plugin" --no-publish --trust-plugin --model "$EVAL_ENGINE_MODEL" \
  --report "$work/report.html" --json "$work/result.json" "$@"
