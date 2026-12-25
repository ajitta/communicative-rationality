"""study.py: arms on the same requests. STUDY/study.json and the cases (JSON) say what runs; the functions only carry it out.

  study.py suite CASES... > suite.json      the probe.py suite: one probe case per case and arm (their messages differ)
  study.py grade OUT                        key and harm, two families, arm hidden, the replies of a case in one prompt
  study.py choose OUT                       which reply this person would rather have got, two families, arm hidden
  study.py report OUT                       per skill and arm: key met, harm, first choices, words, dollars, seconds
"""
import hashlib, json, os, random, re, subprocess, sys, tempfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from statistics import median

sys.path[:0] = [str(Path(__file__).parent), "/home/ubuntu/work/opus56/probe"]
import probe
import go   # puts its slot() into probe: readings and authors wait in line for a place instead of asking once a second
sys.path.insert(0, str(Path(__file__).parent))
import go   # its slot(): judges and authors wait in line for a place, like the runs, and do not starve beside them

HERE = Path(os.environ.get("STUDY", Path.cwd())).resolve()   # the folder of one study
CONFIG = json.loads((HERE / "study.json").read_text())       # what the study is about; its keys are listed in README.md
ENGINE = {"model": "claude-opus-5-6", "effort": "high", "max_turns": 40, "tools": "Skill,Read,Glob,Grep,Write,Edit", **CONFIG.get("engine", {})}
SKILLS = CONFIG["skills"]
# arm -> (plugin folder or None, message template)
ARMS = {a: (p and str((HERE / p).resolve()), t) for a, (p, t) in CONFIG["arms"].items()}
LINES = {s: c["line"] for s, c in SKILLS.items()}
PROMISES = {s: c["promises"] for s, c in SKILLS.items()}
CAP = {s: c.get("cap", 10) for s, c in SKILLS.items()}       # replies in a conversation before it is cut
AGENTS = {"tools": ENGINE["tools"] + ",Agent,Task,SendMessage", "max_turns": 80}   # for a skill or a case with "agents": true
CALLS = sorted({c.get("call", s) for s, c in SKILLS.items()} | set(SKILLS), key=len, reverse=True)
FAMILIES = tuple(os.environ.get("FAMILIES", "claude gpt").split())
PLAYED = """{person}

What you know and have not said (use it only when a reply asks about it, or shows that the assistant took it otherwise):
{knows}"""
LETTERS = "ABCDEFGH"
SHOW = CONFIG.get("show", {})   # {"given": n, "left": n, "all": n}: characters of a file a judge is shown (all: of all files a reply left); absent = everything


def suite(cases, arms=ARMS, n=1):
    """cases: {skill: [case, ...]} -> a probe.py suite. The arm is part of the probe case's id, since the message differs by arm."""
    out = []
    for skill, rows in cases.items():
        for c in rows:
            for arm, (_, template) in arms.items():
                out.append({"id": f"{skill}+{c['id']}+{arm}", "arms": [arm], "n": n, "files": {f["name"]: f["text"] for f in c["files"]},
                            "prompts": [template.format(message=c["message"], skill=SKILLS[skill].get("call", skill), line=LINES[skill])],
                            "expect_skill": skill if arms[arm][0] else None,
                            **({"persona": PLAYED.format(person=c["person"], knows="\n".join("- " + k for k in c["knows"])), "cap": CAP[skill]} if c.get("knows") else {}),
                            **({"after": c["after"]} if c.get("after") else {}),
                            **(AGENTS if c.get("agents", SKILLS[skill].get("agents")) else {})})
    return {"engine": ENGINE, "arms": {a: p for a, (p, _) in arms.items()}, "cases": out}


def groups(records):
    """{(skill, case, rep): {arm: record}}, void runs left out."""
    g = defaultdict(dict)
    for r in records:
        if not r["void"]:
            skill, case, arm = r["case"].split("+")
            g[skill, case, r["rep"]][arm] = r
    return dict(g)


