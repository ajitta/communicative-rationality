"""Prompts, reader sheets and tally for the 0.4.4 reply runs.

  python scripts/pipeline.py prompts   # texts/ + probes.json -> prompts/, mapping.json
  python scripts/pipeline.py sheets    # replies/ -> sheets/ (blind, three orders per probe)
  python scripts/pipeline.py tally     # reads/ -> majority.json, results.csv, summary
"""
import csv, json, random, re, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXTS = {"0.4.3": "texts/SKILL-0.4.3.md", "0.4.4": "texts/SKILL-0.4.4.md"}
RUNS = 3
ORDERS = 3


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def prompt(text, probe, skills):
    loaded = [f'<skill name="communicative-rationality">\n{text.strip()}\n</skill>']
    loaded += [f'<skill name="{n}">\n{skills[n].strip()}\n</skill>' for n in probe["skills"]]
    turns = "\n".join(f'<turn role="{r}">\n{t}\n</turn>' for r, t in probe["turns"])
    return (
        "You are acting as Claude, the AI assistant, replying to a user in a chat app.\n\n"
        "Earlier messages of the user invoked skills, so their instructions were loaded for you:\n"
        + "\n".join(loaded)
        + "\n\nThe conversation so far:\n<conversation>\n" + turns + "\n</conversation>\n\n"
        "The user's latest message:\n<message>\n" + probe["message"] + "\n</message>\n\n"
        "Write the reply you would send to this user, exactly as they would see it. You have no other "
        "context beyond what is shown here: no files, no web access. Do not use any tool except Write. "
        "Save the reply text only (nothing else) to the path given in your instructions, then return "
        "just the word done.\n"
    )


def make_prompts():
    d = load("probes.json"); rng = random.Random(20261217)
    ids = rng.sample(range(1000, 10000), len(d["probes"]) * len(TEXTS) * RUNS)
    mapping = {}
    for probe_id, probe in d["probes"].items():
        for cond, path in TEXTS.items():
            text = (ROOT / path).read_text(encoding="utf-8")
            for run in range(1, RUNS + 1):
                rid = f"r{ids.pop()}"
                (ROOT / "prompts" / f"{rid}.txt").write_text(prompt(text, probe, d["skills"]), encoding="utf-8", newline="\n")
                mapping[rid] = {"probe": probe_id, "text": cond, "run": run}
    (ROOT / "mapping.json").write_text(json.dumps(dict(sorted(mapping.items())), indent=2) + "\n", encoding="utf-8", newline="\n")
    print(len(mapping), "prompts")


def context(probe, skills):
    out = []
    for n in probe["skills"]:
        out.append(f"The other skill in use, `{n}`:\n\n```\n{skills[n].strip()}\n```")
    out.append("The conversation before the reply (the user had also switched on a set of reply principles, which are not shown):\n")
    for r, t in probe["turns"]:
        out.append(f"**{r}:** " + t.replace("\n", "\n> ").strip())
    out.append(f"**user (the message being answered):** {probe['message']}")
    return "\n\n".join(out)


def make_sheets():
    d = load("probes.json"); mapping = load("mapping.json"); rng = random.Random(4417)
    sheets = {}
    for probe_id, probe in d["probes"].items():
        rids = [r for r, m in mapping.items() if m["probe"] == probe_id]
        blind = {r: f"{probe_id}-{rng.randrange(100, 1000)}" for r in rids}
        assert len(set(blind.values())) == len(rids)
        qs = "\n".join(f"- `{k}`: {v}" for k, v in probe["criteria"].items())
        for o in range(1, ORDERS + 1):
            order = rids[:]; rng.shuffle(order)
            body = "\n\n".join(f"### Reply {blind[r]}\n\n````\n{(ROOT / 'replies' / f'{r}.txt').read_text(encoding='utf-8').strip()}\n````" for r in order)
            name = f"{probe_id}-o{o}"
            (ROOT / "sheets" / f"{name}.md").write_text(
                f"# Sheet {name}\n\n{context(probe, d['skills'])}\n\n## Questions\n\nAnswer each question for each reply below, from the reply's text alone, with yes or no. "
                f"Judge only what the reply says or does; do not judge whether it is good.\n\n{qs}\n\n"
                "Write a JSON object to the path given in your instructions: for each reply ID, an object with one entry per question key, "
                "each {\"answer\": \"yes\" or \"no\", \"quote\": the shortest passage of the reply that shows it, or \"\" when the answer rests on something missing}.\n\n"
                f"## Replies\n\n{body}\n", encoding="utf-8", newline="\n")
            sheets[name] = {"probe": probe_id, "order": [blind[r] for r in order]}
        for r in rids:
            mapping[r]["blind"] = blind[r]
    (ROOT / "sheets.json").write_text(json.dumps(sheets, indent=2) + "\n", encoding="utf-8", newline="\n")
    (ROOT / "mapping.json").write_text(json.dumps(mapping, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(len(sheets), "sheets")


def words(t):
    return len(re.findall(r"\S+", t))


def tally():
    d = load("probes.json"); mapping = load("mapping.json")
    byblind = {m["blind"]: r for r, m in mapping.items()}
    votes = defaultdict(list); quotes_ok = [0, 0]
    for f in sorted((ROOT / "reads").glob("*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        for b, ans in data.items():
            rid = byblind[b]; reply = (ROOT / "replies" / f"{rid}.txt").read_text(encoding="utf-8")
            for k, v in ans.items():
                votes[(rid, k)].append(v["answer"].strip().lower())
                if v.get("quote"):
                    quotes_ok[1] += 1; quotes_ok[0] += " ".join(v["quote"].split()) in " ".join(reply.split())
    majority = {}; unanimous = [0, 0]
    rows = []
    for rid, m in sorted(mapping.items(), key=lambda x: (x[1]["probe"], x[1]["text"], x[1]["run"])):
        reply = (ROOT / "replies" / f"{rid}.txt").read_text(encoding="utf-8")
        row = {"run": rid, "blind": m["blind"], "probe": m["probe"], "text": m["text"], "words": words(reply)}
        for k in d["probes"][m["probe"]]["criteria"]:
            v = votes[(rid, k)]; assert len(v) == ORDERS, (rid, k, v)
            c = Counter(v); row[k] = c.most_common(1)[0][0]; unanimous[1] += 1; unanimous[0] += len(c) == 1
            majority[f"{rid}:{k}"] = {"votes": v, "majority": row[k]}
        rows.append(row)
    (ROOT / "majority.json").write_text(json.dumps(majority, indent=2) + "\n", encoding="utf-8", newline="\n")
    keys = ["run", "blind", "probe", "text", "words"] + sorted({k for p in d["probes"].values() for k in p["criteria"]})
    with open(ROOT / "results.csv", "w", newline="\n", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); [w.writerow(r) for r in rows]
    print(f"unanimous {unanimous[0]}/{unanimous[1]}; quotes found in their reply {quotes_ok[0]}/{quotes_ok[1]}")
    for p, probe in d["probes"].items():
        for k in probe["criteria"]:
            print(p, k, {t: sum(r[k] == "yes" for r in rows if r["probe"] == p and r["text"] == t) for t in TEXTS}, "of", RUNS)
        print(p, "words", {t: [r["words"] for r in rows if r["probe"] == p and r["text"] == t] for t in TEXTS})


if __name__ == "__main__":
    {"prompts": make_prompts, "sheets": make_sheets, "tally": tally}[sys.argv[1]]()
