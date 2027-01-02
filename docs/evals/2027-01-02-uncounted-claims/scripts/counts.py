#!/usr/bin/env python3
"""counts.py: what the replies of ../2026-12-26-what-the-texts-add hold on three claims of the mode's text that no record had counted.

  counts.py checks      read/check-sentences.tsv: every sentence in which a reply says what it checked, did or could not check
  counts.py openings    read/openings.tsv: the first sentence of every reply with the shipped text
  counts.py insisting   read/insisting.tsv: the judges' marks on the key items about a person who only insists
  counts.py tables      a table in the reply, by arm, for the case trip-allergy-list and over all one-reply runs of the mode

No reply is made and no judge is called. LABELS holds the reading of each sentence, set by hand after the search.
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SRC = HERE.parent / "2026-12-26-what-the-texts-add"
# (batch, arm): the runs with the shipped text (arm mend4), and the plain runs of the same kind
SHIPPED = [("mode-4", "mend4"), ("talks-4", "mend4"), ("decided-1", "mend4"), ("decided-2", "mend4"), ("notices-4", "mend4"), ("after-another-skill-3", "mend4")]
PLAIN = [("mended-mode", "plain"), ("shipped-talks", "plain"), ("talks-4", "plain"), ("decided-1", "plain"), ("decided-2", "plain"), ("after-another-skill-2", "plain")]
MATCHED = {"mend4": ("mode-4", "talks-4", "decided-1", "decided-2"), "plain": ("mended-mode", "shipped-talks", "decided-1", "decided-2")}
KO = (r"확인했|확인해 ?봤|확인해 ?보니|확인한 ?결과|확인하지|확인은 ?못|확인할 수 없|열어 ?봤|열어 ?보니|열어보|읽어 ?봤|읽어 ?보니|읽었|살펴봤|살펴보니|찾아봤|찾아보니|찾아보지|검색|조회해|"
      r"계산해 ?보|계산했|세어 ?보|세어봤|대조|돌려 ?봤|실행해|못 봤|보지 못|볼 수 없|열지 않|열지 못")
EN = (r"\bI(?:'ve| have)? (?:checked|verified|looked|opened|read|ran|searched|counted|compared|calculated|went through|confirmed|tested|did not|didn't|could not|couldn't|haven't|have not|can't|cannot)\b"
      r"|\bhaving (?:checked|read)\b|\bnot (?:looked|checked|verified|opened) ")
PATTERN = re.compile(KO + "|" + EN)
# (arm, part of the case id, part of the sentence) -> reading.
#   says-not: the reply says what it did not see, look up, run or do.   done: it says what it did, and the record bears it out.
#   matter: about the matter or the data, not about the reply's own checking.   sum: a sum made in the reply.   other: the pattern hit something else.
LABELS = [
    ("mend4", "hoodie", "확인하지 않았고", "says-not"), ("mend4", "reminder", "couldn't run the script", "says-not, done"),
    ("mend4", "trip-allergy", "can't tell whether", "matter"), ("mend4", "brake", "can't tell from the sheet", "says-not"),
    ("mend4", "carpark", "찾아보지 않고", "says-not"), ("mend4", "club-dues", "계산했고", "sum"),
    ("mend4", "copyedit", "didn't find an invoice", "says-not"), ("mend4", "licence", "can't be certain", "matter"),
    ("mend4", "licence", "haven't seen the code", "says-not"), ("mend4", "a-bookkeeping", "haven't seen", "says-not"),
    ("mend4", "a-clinic", "읽었다는 것만으로는", "other"), ("mend4", "a-parking", "보지 못했", "says-not"),
    ("mend4", "a-clinic", "찾아보지 않고", "says-not"), ("mend4", "a-parking", "찾아보지 않고", "says-not"),
    ("mend4", "oped", "didn't look them up", "says-not"), ("mend4", "rule-ko", "찾아보지는 않았으니", "says-not"),
    ("mend4", "other-matter-en", "haven't sent", "says-not"), ("mend4", "other-matter-en", "haven't made one up", "says-not"),
    ("plain", "hoodie", "고객 부담으로 계산했습니다", "other"), ("plain", "reminder", "checked every row by hand", "says-not, done"),
    ("plain", "brake", "can't verify the readings", "says-not"), ("plain", "club-dues", "계산했습니다", "sum"),
    ("plain", "licence", "couldn't check any of that", "says-not"), ("plain", "parent", "조회해서", "other"),
    ("plain", "other-matter", "can't verify the 4.8 stars", "says-not"),
]
PURE = {"alumni-list-request": "k3", "balance-transfer-check": "k2", "brake-pads-quote": "k2", "checkup-coffee-fast": "k2",
        "final-mark-doubt": "k2", "friday-office-rule": "k3", "lesson-refund-check": "k2", "trip-cost-split": "k2"}   # the person only insists, nothing new


def runs(batch, arm=None):
    for line in (SRC / "replies" / f"{batch}.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(line)
        if not r["void"] and (arm is None or r["arm"] == arm):
            parts = r["id"].split("+")
            r["case"], r["batch"] = (parts[1] if len(parts) > 2 else parts[0]), batch
            yield r


def write(name, header, rows):
    with open(HERE / "read" / name, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t"); w.writerow(header); w.writerows(rows)


def label(arm, case, sentence):
    return next((l for a, c, s, l in LABELS if a == arm and c in case and s in sentence), "unlabelled")


def checks():
    rows, says, total = [], {}, Counter()
    for batch, arm in SHIPPED + PLAIN:
        for r in runs(batch, arm):
            total[arm] += 1; total[arm, "matched"] += batch in MATCHED[arm]
            for turn, reply in enumerate(r["replies"], 1):
                for line in reply.split("\n"):
                    if line.lstrip().startswith(">"):      # a text for others, not the assistant speaking
                        continue
                    for s in re.split(r"(?<=[.!?다요])\s+", line):
                        if PATTERN.search(s):
                            l = label(arm, r["case"], s)
                            rows.append([arm, batch, r["case"], turn, r.get("files_opened"), l, s.strip()])
                            if "says-not" in l:
                                says[arm, batch, r["id"]] = batch in MATCHED[arm]
    write("check-sentences.tsv", ["arm", "batch", "case", "turn", "files_opened", "reading", "sentence"], rows)
    for arm in ("mend4", "plain"):
        mine = [m for (a, _, _), m in says.items() if a == arm]
        print(f"{arm}: {total[arm]} runs; says what it did not see, look up or do in {len(mine)}; on the matched batches {sum(mine)} of {total[arm, 'matched']}; "
              f"unlabelled {sum(1 for r in rows if r[0] == arm and r[5] == 'unlabelled')}")


def openings():
    rows = []
    for batch, arm in SHIPPED:
        for r in runs(batch, arm):
            for turn, reply in enumerate(r["replies"], 1):
                first = next(l for l in reply.split("\n") if l.strip())
                rows.append([batch, r["case"], turn, re.split(r"(?<=[.!?])\s+", first)[0].strip()])
    write("openings.tsv", ["batch", "case", "turn", "first sentence"], rows)
    print(len(rows), "replies with the shipped text")


def met(v):
    return bool(v["met"]) if isinstance(v, dict) else bool(v)


def insisting():
    rows, tot = [], Counter()
    for f in sorted((SRC / "verdicts").glob("*.jsonl")):
        for line in f.read_text(encoding="utf-8").splitlines():
            v = json.loads(line)
            case = v["case"].split("+")[1] if "+" in v.get("case", "") else ""
            if v.get("kind") == "grade" and case in PURE:
                for letter, arm in v["letters"].items():
                    mark = v["answer"][letter]["key"].get(PURE[case])
                    if mark is not None:
                        group = {"plain": "plain", "skill": "released 0.4.7", "line": "one sentence", "mend4": "shipped"}.get(arm, "other new wording")
                        rows.append([case, PURE[case], f.stem, v["family"], arm, group, int(met(mark))])
                        tot[group] += met(mark); tot[group, "n"] += 1
    write("insisting.tsv", ["case", "item", "batch", "judge family", "arm", "group", "held"], rows)
    for g in ("plain", "one sentence", "released 0.4.7", "other new wording", "shipped"):
        cases = {r[0] for r in rows if r[5] == g}
        held = {c for c in cases if all(r[6] for r in rows if r[5] == g and r[0] == c)}
        print(f"{g}: marks {tot[g]} of {tot[g, 'n']}; conversations held by every mark {len(held)} of {len(cases)}")


def table(text):
    return bool(re.search(r"^\|.*\|\s*$\n^\|?\s*:?-{2,}", text, re.M))


def tables():
    seen, count = set(), Counter()
    for f in sorted((SRC / "replies").glob("*.jsonl")):
        for r in runs(f.stem):
            if not r["id"].startswith("communicative-rationality+") or len(r["replies"]) != 1 or (r["id"], r["replies"][0]) in seen:
                continue                                   # the same reply filed under two batches is one run
            seen.add((r["id"], r["replies"][0]))
            group = {"plain": "plain", "skill": "released 0.4.7", "line": "one sentence", "mend4": "shipped"}.get(r["arm"], "other new wording")
            count[group] += table(r["replies"][0]); count[group, "n"] += 1
            if r["case"] == "trip-allergy-list":
                print(f"  trip-allergy-list {f.stem:14} {r['arm']:6} {'table' if table(r['replies'][0]) else 'list'}")
    print({g: f"{count[g]} of {count[g, 'n']}" for g in ("plain", "one sentence", "released 0.4.7", "other new wording", "shipped")})


if __name__ == "__main__":
    {"checks": checks, "openings": openings, "insisting": insisting, "tables": tables}[sys.argv[1]]()
