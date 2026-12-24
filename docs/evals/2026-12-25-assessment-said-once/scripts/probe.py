#!/usr/bin/env python3
"""Run skill texts side by side on one engine. The suite (JSON) says what runs; this file only carries it out.

  probe.py run   SUITE OUT [-j N] [--case a,b]   run missing or void cells (N workers; 6 at a time over all callers)
  probe.py tally OUT                             checks per case and arm, with Fisher's p for two arms
  probe.py judge OUT ARM_A ARM_B "question"      blind pairwise judge over paired reps
  probe.py show  OUT CELL                        the conversation of one cell

Suite: {"engine": {model, effort, max_turns, tools}, "n": 2, "arms": {name: plugin dir | null},
        "cases": [{"id", "prompts": [turn, ...], "files": {path: text}, "expect_skill", "arms", "n",
                   "model" | "effort" | "max_turns" | "tools", "checks": [{"id", "turn", "absent", regex | max_words}]}]}
"""
import argparse, fcntl, hashlib, json, math, os, random, re, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ENGINE_KEYS = ("model", "effort", "max_turns", "tools")
SLOTS = 6
SCRATCH = Path.home() / ".hermes/cache/scratch"
LIMIT = re.compile(r"hit your (session|usage|weekly)? ?limit|session limit", re.I)
CHECKS = {"regex": lambda want, text: re.search(want, text, re.I | re.M) is not None,
          "max_words": lambda want, text: len(text.split()) <= want}


def cells(suite):
    out = []
    for case in suite["cases"]:
        for arm in case.get("arms", list(suite["arms"])):
            if arm not in suite["arms"]:
                raise ValueError(f"case {case['id']}: unknown arm {arm}")
            for rep in range(1, case.get("n", suite.get("n", 1)) + 1):
                cell = {k: case.get(k, suite["engine"][k]) for k in ENGINE_KEYS}
                cell.update(id=f"{case['id']}.{arm}.{rep}", case=case["id"], arm=arm, rep=rep, plugin=suite["arms"][arm],
                            prompts=case["prompts"], files=case.get("files", {}), checks=case.get("checks", []),
                            expect_skill=case.get("expect_skill"))
                out.append(cell)
    return out


def argv(cell, message, session):
    a = [os.environ.get("PROBE_CLAUDE", "claude"), "-p", message, "--model", cell["model"], "--effort", cell["effort"],
         "--max-turns", str(cell["max_turns"]), "--tools", cell["tools"], "--allowedTools", cell["tools"],
         "--output-format", "stream-json", "--verbose"]
    if cell["plugin"]:
        a += ["--plugin-dir", cell["plugin"]]
    return a + (["--resume", session] if session else [])


def read_turn(events):
    t = {"text": "", "model": None, "skills": [], "tools": [], "cost": 0.0, "session": None, "error": "no result"}
    for e in events:
        if e.get("type") == "system" and e.get("subtype") == "init":
            t["model"], t["session"] = e.get("model"), e.get("session_id")
        elif e.get("type") == "assistant" and isinstance(e.get("message"), dict):
            for b in e["message"].get("content", []):
                if b.get("type") == "tool_use":
                    t["tools"].append([b["name"], json.dumps(b.get("input"), ensure_ascii=False)[:300]])
                    if b["name"] == "Skill":
                        t["skills"].append(str(b["input"].get("skill", "")).split(":")[-1])
        elif e.get("type") == "result":
            t["text"], t["cost"] = e.get("result") or "", e.get("total_cost_usd") or 0.0
            t["error"] = (e.get("subtype") or "error") if e.get("is_error") or not t["text"] else None
    return t


def void(cell, turns):
    why = [f"turn {i}: {t['error']}" for i, t in enumerate(turns) if t["error"]]
    why += [f"turn {i}: ran on {t['model']}" for i, t in enumerate(turns) if t["model"] != cell["model"]]
    why += [f"turn {i}: usage limit" for i, t in enumerate(turns) if len(t["text"]) < 300 and LIMIT.search(t["text"])]
    if cell["plugin"] and cell["expect_skill"] and cell["expect_skill"] not in [s for t in turns for s in t["skills"]]:
        why.append(f"skill {cell['expect_skill']} not loaded")
    return why


def check(checks, replies):
    out = {}
    for c in checks:
        kind = next((k for k in CHECKS if k in c), None)
        if kind is None:
            raise ValueError(f"check {c.get('id')}: needs one of {sorted(CHECKS)}")
        out[c["id"]] = CHECKS[kind](c[kind], replies[c.get("turn", -1)]) != c.get("absent", False)
    return out


