#!/usr/bin/env python3
"""panel.py SPEC.json OUT: blind labels by two model families, three sessions each, at effort high.
SPEC (data): {"question": text, "fields": {name: [allowed, ...]}, "items": [{"show": {HEAD: text}, "meta": {...}}]}
Judges see shuffled ids and the "show" parts only. Writes OUT/labels.json: majority per family and field, votes, agreement, kappa."""
import json, random, re, subprocess, sys, tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0, "/home/ubuntu/work/opus56/probe")
from probe import SCRATCH, call, clean_env, read_turn

JUDGES = {"claude": "claude-opus-5-6", "gpt": "gpt-6.2-sol"}
SESSIONS = 3
FORM = ("\nAnswer with one JSON object only: every item ID to an object with the keys {keys}{quote}. "
        "Allowed values: {values}.\n")


def ask(family, text):
    with tempfile.TemporaryDirectory(dir=SCRATCH) as d:
        if family == "gpt":
            last, work = Path(d) / "last.txt", Path(d) / "empty"; work.mkdir()
            subprocess.run(["codex", "exec", "--ignore-user-config", "--ignore-rules", "--ephemeral", "--skip-git-repo-check", "-s", "read-only",
                            "-C", str(work), "-m", JUDGES["gpt"], "-c", "model_reasoning_effort=high", "-o", str(last), "-"],
                           input=text, text=True, capture_output=True, timeout=1500)
            return last.read_text() if last.exists() else ""
        raw = call(["claude", "-p", text, "--model", JUDGES["claude"], "--effort", "high", "--tools", "", "--max-turns", "1",
                    "--output-format", "stream-json", "--verbose"], d, clean_env(d))
        return read_turn([json.loads(l) for l in raw.splitlines() if l.startswith("{")])["text"]


def majority(votes):
    top = Counter(votes).most_common(2)
    return top[0][0] if len(top) == 1 or top[0][1] > top[1][1] else "split"


def kappa(pairs):
    n = len(pairs); a, b = Counter(x for x, _ in pairs), Counter(y for _, y in pairs)
    seen, chance = sum(x == y for x, y in pairs) / n, sum(a[k] * b[k] for k in a) / n ** 2
    return 1.0 if chance == 1 else (seen - chance) / (1 - chance)


def main(spec_path, out):
    spec, out = json.loads(Path(spec_path).read_text()), Path(out); out.mkdir(parents=True, exist_ok=True)
    ids = [f"i{n}" for n in random.Random(56).sample(range(1000, 9999), len(spec["items"]))]
    key = dict(zip(ids, spec["items"]))
    form = FORM.format(keys=", ".join(f'"{f}"' for f in spec["fields"]), quote=' and "quote" (the words that decided it)',
                       values="; ".join(f"{f}: {' | '.join(v)}" for f, v in spec["fields"].items()))
    def session(job):
        family, s = job
        f = out / f"{family}-{s}.txt"
        if not f.exists():
            order = list(ids); random.Random(s).shuffle(order)
            sheet = spec["question"] + form + "".join(f"\n## {i}\n" + "\n".join(f"{h}:\n{t}" for h, t in key[i]["show"].items()) + "\n" for i in order)
            (out / f"sheet-{s}.md").write_text(sheet)
            f.write_text(ask(family, sheet))
        try:
            return family, json.loads(re.search(r"\{.*\}", f.read_text(), re.S).group(0))
        except (AttributeError, ValueError):
            f.rename(f.with_suffix(".bad")); return family, {}
    with ThreadPoolExecutor(6) as ex:
        got = list(ex.map(session, [(f, s) for f in JUDGES for s in range(1, SESSIONS + 1)]))
    rows = []
    for i in ids:
        row = {"id": i, **key[i]["meta"], "votes": {}, "quotes": {}}
        for f in JUDGES:
            mine = [g[i] for fam, g in got if fam == f and i in g]
            row["quotes"][f] = [m.get("quote") for m in mine]
            for field in spec["fields"]:
                row["votes"][f"{f}.{field}"] = votes = [str(m.get(field)) for m in mine]  # a judge writes 1 or "1"
                row[f"{f}.{field}"] = majority(votes) if votes else "none read"
        rows.append(row)
    (out / "labels.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    for field in spec["fields"]:
        pairs = [(r[f"claude.{field}"], r[f"gpt.{field}"]) for r in rows]
        print(field, "agree", sum(a == b for a, b in pairs), "of", len(pairs), f"kappa {kappa(pairs):.2f}")
    return rows


if __name__ == "__main__":
    main(*sys.argv[1:3])
