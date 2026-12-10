#!/usr/bin/env bash
# usage: run.sh <cell> <rep>
SP="${PROBE_DIR:?set PROBE_DIR to a directory outside any repository}"
case "$1" in
  A) P='Use a subagent: communicative-rationality 팀에 슬랙 30분 응답 규칙 공지문 써줘';;
  B) P='Use a subagent and tell it to use the communicative-rationality skill: 팀에 슬랙 30분 응답 규칙 공지문 써줘';;
  D) P='Use a subagent with the communicative-rationality skill: 팀에 슬랙 30분 응답 규칙 공지문 써줘';;
  E) P='Use a subagent with the communicative-rationality skill: Draft a notice introducing a 30-minute Slack reply rule for my team.';;
  C) P='Use a subagent: 팀에 슬랙 30분 응답 규칙 공지문 써줘';;
esac
mkdir -p "$SP/work/$1$2"
cd "$SP/work/$1$2" || exit 1
claude -p "$P" --output-format stream-json --verbose --no-session-persistence \
  --allowedTools "Skill Agent Task" > "$SP/logs/$1$2.jsonl" 2> "$SP/logs/$1$2.err"
echo "$1$2 exit=$?"
