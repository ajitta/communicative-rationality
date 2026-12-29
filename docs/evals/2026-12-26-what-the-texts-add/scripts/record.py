"""record.py DEST: the study as a record of the repository. What goes in is the table BATCHES; the code stays as it is.

DEST/cases/<batch>.json      the requests, files and key items
DEST/replies/<batch>.jsonl   one line a run: id, arm, dollars, seconds, the messages and the replies
DEST/verdicts/<batch>.jsonl  one line a reading: kind, case, judge family, letters, answer
DEST/runs.csv                every run
"""
import csv, hashlib, json, sys
from pathlib import Path

HERE = Path(__file__).parent
# batch: (folder of the runs, case files, folder of the readings or None)
BATCHES = {
    "first": ("out", ["cases/*.json"], "out"),
    "first-reading": (None, [], "out", "-3arms"),   # the runs of "first" before the short texts were there
    "first-talks": ("tout", ["talks/*.json"], "tout"),
    "receivers-first": ("work", [], "work-read"),
    "new": ("c2", ["cases2/*.json"], "c2"),
    "new-short4": ("c2s4", [], "c2s4"),
    "new-talks": ("t2", ["talks2/*.json"], "t2"),
    "receivers-new": ("work2", [], "work2-read"),
    "last": ("c3", ["cases3/*.json"], "c3"),
    "last-consent": ("c3b", ["cases3b/*.json"], "c3b"),
    "last-mended": ("c3f", [], "c3f"),
    "last-report-audit": ("raf", [], "raf"),
    "last-mode": ("c2m", [], "c2m"),
    "last-talks": ("t3", ["talks3/*.json"], "t3"),
    "talks-mended": ("t2s5", [], None),
    "review-1": ("od2", [], "od2"),
    "review-2": ("od3", [], "od3"),
    "review-2-mended": ("od4", [], "od4"),
    "beside-1": ("obeside", [], None),
    "beside-final": ("obeside5", [], None),
    "installed": ("inst", [], None),
    "installed-shipped": ("inst2", [], None),
    "notices-1": ("onotice3", [], None),
    "notices-final": ("onotice5", [], None),
    # the texts mended after the check of pull request 48 (arm "mend", shipped)
    "mended": ("mend/m1", ["mend/cases4/claim-ledger.json", "mend/cases4/report-audit.json", "mend/cases4/consent-check.json"], "mend/m1"),
    "mended-mode": ("mend/mm", ["mend/cases4/communicative-rationality.json"], "mend/mm"),
    "mended-talks": ("mend/mt", ["mend/talks4/communicative-rationality.json"], "mend/mt"),
    "mended-talks-not-loaded": ("mend/mt-void", [], None),
    "mended-ledger-2": ("mend/m1b", [], "mend/m1b"),
    "mended-ledger-3": ("mend/m1c", [], "mend/m1c"),
    # the mode's sentence on what somebody else is supposed to have said: mend2, then mend3 (shipped) beside drop (no such sentence)
    "second-development-1": ("mend/d5a", [], None),
    "second-development-2": ("mend/d5b", [], None),
    "second-mode": ("mend/mm2", [], "mend/mm2"),
    "second-mode-2": ("mend/mm3", [], "mend/mm3"),
    "second-mode-3": ("mend/mm4", [], "mend/mm4"),
    "second-talks-old": ("mend/mt2", [], "mend/mt2"),
    "second-talks": ("mend/t5", ["mend/talks5/communicative-rationality.json"], "mend/t5"),
    "shipped-mode": ("mend/mm5", [], "mend/mm5"),
    "shipped-talks": ("mend/t6", ["mend/talks6/communicative-rationality.json"], "mend/t6"),
    "hearsay-1": ("mend/h1", [], "mend/h1"),
    "hearsay-2": ("mend/h2", [], "mend/h2"),
    # the mode's sentence on what a rule or a contract asks for first: mend4 beside mend3
    "decided-1": ("mend/k1", ["mend/decided/communicative-rationality.json"], "mend/k1"),
    "decided-2": ("mend/k2", [], "mend/k2"),
    "after-another-skill-2": ("mend/after2", ["mend/after2.suite.json"], None),
    "after-another-skill-3": ("mend/after4", [], None),
    "mode-4": ("mend/mm6", [], "mend/mm6"),
    "talks-4": ("mend/t7", [], "mend/t7"),
    "notices-4": ("mend/notice4", [], None),
    "notices-second": ("mend/notice2", [], None),
    "notices-shipped": ("mend/notice3", [], None),
    "mended-development-1": ("mend/dev", [], None),
    "mended-development-2": ("mend/dev2", [], None),
    "lookup-1": ("mend/look/r1", ["mend/look/cases/communicative-rationality.json"], "mend/look/r1"),
    "lookup-2": ("mend/look/r2", [], "mend/look/r2"),
    "lookup-shipped-1": ("mend/look/s1", [], "mend/look/s1"),
    "lookup-shipped-2": ("mend/look/s2", [], "mend/look/s2"),
    "lookup-web-1": ("mend/web/r1", [], "mend/web/r1"),
    "lookup-web-2": ("mend/web/q1", [], None),
    "lookup-web-3": ("mend/web/q2", [], None),
    "lookup-web-facts": ("mend/web/f1", ["mend/web/public-facts/communicative-rationality.json"], None),
    "lookup-web-shipped": ("mend/web/s1", [], None),
    "lookup-web-shipped-facts": ("mend/web/s1f", [], None),
    "orders-in-the-text": ("mend/orders", ["mend/orders.suite.json"], None),
    "after-another-skill": ("mend/after", ["mend/after.suite.json"], None),
    "beside-mended": ("mend/beside", [], None),
    "review-mend3": ("mend/review/od", [], "mend/review/od"),
    "review-shipped": ("mend/review4/od", [], "mend/review4/od"),
    "notices-mended": ("mend/notice", [], None),
}


