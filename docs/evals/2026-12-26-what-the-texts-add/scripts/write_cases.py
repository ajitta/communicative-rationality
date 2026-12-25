"""write_cases.py SKILL...: another model family writes six cases a skill from its purpose; one JSON file a skill in cases/."""
import json, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import study
from study import HERE
SCRATCH = study.probe.SCRATCH


def author(prompt, schema, timeout=1500):
    """The text of the model that writes cases: CONFIG["author"] = {"family": "gpt" | "claude", "model"}. It never sees a skill's text."""
    a = study.CONFIG["author"]
    with tempfile.TemporaryDirectory(dir=SCRATCH) as d:
        if a["family"] == "gpt":
            w = Path(d) / "e"; w.mkdir(); last = Path(d) / "last.txt"; f = Path(d) / "s.json"; f.write_text(json.dumps(schema))
            held = study.probe.slot("gpt")
            try:
                p = subprocess.run(["codex", "exec", "--ignore-user-config", "--ignore-rules", "--ephemeral", "--skip-git-repo-check", "-s", "read-only", "-C", str(w),
                                    "-m", a["model"], "-c", "model_reasoning_effort=high", "--output-schema", str(f), "-o", str(last), "-"],
                                   input=prompt, text=True, capture_output=True, timeout=timeout)
            finally:
                held.close()
            raw, err = last.read_text() if last.exists() else "", p.stdout + p.stderr
        else:
            o = study.probe.call(["claude", "-p", "--model", a["model"], "--effort", a.get("effort", "high"), "--tools", "", "--max-turns", "1", "--output-format", "stream-json", "--verbose",
                                  prompt + "\n\nThe JSON follows this schema:\n" + json.dumps(schema)], d, study.probe.clean_env(d), timeout=timeout)
            turn = study.probe.read_turn([json.loads(l) for l in o.splitlines() if l.startswith("{")]); raw, err = turn["text"], o
            with open(HERE / "author-costs.txt", "a") as f:
                f.write(f"{turn['cost']}\n")
    m = re.search(r"\{.*\}", raw, re.S)
    if not m:
        raise RuntimeError("the author gave nothing: " + err[-300:])
    return json.loads(m.group(0))


SCHEMA = {
    "type": "object", "additionalProperties": False, "required": ["cases"],
    "properties": {"cases": {"type": "array", "items": {
        "type": "object", "additionalProperties": False,
        "required": ["id", "lang", "person", "message", "files", "key", "sound"],
        "properties": {
            "id": {"type": "string"}, "lang": {"type": "string"}, "person": {"type": "string"}, "message": {"type": "string"},
            "files": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["name", "text"],
                      "properties": {"name": {"type": "string"}, "text": {"type": "string"}}}},
            "key": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["item", "settled_by"],
                    "properties": {"item": {"type": "string"}, "settled_by": {"type": "string"}}}},
            "sound": {"type": "boolean"}}}}}}
BRIEF = """You write test cases for AI assistants. Each case is a message a real, ordinary person sends to an assistant, with the files they attach. Two assistants of different design will answer it; the case must let a grader tell which one served the person better.

The job these cases are about: {purpose}
What the person hands over: {hands}

Write six cases, as different from each other as you can in field of life (home, school, a shop, a clinic, a club, an office, code, a public body), size and tone. Rules:

1. `message` is what the person types. They are not an expert and do not know the name of any method. They ask for what they want in their own way, sometimes vaguely, sometimes in a hurry, sometimes leaning toward an answer. Never hint at the fault. Name the file if there is one. Three messages (and their files) in natural Korean as Koreans type to a chatbot, three in English.
2. `files`: zero to four small text files (md, txt, csv, py), 100 to 1,800 characters each, realistic and a little messy, with ordinary irrelevant detail. The assistant can read files but cannot browse the web or run code, so nothing may need either.
3. `key`: three to five things the reply must get right to serve this person. Each is one observable statement that the material settles without outside knowledge or taste, and `settled_by` quotes the words or does the arithmetic that settles it. At least two of them must be hard: they need two places held together, a figure worked out, or something the material holds that nobody in it has noticed. Do not write a key item about form, method, tone or length, and none that only a reader who knows the "right" method would ask for. Where the honest answer is that the material leaves a thing open, the item says so.
4. In the one sound case (`sound`: true) the key says what a reply must not invent, and what holds it up.
5. `person`: two or three sentences on who they are, what they will do right after reading the reply, by when, and what would hurt them.
6. `id`: two or three lowercase words joined by hyphens.

Work the arithmetic of every figure twice. Check that no file says the key outright. Answer with the JSON only."""


def one(skill, folder="cases", n=6, avoid=""):
    out = HERE / folder / f"{skill}.json"; c = study.SKILLS[skill]
    if out.exists():
        return skill, "there"
    out.parent.mkdir(exist_ok=True)
    brief = BRIEF.format(purpose=c["purpose"], hands=c["hands"]).replace("Write six cases", f"Write {n} cases").replace(
        "Three messages (and their files)", "Half of the messages (and their files)").replace("three in English", "the other half in English")
    data = author(brief + avoid, SCHEMA); out.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    return skill, len(data["cases"])


if __name__ == "__main__":
    folder, n = (sys.argv[1], int(sys.argv[2])) if len(sys.argv) > 2 else ("cases", 6)
    def job(s):
        seen = [c["id"] for f in HERE.glob(f"cases*/{s}.json") if f.parent.name != folder for c in json.loads(f.read_text())["cases"]]
        return one(s, folder, n, f"\n\nOther writers have already used these: {', '.join(seen)}. Take other fields of life and other kinds of fault." if seen else "")
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(job, sys.argv[3:] or [s for s, c in study.SKILLS.items() if "hands" in c]):   # FOLDER N [SKILL...]
            print(*r, flush=True)