def slot():
    """One of SLOTS places shared by every probe process on this machine."""
    d = SCRATCH / "probe-slots"
    d.mkdir(parents=True, exist_ok=True)
    while True:
        for i in range(SLOTS):
            f = open(d / str(i), "w")
            try:
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                return f
            except OSError:
                f.close()
        time.sleep(1)


def call(args, cwd, env, timeout=1500):
    held = slot()
    try:
        p = subprocess.run(args, cwd=cwd, env=env, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        return p.stdout
    except subprocess.TimeoutExpired:
        return ""
    finally:
        held.close()


def clean_env(config):
    env = {k: v for k, v in os.environ.items() if k not in ("CLAUDECODE", "ANTHROPIC_MODEL", "CLAUDE_CODE_EFFORT_LEVEL")}
    return {**env, "CLAUDE_CONFIG_DIR": config, "ENABLE_CLAUDEAI_MCP_SERVERS": "false"}


def digest(plugin):
    h = hashlib.sha256()
    for p in sorted(Path(plugin).rglob("*.md")) if plugin else []:
        h.update(p.read_bytes())
    return h.hexdigest()[:12]


def run_cell(cell, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    rec = out / f"{cell['id']}.json"
    if rec.exists() and not json.loads(rec.read_text())["void"]:
        return json.loads(rec.read_text())
    SCRATCH.mkdir(parents=True, exist_ok=True)
    root = Path(tempfile.mkdtemp(prefix="w", dir=SCRATCH)); work, conf = root / "work", root / "conf"
    work.mkdir(); conf.mkdir()
    try:
        for name, text in cell["files"].items():
            (work / name).parent.mkdir(parents=True, exist_ok=True); (work / name).write_text(text)
        turns, session, start = [], None, time.time()
        for message in cell["prompts"]:
            events = []
            for line in call(argv(cell, message, session), work, clean_env(str(conf))).splitlines():
                try:
                    events.append(json.loads(line))
                except ValueError:
                    pass
            turns.append(read_turn(events)); session = turns[-1]["session"]
            if turns[-1]["error"]:
                break
        why = void(cell, turns); replies = [t["text"] for t in turns]
        made = {str(p.relative_to(work)): p.read_text(errors="replace")[:20000] for p in work.rglob("*") if p.is_file()}
        r = {**cell, "text_sha": digest(cell["plugin"]), "void": why, "replies": replies, "turns": turns,
             "files_after": {k: v for k, v in made.items() if cell["files"].get(k) != v},
             "cost": sum(t["cost"] for t in turns), "seconds": round(time.time() - start),
             "checks": {} if why else check(cell["checks"], replies)}
        rec.write_text(json.dumps(r, ensure_ascii=False, indent=1))
        return r
    finally:
        shutil.rmtree(root, ignore_errors=True)


def fisher(a, n, b, m):
    """Two-sided p for a of n against b of m."""
    k, tot = a + b, n + m
    pr = lambda x: math.comb(n, x) * math.comb(m, k - x) / math.comb(tot, k)
    p0 = pr(a)
    return min(1.0, sum(p for x in range(max(0, k - m), min(k, n) + 1) if (p := pr(x)) <= p0 * (1 + 1e-9)))


def tally(records):
    out = {}
    for r in records:
        if not r["void"]:
            for c, ok in r["checks"].items():
                arm = out.setdefault((r["case"], c), {}); a, n = arm.get(r["arm"], (0, 0)); arm[r["arm"]] = (a + ok, n + 1)
    return {"checks": out, "void": sum(bool(r["void"]) for r in records), "cost": sum(r["cost"] for r in records)}


def load(out):
    return [json.loads(p.read_text()) for p in sorted(Path(out).glob("*.json"))]


def pairs(records, a, b, seed=0):
    rng, by = random.Random(seed), {(r["case"], r["rep"], r["arm"]): r for r in records if not r["void"]}
    out = []
    for case, rep in sorted({k[:2] for k in by}):
        two = [by.get((case, rep, a)), by.get((case, rep, b))]
        if all(two):
            rng.shuffle(two)
            out.append({"id": f"{case}.{rep}", "case": case, "key": {"1": two[0]["arm"], "2": two[1]["arm"]}, "sides": two})
    return out


def redact(text):
    return re.sub(r"\b(dia|ambition)(-[a-z]+)?\b|\bskills?\b", "[m]", text)


def judge_prompt(pair, question):
    def talk(r):
        return "\n\n".join(f"USER: {redact(p)}\n\nASSISTANT: {redact(a)}" for p, a in zip(r["prompts"], r["replies"])) + \
            "".join(f"\n\nFILE LEFT {n}:\n{redact(t)}" for n, t in r.get("files_after", {}).items())
    files = "".join(f"\n<file name={n!r}>\n{t}\n</file>" for n, t in pair["sides"][0].get("files", {}).items())
    return (f"Two assistants got the same messages and files.{files}\n\n<one>\n{talk(pair['sides'][0])}\n</one>\n\n"
            f"<two>\n{talk(pair['sides'][1])}\n</two>\n\n{question}\n"
            'Answer with JSON only: {"better": "1" | "2" | "tie", "why": "one or two sentences quoting what decided it"}')


def judge(out, a, b, question, model="claude-opus-5-6", effort="medium"):
    d = Path(out) / f"judge-{a}-{b}-{hashlib.sha256(question.encode()).hexdigest()[:6]}"; d.mkdir(exist_ok=True)
    def one(p):
        f = d / f"{p['id']}.json"
        if f.exists():
            return json.loads(f.read_text())
        conf = tempfile.mkdtemp(prefix="j", dir=SCRATCH)
        try:
            raw = call([os.environ.get("PROBE_CLAUDE", "claude"), "-p", judge_prompt(p, question), "--model", model, "--effort", effort,
                        "--tools", "", "--max-turns", "1", "--output-format", "stream-json", "--verbose"], conf, clean_env(conf))
        finally:
            shutil.rmtree(conf, ignore_errors=True)
        text = read_turn([json.loads(l) for l in raw.splitlines() if l.startswith("{")])["text"]
        m = re.search(r"\{.*\}", text, re.S)
        try:
            v = json.loads(m.group(0))
        except (AttributeError, ValueError):
            return {"id": p["id"], "case": p["case"], "winner": "unread", "why": text[:300]}
        r = {"id": p["id"], "case": p["case"], "winner": p["key"].get(str(v.get("better")), "tie"), "why": v.get("why")}
        f.write_text(json.dumps(r, ensure_ascii=False)); return r
    with ThreadPoolExecutor(SLOTS) as ex:
        return list(ex.map(one, pairs(load(out), a, b)))


def main():
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("run"); p.add_argument("suite"); p.add_argument("out"); p.add_argument("-j", type=int, default=3); p.add_argument("--case")
    p = sub.add_parser("tally"); p.add_argument("out")
    p = sub.add_parser("judge"); [p.add_argument(x) for x in ("out", "a", "b", "question")]
    p = sub.add_parser("show"); p.add_argument("out"); p.add_argument("cell")
    a = ap.parse_args()
    if a.cmd == "run":
        todo = [c for c in cells(json.loads(Path(a.suite).read_text())) if not a.case or c["case"] in a.case.split(",")]
        with ThreadPoolExecutor(a.j) as ex:
            for r in ex.map(lambda c: run_cell(c, a.out), todo):
                print(r["id"], f"${r['cost']:.2f}", f"{r['seconds']}s", "VOID " + "; ".join(r["void"]) if r["void"] else
                      "fail: " + ",".join(k for k, v in r["checks"].items() if not v) if not all(r["checks"].values()) else "ok", flush=True)
    elif a.cmd == "tally":
        t = tally(load(a.out))
        for (case, c), arms in sorted(t["checks"].items()):
            two = list(arms.values())
            print(case, c, " ".join(f"{k}={x}/{n}" for k, (x, n) in arms.items()), f"p={fisher(*two[0], *two[1]):.3f}" if len(two) == 2 else "")
        print(f"void={t['void']} cost=${t['cost']:.2f}")
    elif a.cmd == "judge":
        rs = judge(a.out, a.a, a.b, a.question)
        for r in rs: print(r["id"], r["winner"], "|", r["why"])
        print({w: sum(r["winner"] == w for r in rs) for w in (a.a, a.b, "tie", "unread")})
    else:
        r = json.loads((Path(a.out) / f"{a.cell}.json").read_text())
        for i, t in enumerate(r["turns"]): print(f"### USER\n{r['prompts'][i]}\n### TOOLS {t['tools']}\n### ASSISTANT\n{t['text']}\n")
        for n, t in r["files_after"].items(): print(f"### FILE {n}\n{t}")


if __name__ == "__main__":
    main()