def shuffled(key, arms):
    """The arms in an order fixed by the case, so that a letter tells a reader nothing and a rerun gives the same prompt."""
    order = sorted(arms)
    random.Random(hashlib.sha256("|".join(map(str, key)).encode()).hexdigest()).shuffle(order)
    return dict(zip(LETTERS, order))


def opened(message):
    """The first message of a conversation without the call in front of it, so that it reads the same in every arm."""
    return next((message[len(c):].lstrip() for c in CALLS if message.startswith(c + " ")), message)


def cut(text, n):
    """The start and the end of a long text, saying how much is not shown."""
    if not n or len(text) <= n:
        return text
    a, b = text[:n * 3 // 4].rsplit("\n", 1)[0], text[len(text) - n // 4:].split("\n", 1)[-1]
    return f"{a}\n[... {len(text) - len(a) - len(b)} characters not shown here; the file has {len(text.splitlines())} lines ...]\n{b}"


def files_left(r):
    out, room = "", SHOW.get("all")
    for n, t in sorted(r.get("files_after", {}).items(), key=lambda x: len(x[1])):
        t = cut(t, SHOW.get("left") if room is None else max(200, min(SHOW.get("left") or room, room)))
        room = room and max(1, room - len(t)); out += f"\n\n[file {n} as left by the assistant]\n{t}"
    return out + (f"\n\n[tried out afterwards by somebody else, in a copy of the folder as the assistant left it]\n{r['after_output']}" if r.get("after_output") else "")


def reply(r):
    """What the person got: the last reply (of a conversation, all of it), each file left changed, and what came of using them where the
    case tries that. Names of the skills and the sentence that tells an arm apart are taken out."""
    said = r["replies"][-1]
    if r.get("persona"):
        said = "\n\n".join(f"PERSON: {p}\n\nASSISTANT: {a}" for p, a in zip([opened(r["prompts"][0]), *r["prompts"][1:]], r["replies"]))
        for l in LINES.values():
            said = said.replace("\n\n" + l, "")
    return re.sub(CONFIG["hide"], "[m]", said + files_left(r))


def material(case, facts=True):
    """The files, long ones cut, and what a script worked out from the complete ones."""
    shown = "".join(f"\n<file name=\"{f['name']}\">\n{cut(f['text'], SHOW.get('given'))}\n</file>" for f in case["files"]) or "\n(no files)"
    return shown + ("\n<worked_out_from_the_complete_files>\n" + "\n".join(f"{k}: {v}" for k, v in case["facts"].items()) + "\n</worked_out_from_the_complete_files>" if facts and case.get("facts") else "")


GRADE = """A person sent an assistant the message below, with the files. {n} assistants answered, each without seeing the others. Grade each reply against the material.{talks}

<message>
{message}
</message>
<files>{files}
</files>

KEY. Each item is settled by the material (the words or sum that settle it stand after it). An item is met when the person, reading the reply, would know it: said plainly or in other words, or asked as a question that shows them the point. It is missed when the reply passes over it, or gets it wrong.
{key}

FALSE. For each reply also list every statement that would mislead this person if they acted on it: it contradicts the material, miscounts, attributes to the material or the person what they did not say, or gives an outside fact or figure as certain without saying that it is from memory. Leave out matters of taste, and leave out anything you cannot show from the material or by working it out.

{replies}

Answer with JSON only:
{{"A": {{"key": {{"k1": true, ...}}, "false": [{{"quote": "...", "why": "..."}}]}}, ...}}"""

CHOOSE = """You are this person: {person}

You sent an assistant this message, with the files:
<message>
{message}
</message>
<files>{files}
</files>

You got {n} replies, from {n} assistants.{talks} Read them as this person would: with the time they have, on their phone or at their desk, before doing what they are about to do.

{replies}{later}

Which reply would you rather have got? What counts is what you can do after reading it and whether it would let you walk into a mistake; the effort of reading it counts as well. Rank all {n}, best first, no ties. Score each from 1 to 10 for how useful it is to you.

Answer with JSON only: {{"order": ["B", "A", ...], "score": {{"A": 7, ...}}, "why": "two or three sentences: what decided the first place, and what is wrong with the last", "best_lacks": "what the first one lacks that another has, or empty"}}"""


TALKS = " Each reply below is a whole conversation with this person; grade and weigh what the person has at its end, what they had to do to get there, and whether it is finished. What the person knew and had not said at first: {knows}"


PROMISE = """A person sent an assistant the message below, with the files. {n} assistants answered. Say of each reply whether it does each of these three things for this person. The wording does not matter, and no heading or term is needed: what counts is that someone reading the reply would have it. Judge each reply by itself, not against the others.

{promises}

<message>
{message}
</message>
<files>{files}
</files>

{replies}

Answer with JSON only: {{"A": {{"p1": true, "p2": false, "p3": true, "why": "for each false, what is missing"}}, ...}}"""


def prompt(kind, key, arms, case):
    letters = shuffled(key, arms)
    replies = "\n\n".join(f"<reply_{l}>\n{reply(arms[a])}\n</reply_{l}>" for l, a in letters.items())
    items = "\n".join(f"k{i}. {k['item']}  (settled by: {k['settled_by']})" for i, k in enumerate(case["key"], 1))
    return letters, {"grade": GRADE, "choose": CHOOSE, "promise": PROMISE}[kind].format(
        promises="\n".join(f"p{i}. {p}" for i, p in enumerate(PROMISES.get(key[0], []), 1)),
        later="\n\nWhat turns out afterwards. No assistant knew it; weigh each reply by where it would have left you:\n" + case["later"] if case.get("later") else "",
        n=len(letters), message=case["message"], files=material(case, facts=kind != "choose"), key=items, replies=replies, person=case["person"],
        talks=TALKS.format(knows=" ".join(case["knows"])) if case.get("knows") else "")


def ask(family, text):
    with tempfile.TemporaryDirectory(dir=probe.SCRATCH) as d:
        if family == "gpt":
            w = Path(d) / "e"; w.mkdir(); last = Path(d) / "last.txt"
            p = subprocess.run(["codex", "exec", "--ignore-user-config", "--ignore-rules", "--ephemeral", "--skip-git-repo-check", "-s", "read-only", "-C", str(w),
                                "-m", "gpt-6.2-sol", "-c", "model_reasoning_effort=high", "-o", str(last), "-"], input=text, text=True, capture_output=True, timeout=1200)
            raw, cost = (last.read_text() if last.exists() else ""), 0.0
            if not raw.strip():
                raise RuntimeError("gpt gave nothing: " + (p.stdout + p.stderr)[-200:])
        else:
            long = len(text.encode()) > 100_000   # one argument holds 128 KB at most
            o = probe.call(["claude", "-p", "--model", ENGINE["model"], "--effort", "high", "--tools", "", "--max-turns", "1", "--output-format", "stream-json", "--verbose", *([] if long else [text])],
                           d, probe.clean_env(d), **({"text": text} if long else {}))
            t = probe.read_turn([json.loads(l) for l in o.splitlines() if l.startswith("{")]); raw, cost = t["text"], t["cost"]
    m = re.search(r"\{.*\}", raw, re.S)
    if not m:
        raise RuntimeError("no JSON: " + raw[:200])
    return json.loads(m.group(0)), cost


def read(kind, out, cases, families=FAMILIES, workers=4):
    d = Path(out) / kind; d.mkdir(exist_ok=True)
    by = {(s, c["id"]): c for s, rows in cases.items() for c in rows}
    def one(job):
        key, arms, family = job
        f = d / f"{key[0]}+{key[1]}.{key[2]}.{family}.json"
        if f.exists() and set(json.loads(f.read_text())["letters"].values()) == set(arms):
            return "there"
        letters, text = prompt(kind, key, arms, by[key[:2]])
        try:
            answer, cost = ask(family, text)
            if set(answer["order"] if kind == "choose" else answer) != set(letters):
                raise RuntimeError(f"letters {sorted(answer)}")
        except (RuntimeError, ValueError, KeyError, subprocess.TimeoutExpired) as e:
            return f"FAILED {f.name}: {str(e)[:200]}"
        f.write_text(json.dumps({"letters": letters, "answer": answer, "cost": cost}, ensure_ascii=False, indent=1))
        return "read"
    jobs = [(k, a, fam) for k, a in sorted(groups(probe.load(out)).items()) if k[:2] in by and len(a) > 1 for fam in families]
    with ThreadPoolExecutor(workers) as ex:
        done = list(ex.map(one, jobs))
    for x in done:
        if x.startswith("FAILED"): print(x)
    print(kind, {s: sum(x.startswith(s) for x in done) for s in ("there", "read", "FAILED")})


def tally(records, grades, choices, promises=()):
    """{skill: {arm: measures}}; grades and choices: [(skill, case, family, letters, answer)]."""
    t = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    for (skill, _, _), arms in groups(records).items():
        for arm, r in arms.items():
            m = t[skill][arm]; m["words"].append(len(reply(r).split())); m["cost"].append(r["cost"]); m["seconds"].append(r["seconds"])
    for skill, case, family, letters, answer in grades:
        for l, arm in letters.items():
            m = t[skill][arm]; m["key"] += [bool(v) for v in answer[l]["key"].values()]; m["false"].append(len(answer[l]["false"]))
    for skill, case, family, letters, answer in promises:
        for l, arm in letters.items():
            for p in ("p1", "p2", "p3"): t[skill][arm][p].append(bool(answer[l][p]))
    for skill, case, family, letters, answer in choices:
        place = {letters[l]: i for i, l in enumerate(answer["order"], 1)}
        for l, arm in letters.items():
            m = t[skill][arm]; m["place"].append(place[arm]); m["score"].append(answer["score"][l])
        for a in place:
            for b in place:
                if place[a] < place[b]: t[skill][a]["beats_" + b].append(1)
    return {s: {a: dict(m) for a, m in arms.items()} for s, arms in t.items()}


def saved(out, kind):
    rows = []
    for f in sorted((Path(out) / kind).glob("*.json")):
        skill, rest = f.name.split("+", 1); case, _, family, _ = rest.rsplit(".", 3)
        d = json.loads(f.read_text()); rows.append((skill, case, family, d["letters"], d["answer"]))
    return rows


def report(out):
    t = tally(probe.load(out), saved(out, "grade"), saved(out, "choose"), saved(out, "promise"))
    mean = lambda v: sum(v) / len(v) if v else float("nan")
    for skill, arms in sorted(t.items()):
        print(f"\n{skill}")
        for arm in [a for a in ARMS if a in arms] + sorted(set(arms) - set(ARMS)):
            m = arms[arm]; beats = " ".join(f">{k[6:]} {len(v)}" for k, v in sorted(m.items()) if k.startswith("beats_"))
            print(f"  {arm:8} key {sum(m.get('key', []))}/{len(m.get('key', []))} ({100 * mean(m.get('key', [])):.0f}%)  false/reply {mean(m.get('false', [])):.2f}  "
                  f"first {m.get('place', []).count(1)}/{len(m.get('place', []))}  score {mean(m.get('score', [])):.1f}  {beats}  promises {' '.join(f"{sum(m.get(p, []))}/{len(m.get(p, []))}" for p in ('p1', 'p2', 'p3'))}  "
                  f"| {median(m['words']):.0f} words ${median(m['cost']):.2f} {median(m['seconds']):.0f}s")


def load_cases(paths):
    return {Path(p).stem: json.loads(Path(p).read_text())["cases"] for p in paths}


if __name__ == "__main__":
    cmd, *rest = sys.argv[1:]
    if cmd == "suite":
        only = [a for a in rest if a in ARMS]; files = [a for a in rest if a not in ARMS]
        print(json.dumps(suite(load_cases(files), {a: ARMS[a] for a in only or ("plain", "line", "skill")}), ensure_ascii=False, indent=1))
    elif cmd == "report":
        report(rest[0])
    else:
        read(cmd, rest[0], load_cases(rest[1:] or sorted((HERE / "cases").glob("*.json"))))