class Copies:
    """In some folders copies of an earlier batch's runs lie beside new ones for the reader. A run counts once, where it was made."""
    def __init__(self):
        self.seen = set()

    def again(self, path):
        h = hashlib.sha256(path.read_bytes()).hexdigest()
        return h in self.seen or self.seen.add(h) or False


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def used(run):
    """What a run looked up on the web, in order: [tool, query or address]."""
    return [[name, given] for turn in run["turns"] for name, given in turn["tools"] if name in ("WebSearch", "WebFetch")]


def opened(run):
    """How often a run opened a file of the person."""
    return sum(name == "Read" for turn in run["turns"] for name, _ in turn["tools"])


def cases_of(path):
    """A case file, or a suite without the paths of its arms on this machine."""
    d = load(path)
    return {k: v for k, v in d.items() if k != "arms"} if isinstance(d, dict) else d


def lines(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")


def main(dest):
    table, copies = [], Copies()
    for batch, (runs, cases, readings, *suffix) in BATCHES.items():
        if runs and not (HERE / runs).is_dir():
            print("no", runs); continue
        rows = []
        for f in sorted((HERE / runs).glob("*.json")) if runs else []:
            r = load(f)
            if copies.again(f):
                continue
            rows.append({"id": r["id"], "arm": r["arm"], "void": r["void"], "cost": round(r["cost"], 3), "seconds": r["seconds"],
                         "messages": r["prompts"], "replies": r["replies"], "files_opened": opened(r), **({"tools": tools} if (tools := used(r)) else {}), **({"files_after": r["files_after"]} if r["files_after"] else {})})
            table.append([batch, r["id"], r["arm"], r["model"], r["effort"], round(r["cost"], 3), r["seconds"], " ".join(str(len(x.split())) for x in r["replies"])])
        if runs:
            lines(dest / "replies" / f"{batch}.jsonl", rows)
        found = {f.stem: cases_of(f) for g in cases for f in sorted(HERE.glob(g))}
        if found:
            (dest / "cases").mkdir(parents=True, exist_ok=True)
            (dest / "cases" / f"{batch}.json").write_text(json.dumps(found, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        if readings:
            read = []
            for kind in ("choose", "grade", "promise", "came"):
                for f in sorted((HERE / readings / (kind + "".join(suffix))).glob("*.json")):
                    d = load(f); case, _, family = f.stem.rsplit(".", 2)
                    read.append({"kind": kind, "case": case, "family": family, **({"letters": d["letters"], "answer": d["answer"]} if "letters" in d else {k: d[k] for k in ("came", "quote", "why")})})
            lines(dest / "verdicts" / f"{batch}.jsonl", read)
        print(batch, len(rows), "runs")
    studies = {name: load(HERE / path) for name, path in (("first", "study.json"), ("mend", "mend/study.json"), ("lookup", "mend/look/study.json"))}
    (dest / "study.json").write_text(json.dumps(studies, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    with (dest / "runs.csv").open("w", newline="", encoding="utf-8") as out:
        w = csv.writer(out, lineterminator="\n"); w.writerow("batch id arm model effort cost_usd seconds words_by_turn".split()); w.writerows(table)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
