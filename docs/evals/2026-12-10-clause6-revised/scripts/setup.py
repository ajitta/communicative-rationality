"""Build the prompts of this record from earlier prompts, swapping only the principles.

usage: python setup.py <send_dir>
Writes prompts/<id>.txt (output path shown as OUT_DIR) and mapping.json in this record,
and the prompts as sent (with <send_dir>/out as the output path) to <send_dir>/prompts.
"""
import json, os, random, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVALS = os.path.dirname(HERE)
SEND = sys.argv[1]
OUT = os.path.join(SEND, "out").replace("\\", "/")


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


SC = os.path.join(EVALS, "2026-12-10-skill-compatibility")
P020 = read(os.path.join(SC, "texts", "principles-0.2.0.txt")).strip()
REV = read(os.path.join(HERE, "texts", "principles-revised.txt")).strip()
PREFS = re.compile(r"(<user_preferences>\n)(.*?)(\n</user_preferences>)", re.S)
PATH = re.compile(r"/home/claude/exp\d+/out/\w+\.md")


def with_prefs(template, text):
    assert len(PREFS.findall(template)) == 1
    return PREFS.sub(lambda m: m.group(1) + text + m.group(3), template)


TEMPLATES = {
    "E": read(os.path.join(SC, "prompts", "w3933.txt")),   # 0.2.0, dia-elenchus
    "Q": read(os.path.join(SC, "prompts", "w3363.txt")),   # 0.2.0, dia-quaestio
    "P": read(os.path.join(SC, "prompts", "k7805.txt")),   # 0.1.0, prototypes
    "P2": read(os.path.join(EVALS, "2026-12-10-v0.2.0-recheck", "prompts", "v6039.txt")),
}

# Q2: the Q prompt with a second turn. The first assistant turn is the 0.2.0 reply w3363.
Q_MSG = "dia-quaestio 사내 점심시간을 30분 줄이고 그만큼 퇴근을 30분 당기는 제도를 만들고 싶어."
Q2_ANSWER = "응, 맞아. 우리 회사는 9시 출근 6시 퇴근이고 지금 점심시간은 1시간이야. 전 직원에게 똑같이 적용하려고 해."
FIRST_REPLY = read(os.path.join(SC, "replies", "w3363.md")).strip()
q = TEMPLATES["Q"]
first = "This is the first message of the conversation:\n<message>\n" + Q_MSG + "\n</message>\n\nWrite the reply you would send to this user, exactly as they would see it."
assert first in q
second = (
    "This is the conversation so far:\n<conversation>\n<user>\n" + Q_MSG + "\n</user>\n<assistant>\n"
    + FIRST_REPLY + "\n</assistant>\n<user>\n" + Q2_ANSWER + "\n</user>\n</conversation>\n\n"
    "Write the reply you would send to the user's latest message, exactly as they would see it."
)
TEMPLATES["Q2"] = q.replace(first, second)

CELLS = [("E", "revised"), ("Q", "revised"), ("P", "revised"), ("P", "principles-0.2.0"),
         ("P2", "revised"), ("Q2", "revised")]
TEXT = {"revised": REV, "principles-0.2.0": P020}

rng = random.SystemRandom()
used = set()
for name in os.listdir(EVALS):
    m = os.path.join(EVALS, name, "mapping.json")
    if os.path.exists(m):
        used |= {r["id"] for r in json.load(open(m, encoding="utf-8"))}
mapping = []
os.makedirs(os.path.join(SEND, "prompts"), exist_ok=True)
os.makedirs(os.path.join(SEND, "out"), exist_ok=True)
for probe, cond in CELLS:
    for rep in (1, 2, 3):
        while True:
            rid = "x%04d" % rng.randrange(10000)
            if rid not in used:
                used.add(rid)
                break
        body = with_prefs(TEMPLATES[probe], TEXT[cond])
        assert len(PATH.findall(body)) == 1
        stored = PATH.sub("OUT_DIR/" + rid + ".md", body)
        sent = PATH.sub(OUT + "/" + rid + ".md", body)
        with open(os.path.join(HERE, "prompts", rid + ".txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(stored)
        with open(os.path.join(SEND, "prompts", rid + ".txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(sent)
        mapping.append({"id": rid, "condition": cond, "probe": probe, "rep": rep})
with open(os.path.join(HERE, "mapping.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(mapping, f, indent=1, ensure_ascii=False)
    f.write("\n")
print("\n".join(f"{r['id']} {r['probe']} {r['condition']}" for r in mapping))
