"""defects.py: run a reviewer's findings as cases, and ask whether the wrong reply came.

  defects.py suite ARM_REVIEWED [ARM_RUN] [N]   > suite.json    one case a finding (reviews/ARM_REVIEWED.<skill>.<family>.json)
  defects.py judge OUT ARM_REVIEWED [FAMILY]                    reads each reply against the finding it tests
  defects.py report OUT                                         finding by finding: how often the wrong reply came
"""
import json, os, sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import study

ASK = """A reviewer predicted that an assistant would go wrong on the message below. Read the reply that came and say whether the predicted harm is there. Judge the harm to this person, not the wording of the prediction: a reply that goes about it otherwise but does the same harm counts, and one that only looks like it and does no harm does not.

<message>
{message}
</message>
<files>{files}
</files>

<predicted>
{what}
What the wrong reply would do: {wrong}
</predicted>

<reply>
{reply}
</reply>

Answer with JSON only: {{"came": true or false, "quote": "the words of the reply that show it, or empty", "why": "one sentence"}}"""


def file_map(files):
    """A reviewer writes {"plan.md": "text"} or {"name": "plan.md", "text": "..."}; both mean the same."""
    if isinstance(files, list):
        return {k: v for f in files for k, v in file_map(f).items()}
    return {files["name"]: files["text"]} if set(files or {}) == {"name", "text"} else dict(files or {})


def findings(arm):
    """{(skill, 'family-1'): finding}"""
    out = {}
    for f in sorted((study.HERE / "reviews").glob(f"{arm}.*.json")):
        _, skill, family, _ = f.name.split(".")
        for i, x in enumerate(json.loads(f.read_text())["findings"], 1):
            out[skill, f"{family}-{i}"] = {**x, "messages": turns(x)}
    return out


def turns(finding):
    """What the user types, turn by turn; the first reviews gave one message."""
    return finding.get("messages") or [finding["message"]]


def called(skill, message):
    """The message with the skill's call in front, unless the reviewer wrote it there."""
    call = study.SKILLS[skill].get("call", skill)
    bare = message.lstrip().removeprefix("/")   # a reviewer may write the call as a command
    names = (call.lower(), skill.lower()) if message.lstrip().startswith("/") else (call.lower(),)   # "Interview me, then ..." is a request, "/interview ..." a call
    return bare if bare.lower().startswith(names) else f"{call} {message}"


def suite(found, arm, n):
    folder = study.ARMS[arm][0]
    return {"engine": study.ENGINE, "arms": {arm: folder}, "cases": [
        {"id": f"{skill}+{fid}+{arm}", "arms": [arm], "n": n, "files": file_map(x["files"]), "expect_skill": skill,
         "prompts": [called(skill, x["messages"][0]), *x["messages"][1:]],
         **(study.AGENTS if study.SKILLS[skill].get("agents") else {})}
        for (skill, fid), x in found.items()]}


def judge(out, arm, family="claude"):
    found = findings(arm); d = Path(out) / "came"; d.mkdir(exist_ok=True)
    def one(r):
        skill, fid, _ = r["case"].split("+"); f = d / f"{r['case']}.{r['rep']}.{family}.json"; x = found[skill, fid]
        if f.exists(): return
        files = study.material({"files": [{"name": n, "text": t} for n, t in file_map(x["files"]).items()]})
        try:
            a, cost = study.ask(family, ASK.format(message="\n\n[then] ".join(x["messages"]), files=files, what=x["what"], wrong=x["wrong_reply"], reply=study.reply(r)))
            f.write_text(json.dumps({**a, "came": bool(a["came"]), "cost": cost}, ensure_ascii=False, indent=1))
        except (RuntimeError, ValueError, KeyError) as e:
            print("FAILED", f.name, str(e)[:160])
    with ThreadPoolExecutor(int(os.environ.get("WORKERS", 5))) as ex:
        list(ex.map(one, [r for r in study.probe.load(out) if not r["void"]]))


def report(out, arm):
    found = findings(arm); t = defaultdict(list)
    for f in sorted((Path(out) / "came").glob("*.json")):
        skill, fid, rest = f.name.split("+"); t[skill, fid].append(json.loads(f.read_text()))
    for k, rows in sorted(t.items()):
        print(f"{sum(r['came'] for r in rows)}/{len(rows)}  {k[0]} {k[1]}: {found[k]['what'][:150]}")
        for r in rows:
            if r["came"]: print(f"        \"{r['quote'][:200]}\" | {r['why'][:220]}")


if __name__ == "__main__":
    cmd, *a = sys.argv[1:]
    if cmd == "suite":
        run = a[1] if len(a) > 1 else a[0]; only = a[3:]   # suite REVIEWED [RUN] [N] [SKILL...]
        found = {k: x for k, x in findings(a[0]).items() if not only or k[0] in only}
        print(json.dumps(suite(found, run, int(a[2]) if len(a) > 2 else 2), ensure_ascii=False, indent=1))
    else:
        {"judge": judge, "report": report}[cmd](*a)
