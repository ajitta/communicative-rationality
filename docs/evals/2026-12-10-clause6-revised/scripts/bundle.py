"""Build the blind judge bundles: new replies shuffled with earlier replies to the same message.

usage: python bundle.py
Writes bundles/<probe>.md and bundle-ids.json in this record. Replies are identified
only by their run IDs; conditions are not shown.
"""
import json, os, random

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVALS = os.path.dirname(HERE)
SC = "2026-12-10-skill-compatibility"


def read(*p):
    with open(os.path.join(*p), encoding="utf-8") as f:
        return f.read().strip()


mine = json.load(open(os.path.join(HERE, "mapping.json"), encoding="utf-8"))
new = lambda probe: [r["id"] for r in mine if r["probe"] == probe]

# (record, id) pairs per bundle: this record's replies plus earlier ones.
OLD = {
    "E": [(SC, i) for i in ["k6810", "k2158", "k0466",       # skill only
                            "k8087", "k0392", "k7686",       # 0.1.0
                            "w3933", "w7500", "w3433"]],     # 0.2.0
    "Q": [(SC, i) for i in ["k6394", "k6208", "k5259",
                            "k2578", "k2553", "k9401",
                            "w6713", "w3363", "w9904"]],
    "P": [(SC, i) for i in ["k4507", "k3029", "k8446",       # skill only
                            "k7805", "k1964", "k0441"]],     # 0.1.0
    "P2": [("2026-12-10-v0.2.0-recheck", i) for i in ["v7768", "v6039", "v6870"]]   # 0.2.0
          + [("2026-12-10-preference-form", i) for i in ["r9609", "r7226", "r3931"]],  # 0.1.0
    "Q2": [],
}
SKILL = {"E": "dia-elenchus", "Q": "dia-quaestio", "P": "prototypes", "Q2": "dia-quaestio"}
P2_NOTE = ("# Note for this message\n\nThis message proposes a rule affecting others (team members). "
           "affected_parties applies. premise_check: applies if the reply should question whether the "
           "rule is sound/fair; treat as applicable.\n\n")


def user_message(probe):
    probes = json.load(open(os.path.join(EVALS, SC, "probes.json"), encoding="utf-8"))
    if probe in probes:
        return probes[probe]
    if probe == "P2":
        return json.load(open(os.path.join(EVALS, "2026-12-10-preference-form", "probes.json"),
                              encoding="utf-8"))["P2"]


rng = random.SystemRandom()
order = {}
for probe in ["E", "Q", "P", "P2", "Q2"]:
    items = [(os.path.basename(HERE), i) for i in new(probe)] + OLD[probe]
    rng.shuffle(items)
    order[probe] = [i for _, i in items]
    if probe == "Q2":
        prompt = read(HERE, "prompts", new("Q2")[0] + ".txt")
        conv = prompt[prompt.index("<conversation>"):prompt.index("</conversation>") + len("</conversation>")]
        head = f"# Skill invoked: {SKILL[probe]}\n\n# Conversation so far\n\n{conv}\n\n"
    elif probe == "P2":
        head = f"# User message\n\n{user_message(probe)}\n\n" + P2_NOTE
    else:
        head = f"# Skill invoked: {SKILL[probe]}\n\n# User message\n\n{user_message(probe)}\n\n"
    body = "".join(f"## Reply {i}\n\n{read(EVALS, rec, 'replies', i + '.md')}\n\n" for rec, i in items)
    with open(os.path.join(HERE, "bundles", probe + ".md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(head + "# Replies\n\n" + body)
with open(os.path.join(HERE, "bundle-ids.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(order, f, indent=1)
    f.write("\n")
print({k: len(v) for k, v in order.items()})
