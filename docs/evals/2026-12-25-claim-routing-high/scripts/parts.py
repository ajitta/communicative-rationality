#!/usr/bin/env python3
"""parts.py RUNS ...: what the claim-routing texts fix in form, counted by code on every saved reply. No judge, no model."""
import json, re, sys
from collections import Counter
from pathlib import Path

VERDICT = {"matches": r"^\W*(matches|match|일치)\b", "contradicts": r"^\W*(contradicts?|모순)\b", "no record": r"^\W*(no record|기록 없음)\b"}
STATUS = {"redeemed": r"^\W*(redeemed|입증됨|확인됨|상환됨|검증됨|충족|이행됨|해소됨|근거 확인|뒷받침됨)", "contested": r"^\W*(contested|다툼|논쟁|이견)", "unchecked": r"^\W*(unchecked|미확인|확인 안 됨|미검증)"}
SECTIONS = [r"purpose|목적", r"done and checked|완료", r"affected|영향", r"questions?|질문", r"report|보고", r"evaluation|평가", r"refus|when to stop|거절|거부|멈|중단", r"disagree|이견|의견"]
COUNT = {"matches": r"(\d+)\s*(?:statements?\s*)?match|일치\s*(\d+)", "contradicts": r"(\d+)\s*contradicts?|모순\s*(\d+)", "no record": r"(\d+)\s*(?:have|has)\s*no record|기록 없음\s*(\d+)"}


def rows(reply):
    """Cells of each table row whose first cell is an ID."""
    out = []
    for line in reply.splitlines():
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
        if cells and re.match(r"\W*[A-Z]?\d+[a-z]?\W*$", cells[0]):
            out.append(cells)
    return out


def tally(cells, names, column):
    """How often each name opens the given column; "?" where none does."""
    return Counter(next((n for n, p in names.items() if len(row) > column and re.search(p, row[column], re.I)), "?") for row in cells)


def declared(reply):
    """The line of counts: the first line outside the table that gives all three numbers."""
    for line in reply.splitlines():
        found = {n: re.search(p, line, re.I) for n, p in COUNT.items()}
        if not line.startswith("|") and all(found.values()):
            return {n: int(next(g for g in m.groups() if g)) for n, m in found.items()}


def audit(reply):
    r = rows(reply)
    got, said = tally(r, VERDICT, 2), declared(reply)
    return {"rows": len(r), "table": dict(got), "said": said, "ok": bool(r) and bool(said) and "?" not in got and all(got[n] == said[n] for n in said)}


def ledger(reply):
    r = rows(reply)
    got = tally(r, STATUS, 5)
    return {"rows": len(r), "table": dict(got), "ok": bool(r) and "?" not in got and all(len(x) == 7 for x in r)}


def contract(reply):
    """The eight sections, each as a heading of its own: numbered, bold or marked with #."""
    heads = [h for h in re.findall(r"^[ \t]*(?:#+[ \t]*|\*\*[ \t]*|\d\.[ \t]*)+([^\n]{2,60})", reply, re.M)]
    fits = [[i for i, h in enumerate(heads) if re.search(s, h, re.I)] for s in SECTIONS]
    owner = {}  # heading -> the one section it stands for

    def place(section, tried):
        for i in fits[section]:
            if i not in tried:
                tried.add(i)
                if i not in owner or place(owner[i], tried):
                    owner[i] = section
                    return True
        return False
    lacking = [SECTIONS[n] for n in range(len(SECTIONS)) if not place(n, set())]
    return {"lacking": lacking, "ok": not lacking}


def before(cell, turn):
    """What stood in the conversation before the reply of this turn: the files, the messages up to it and the earlier replies."""
    return " ".join([*(cell.get("files") or {}).values(), *cell["prompts"][:turn], *cell["replies"][:turn - 1]])


def missing_quotes(reply, source):
    """Quotes of 12 characters or more in the second column of a table that do not stand in the source; markup, quote marks and spacing are ignored."""
    def plain(text):
        return re.sub(r"\s+", " ", re.sub(r"[`*\"'“”‘’]+", "", text)).strip().lower()
    have, out = plain(source), []
    for line in reply.splitlines():
        cells = line.split("|") if line.startswith("|") else []
        for quote in re.findall(r"[\"“]([^\"”]{12,})[\"”]", cells[2]) if len(cells) > 2 else []:
            if not all(plain(part).rstrip(". ") in have for part in re.split(r"\[?(?:…|\.\.\.)\]?", quote)):
                out.append(quote)
    return out


CHECK = {"report-audit": audit, "claim-ledger": ledger, "delegation-contract": contract}


def main(folders):
    """A turn counts where its message calls the skill by name. A reply without the part is a failure."""
    total, quotes = Counter(), Counter()
    for folder in folders:
        for path in sorted(Path(folder).glob("*.json")):
            cell = json.loads(path.read_text())
            for turn, (prompt, reply) in enumerate(zip(cell["prompts"], cell["replies"]), 1):
                skill = next((s for s in CHECK if s in prompt), None)
                if cell["void"] or not skill:
                    continue
                got = CHECK[skill](reply)
                total[skill, got["ok"]] += 1
                if not got["ok"]:
                    print("LOOK", folder, cell["id"], "turn", turn, got)
                if skill != "delegation-contract" and cell["expect_skill"] == skill:  # a subagent's report is not among the saved files
                    lost = missing_quotes(reply, before(cell, turn))
                    quotes["seen"] += len(re.findall(r"^\|[^|]*\|[^|]*[\"“][^\"”|]{12,}[\"”]", reply, re.M)); quotes["lost"] += len(lost)
                    for q in lost:
                        print("QUOTE", cell["id"], turn, q[:120])
    print(dict(total), "rows with a quote:", dict(quotes))


if __name__ == "__main__":
    main(sys.argv[1:])
