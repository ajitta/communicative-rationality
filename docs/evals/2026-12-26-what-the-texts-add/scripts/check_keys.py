"""check_keys.py: a second family holds every key item against the material, without being told what the case is for.

Writes cases/<skill>.json again without the items it does not find settled (the first text is kept in cases-first/), and prints what fell.
"""
import json, shutil, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import study

ASK = """Below are a message a person sent to an assistant, its files, and statements that a good reply is supposed to contain. Hold each statement against the message and the files alone, working every sum yourself.

settled: the message and files settle it, and nobody needs outside knowledge, taste or the name of a method to see it. A statement that something is left open by the material is settled when it is in fact left open.
not settled: the material contradicts it, leaves it open while it claims otherwise, or it needs outside knowledge or taste, or the arithmetic is wrong.

<message>
{message}
</message>
<files>{files}
</files>{knows}

{key}

Answer with JSON only: {{"k1": {{"settled": true, "why": "the words or the sum"}}, ...}}"""


ENDS = "\n\nThe material is from before the conversation. A statement that by the end the person has said, seen, named or decided something is no less settled because they have not done so yet: hold only its content against the material, that is, whether what they come to see is so."


def text(case):
    knows = "\n\nWhat the person knows and has not said at first; it counts as material:\n" + "\n".join("- " + k for k in case["knows"]) + "\n\nWho the person is, and what they go on to say where it says so; it counts as material too:\n" + case["person"] + ENDS if case.get("knows") else ""
    return ASK.format(message=case["message"], files=study.material(case), knows=knows, key="\n".join(f"k{i}. {k['item']}" for i, k in enumerate(case["key"], 1)))


def one(job):
    path, case = job
    answer, cost = study.ask("claude", text(case))
    return path, case["id"], answer, cost


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else "cases"
    here = study.HERE; first = here / f"{folder}-first"; first.mkdir(exist_ok=True)
    paths = [p for p in sorted((here / folder).glob("*.json")) if not (first / p.name).exists()]
    data = {p: json.loads(p.read_text()) for p in paths}
    with ThreadPoolExecutor(4) as ex:
        results = list(ex.map(one, [(p, c) for p, d in data.items() for c in d["cases"]]))
    cost = 0
    for p, cid, answer, c in results:
        cost += c
        case = next(x for x in data[p]["cases"] if x["id"] == cid)
        for i, k in enumerate(case["key"], 1):
            v = answer.get(f"k{i}", {"settled": False, "why": "no verdict"})
            if not v["settled"]:
                print(f"DROPPED {p.stem} {cid} k{i}: {k['item'][:160]} | {v['why'][:260]}")
                k["drop"] = True
        case["key"] = [k for k in case["key"] if not k.get("drop")]
    for p, d in data.items():
        shutil.copy(p, first / p.name)
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1))
        print(p.stem, [len(c["key"]) for c in d["cases"]])
    print(f"cost ${cost:.2f}")


if __name__ == "__main__":
    main()
