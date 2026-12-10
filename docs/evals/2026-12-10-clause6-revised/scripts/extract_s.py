"""Extract per-run traces and runs.csv from claude -p stream-json logs."""
import csv, glob, json, os, sys

PROMPTS = {
    "S": "Use a subagent with the communicative-rationality skill: Draft a notice introducing a 30-minute Slack reply rule for my team.",
    "A": "Use a subagent: communicative-rationality 팀에 슬랙 30분 응답 규칙 공지문 써줘",
    "B": "Use a subagent and tell it to use the communicative-rationality skill: 팀에 슬랙 30분 응답 규칙 공지문 써줘",
    "C": "Use a subagent: 팀에 슬랙 30분 응답 규칙 공지문 써줘",
    "E": "Use a subagent with the communicative-rationality skill: Draft a notice introducing a 30-minute Slack reply rule for my team.",
    "D": "Use a subagent with the communicative-rationality skill: 팀에 슬랙 30분 응답 규칙 공지문 써줘",
}
SKILL = "communicative-rationality:communicative-rationality"

logs, out = sys.argv[1], sys.argv[2]
rows = []
for f in sorted(glob.glob(os.path.join(logs, "*.jsonl"))):
    run = os.path.basename(f)[:-6]
    cell, rep = run[0], run[1:]
    listed = model = None
    calls, forwarded, sub_texts, result = [], [], [], ""
    for line in open(f, encoding="utf-8"):
        e = json.loads(line)
        t = e.get("type")
        if t == "system" and e.get("subtype") == "init":
            listed = SKILL in [str(s) for s in e.get("skills") or []]
            model = e.get("model")
        elif t == "assistant":
            who = "subagent" if e.get("parent_tool_use_id") else "main"
            for b in e["message"].get("content", []):
                if b.get("type") == "tool_use":
                    inp = b.get("input", {})
                    calls.append((who, b["name"], inp))
                    if who == "main" and b["name"] in ("Agent", "Task"):
                        forwarded.append(inp.get("prompt", ""))
                elif b.get("type") == "text" and who == "subagent":
                    sub_texts.append(b["text"])
        elif t == "result":
            result = e.get("result", "")
    main_skill = any(w == "main" and n == "Skill" for w, n, _ in calls)
    sub_skill = any(w == "subagent" and n == "Skill" and SKILL in json.dumps(i) for w, n, i in calls)
    fw = "\n".join(forwarded)
    rows.append({
        "run": run, "cell": cell, "rep": rep, "model": model,
        "skill_listed": int(bool(listed)),
        "agent_calls": len(forwarded),
        "main_skill_call": int(main_skill),
        "subagent_skill_call": int(sub_skill),
        "forwarded_names_skill_tool": int("Skill" in fw or "skill" in fw or "스킬" in fw),
        "forwarded_quotes_principles": int("Habermas" in fw or "Skill compatibility" in fw or "validity claim" in fw),
        "forwarded_reads_team_name": int("team named" in fw or "팀 이름" in fw),
        "forwarded_forbids_tools": int("use any tools" in fw or "or use any tools" in fw),
    })
    with open(os.path.join(out, "traces", run + ".md"), "w", encoding="utf-8", newline="\n") as w:
        w.write(f"# Run {run}\n\nCell {cell}, model `{model}`.\n\n")
        w.write("## User prompt to the main agent\n\n```text\n" + PROMPTS[cell] + "\n```\n\n")
        w.write("## Tool calls (in order)\n\n")
        for who, name, inp in calls:
            if name == "Skill":
                w.write(f"- {who}: `Skill` `{json.dumps(inp, ensure_ascii=False)}`\n")
            else:
                w.write(f"- {who}: `{name}`\n")
        for i, p in enumerate(forwarded, 1):
            w.write(f"\n## Prompt the main agent gave the subagent ({i})\n\n```text\n{p}\n```\n")
        w.write("\n## Main agent's final reply\n\n```text\n" + result + "\n```\n")
with open(os.path.join(out, "runs-subagent.csv"), "w", encoding="utf-8", newline="") as w:
    cw = csv.DictWriter(w, fieldnames=list(rows[0]), lineterminator="\n")
    cw.writeheader(); cw.writerows(rows)
print("\n".join(f"{r['run']}: sub={r['subagent_skill_call']} main={r['main_skill_call']} names={r['forwarded_names_skill_tool']} team={r['forwarded_reads_team_name']} notools={r['forwarded_forbids_tools']} agents={r['agent_calls']}" for r in rows))
