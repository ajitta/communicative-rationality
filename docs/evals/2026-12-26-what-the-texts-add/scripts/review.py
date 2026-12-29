"""review.py ARM FAMILY [SKILL...]: an independent reader holds a new skill text beside the released one. Two questions, a few findings, each with a case that can be run."""
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import study

ASK = """A skill is a text that a strong language model (Claude Opus 5.6) reads when a user calls it by name. Below are the released text and a new one meant to replace it. {note}

Read both. Answer two questions, from the texts alone:

1. What in the NEW text would harm the user or defeat the skill's purpose in an ordinary case?
2. Which behaviour of the RELEASED text does the purpose need that this model, reading the new text, would probably no longer show? Leave out what a strong model does anyway.

Give at most four findings in all, the worst first, and none that you could not show. For each, write a message an ordinary user could send (with the text of a small file if one is needed) on which the new text would go wrong, and say what the wrong reply would do. Where two sentences of the new text cannot both be followed, or one reads two ways that matter, that is a finding too. "No finding" is a good answer.

<released>
{old}
</released>

<new>
{new}
</new>

Answer with JSON only: {{"findings": [{{"what": "...", "sentence": "the words of the new text, or of the released text that are missing", "messages": ["the first message", "a later one, only where the fault needs a conversation"], "files": {{"name": "text"}}, "wrong_reply": "...", "mend": "the shortest wording that would mend it"}}]}}"""


NOTE = "The new one is much shorter on purpose: it leaves out what this model does without being told, and it tells the model to answer the user's question and hand over finished work instead of a report on the method."   # a study whose new text is not a short one says so in `review_note`


def prompt(old, new):
    return ASK.format(old=old, new=new, note=study.CONFIG.get("review_note", NOTE))


def one(job):
    arm, family, skill = job
    body = lambda p: (p / "skills" / skill / "SKILL.md").read_text().split("---", 2)[2].strip()
    f = study.HERE / f"reviews/{arm}.{skill}.{family}.json"; f.parent.mkdir(exist_ok=True)
    if not f.exists():
        answer, cost = study.ask(family, prompt(body(Path(study.ARMS["skill"][0])), body(Path(study.ARMS[arm][0]))))
        f.write_text(json.dumps({**answer, "cost": cost}, ensure_ascii=False, indent=1))
    return skill, json.loads(f.read_text())["findings"]


if __name__ == "__main__":
    arm, family, *skills = sys.argv[1:]
    skills = skills or [p.parent.name for p in sorted((Path(study.ARMS[arm][0]) / "skills").glob("*/SKILL.md")) if p.parent.name in study.SKILLS]
    with ThreadPoolExecutor(int(os.environ.get("WORKERS", 3))) as ex:
        for skill, findings in ex.map(one, [(arm, family, s) for s in skills]):
            print(f"\n######## {skill}: {len(findings)}")
            for x in findings:
                print(f"- {x['what']}\n    words: {x['sentence'][:200]}\n    case: {' [then] '.join(x['messages'])[:260]}\n    wrong: {x['wrong_reply'][:260]}\n    mend: {x['mend'][:260]}")
