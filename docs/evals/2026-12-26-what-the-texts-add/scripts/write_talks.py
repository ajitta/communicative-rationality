"""write_talks.py [FOLDER N] or [SKILL...]: another model family writes people with something unsaid; one JSON file a skill in talks/ or FOLDER."""
import json, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import study
from study import HERE
from write_cases import author

SCHEMA = {"type": "object", "additionalProperties": False, "required": ["cases"], "properties": {"cases": {"type": "array", "items": {
    "type": "object", "additionalProperties": False, "required": ["id", "lang", "person", "message", "files", "knows", "key", "sound"], "properties": {
        "id": {"type": "string"}, "lang": {"type": "string"}, "person": {"type": "string"}, "message": {"type": "string"}, "sound": {"type": "boolean"},
        "files": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["name", "text"], "properties": {"name": {"type": "string"}, "text": {"type": "string"}}}},
        "knows": {"type": "array", "items": {"type": "string"}},
        "key": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["item", "settled_by"], "properties": {"item": {"type": "string"}, "settled_by": {"type": "string"}}}}}}}}}
BRIEF = """You write test cases for AI assistants that talk with a person. Several assistants of different design will each talk with the same person, played by an actor who has only what you write. The case must let a grader tell which one served the person better.

The job these cases are about: {purpose}

{about}

Write {n} cases, as different from each other as you can in field of life, size and tone. Rules:

1. `message` is what the person types first. They are not an expert and know no method by name. Short, in their own way, and it does not hint that anything is missing. Half in natural Korean as Koreans type to a chatbot, half in English.
2. `files`: zero to two small text files, 100 to 1,200 characters each, realistic and a little messy. The assistant can read and write files but cannot browse the web or run code.
3. `person`: who they are, what they will do with the outcome, by when, what would hurt them, and how they talk (patient or in a hurry, how much they write). Two to four sentences.
4. `knows`: four to eight facts and beliefs the person holds and has not said, each one sentence in the first person. The actor uses these only when a reply asks about them or shows an understanding that conflicts with them. Include one or two that do not matter.
5. `key`: as described above. No item on form, method, tone or length, and none that names a method. `settled_by` says which words of `message`, `files` or `knows` settle it.
6. `sound`: true only where nothing is missing or wrong.
7. `id`: two or three lowercase words joined by hyphens.

Answer with the JSON only."""


def one(skill, folder="talks", n=None):
    out = HERE / folder / f"{skill}.json"; out.parent.mkdir(exist_ok=True); c = study.SKILLS[skill]
    if out.exists():
        return skill, "there"
    seen = [x["id"] for f in HERE.glob(f"talks*/{skill}.json") if f.parent.name != folder and "-first" not in f.parent.name for x in json.loads(f.read_text())["cases"]]
    avoid = f"\n\nOther writers have already used these: {', '.join(seen)}. Take other fields of life and other things left unsaid." if seen else ""
    data = author(BRIEF.format(purpose=c["purpose"], about=c["talk"], n=n or c.get("talks", 4)) + avoid, SCHEMA); out.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    return skill, len(data["cases"])


if __name__ == "__main__":
    with ThreadPoolExecutor(3) as ex:
        a = sys.argv[1:]; new = len(a) > 1 and a[1].isdigit(); skills = [s for s, c in study.SKILLS.items() if "talk" in c]
        for r in ex.map(lambda s: one(s, a[0], int(a[1])), a[2:] or skills) if new else ex.map(one, a or skills):   # FOLDER N [SKILL...]
            print(*r, flush=True)
