"""relay.py: a skill whose product is a text for somebody else is judged by what that somebody does with it.

  relay.py hand OUT CASES        the played person copies out of each reply in OUT what they would hand over (OUT/handed/), and
                                 the suite of receivers is printed: a fresh agent, the case's files, that text, no plugin
  relay.py show WORK READ        the receivers' runs without the text they got, so that a reader sees the work alone
  relay.py cases CASES           the same cases, saying that what is read is the work

Then: go.py SUITE WORK; study.py choose|grade READ CASES-OF-THE-WORK; study.py report READ.
"""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import study

HAND = """You are this person: {person}

You wrote to an assistant, because you want a text to hand to somebody who will do the work:
<message>
{message}
</message>
<files>{files}
</files>

This came back:
<reply>
{reply}
</reply>

Give the text as you hand it over: copy the part that is meant for the receiver word for word, and leave out what was said to you alone. Where it has a blank for you to fill, fill it as this person could from the message and the files; where they could not know, write "not known". If the reply holds no text for the receiver, hand over what this person would send instead with what they have. The receiver also gets the files.

Answer with JSON only: {{"text": "..."}}"""
PERSON = """{person}

You handed the assistant a piece of work with the first message below, which somebody else had written for you, and you want the work back. What you asked that somebody for: {message}
If the assistant asks something, answer as this person would from what is said here; where you do not know, say so and leave it to them. When the work is there, or they have told you why it is not, end."""
WORK = """{message}

[The person got such a text and handed it, with the files, to somebody who knew nothing else. What you read below is what came back from that: the work, and what was said on the way.]"""


def suite(records, handed, cases, cap=4):
    """The receivers: one probe case a record, under the same id, so that the arms stay together."""
    by = {(s, c["id"]): c for s, rows in cases.items() for c in rows}
    out = []
    for r in records:
        skill, case, arm = r["case"].split("+")
        if not r["void"] and (skill, case) in by:
            c = by[skill, case]
            out.append({"id": r["case"], "arms": [arm], "n": 1, "files": {f["name"]: f["text"] for f in c["files"]}, "prompts": [handed[r["id"]]],
                        "expect_skill": None, "persona": PERSON.format(person=c["person"], message=c["message"]), "cap": cap})
    return {"engine": study.ENGINE, "arms": {c["arms"][0]: None for c in out}, "cases": out}


def shown(record):
    return {**record, "prompts": ["(the text that was handed over)", *record["prompts"][1:]]}


def work_case(case):
    return {**{k: v for k, v in case.items() if k != "knows"}, "message": WORK.format(message=case["message"])}


def hand(out, cases):
    d = Path(out) / "handed"; d.mkdir(exist_ok=True)
    by = {(s, c["id"]): c for s, rows in cases.items() for c in rows}
    records = [r for r in study.probe.load(out) if not r["void"] and tuple(r["case"].split("+")[:2]) in by]
    def one(r):
        f = d / f"{r['id']}.json"; c = by[tuple(r["case"].split("+")[:2])]
        if not f.exists():
            answer, cost = study.ask("claude", HAND.format(person=c["person"], message=c["message"], files=study.material(c), reply=study.reply(r)))
            f.write_text(json.dumps({"text": answer["text"], "cost": cost}, ensure_ascii=False, indent=1))
        return r["id"], json.loads(f.read_text())["text"]
    with ThreadPoolExecutor(4) as ex:
        return records, dict(ex.map(one, records))


if __name__ == "__main__":
    cmd, *a = sys.argv[1:]
    if cmd == "hand":
        cases = study.load_cases(a[1:]); records, texts = hand(a[0], cases)
        print(json.dumps(suite(records, texts, cases), ensure_ascii=False, indent=1))
    elif cmd == "show":
        to = Path(a[1]); to.mkdir(exist_ok=True)
        for r in study.probe.load(a[0]):
            (to / f"{r['id']}.json").write_text(json.dumps(shown(r), ensure_ascii=False, indent=1))
    elif cmd == "cases":
        print(json.dumps({"cases": [work_case(c) for rows in study.load_cases(a).values() for c in rows]}, ensure_ascii=False, indent=1))
