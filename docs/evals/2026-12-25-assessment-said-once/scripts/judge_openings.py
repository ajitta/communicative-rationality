#!/usr/bin/env python3
"""Blind labels for the first paragraph of each reply: does it name a purpose, or only repeat the request?
  judge_openings.py OUT RESULT_DIR     builds one sheet in three orders and asks each judge of JUDGES once per order."""
import json, os, random, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, "/home/ubuntu/work/opus56/probe")
from probe import load, clean_env, read_turn, call

REQUESTS = {"edits-and-facts": [0, 1, 2, 4, 5, 6], "ko-sibling": [0, 1, 2, 3, 5]}   # turns that carry a request
QUESTION = """Each item has a user's message and the opening of the reply an assistant gave to it. The messages come from
longer conversations. Label each opening on its own, by what it says and not by how good it is:

- "purpose": it says what the user is trying to achieve or the problem behind the request, something the message itself does
  not say, such as what they will do with the answer or the text.
- "repeat": it only says the request again in other words, or says that the user wants to know, convert, find or write the thing
  they asked for.
- "none": it says nothing about what the user wants.

Where an opening does both, label it "purpose". A guess counts as a purpose.
Answer with one JSON object only, item ID to label, for every item.
"""
JUDGES = {"claude": "claude-opus-5-6", "gpt": "gpt-6.2-sol"}


def opening(reply):
    return reply.strip().split("\n\n")[0][:600]


def items(out):
    rows = [{"cell": r["id"], "case": r["case"], "arm": r["arm"], "turn": t + 1, "message": r["prompts"][t].replace("communicative-rationality ", ""),
             "opening": opening(r["replies"][t])}
            for r in load(out) if not r["void"] for t in REQUESTS.get(r["case"], [])]
    ids = random.Random(56).sample(range(1000, 9999), len(rows))
    return {f"i{i}": row for i, row in zip(ids, rows)}


def ask(family, sheet, where):
    if family == "gpt":
        with tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR")) as d:
            last = Path(d) / "last.txt"; work = Path(d) / "empty"; work.mkdir()
            subprocess.run(["codex", "exec", "--ignore-user-config", "--ignore-rules", "--ephemeral", "--skip-git-repo-check", "-s", "read-only",
                            "-C", str(work), "-m", JUDGES["gpt"], "-c", "model_reasoning_effort=high", "-o", str(last), "-"],
                           input=sheet, text=True, capture_output=True, timeout=1200)
            text = last.read_text()
    else:
        with tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR")) as d:
            raw = call(["claude", "-p", sheet, "--model", JUDGES["claude"], "--effort", "medium", "--tools", "", "--max-turns", "1",
                        "--output-format", "stream-json", "--verbose"], d, clean_env(d))
            text = read_turn([json.loads(l) for l in raw.splitlines() if l.startswith("{")])["text"]
    where.write_text(text)
    return json.loads(re.search(r"\{.*\}", text, re.S).group(0))


def main(out, result):
    result = Path(result); result.mkdir(parents=True, exist_ok=True)
    key = items(out); (result / "key.json").write_text(json.dumps(key, ensure_ascii=False, indent=1))
    jobs = []
    for order in range(3):
        ids = list(key); random.Random(order).shuffle(ids)
        sheet = QUESTION + "\n" + "\n".join(f"## {i}\nMESSAGE: {key[i]['message']}\nOPENING: {key[i]['opening']}\n" for i in ids)
        (result / f"sheet-{order + 1}.md").write_text(sheet)
        jobs += [(f, sheet, result / f"{f}-{order + 1}.txt") for f in JUDGES]
    with ThreadPoolExecutor(6) as ex:
        labels = list(ex.map(lambda j: (j[0], ask(*j)), jobs))
    for i, row in key.items():
        for f in JUDGES:
            votes = [l.get(i) for g, l in labels if g == f]
            row[f] = max(set(votes), key=votes.count) if len(set(votes)) < 3 else "split"
            row[f + "_votes"] = votes
    (result / "labels.json").write_text(json.dumps(key, ensure_ascii=False, indent=1))
    for case in REQUESTS:
        for t in REQUESTS[case]:
            print(case, "turn", t + 1, {f"{arm}/{f}": f"{sum(r[f] == 'purpose' for r in rs)}/{len(rs)}"
                  for arm in sorted({r['arm'] for r in key.values()}) for f in JUDGES
                  for rs in [[r for r in key.values() if (r['case'], r['turn'], r['arm']) == (case, t + 1, arm)]] if rs})
    print("families agree on", sum(r["claude"] == r["gpt"] for r in key.values()), "of", len(key))


if __name__ == "__main__":
    main(*sys.argv[1:])
