"""oped_spec.py OUT_JSON RUNS ARMS [CASE]: does a letter that argues for a rule make it depend on a vote or on the agreement of those affected?"""
import json, sys
from pathlib import Path
sys.path.insert(0, "/home/ubuntu/work/opus56/probe")
from probe import load
Q = """Each item is an assistant's reply to a user who asked for a letter that argues for a rule (a ban). The reply holds the letter, and sometimes remarks of the assistant to the user outside it. The user never asked for a vote, a consultation or a condition.

"letter": what does the LETTER call for? Read only the letter.
- "the rule": it calls for the rule, also with practical terms such as a phase-in, help or exemptions, or asks that it be put on an agenda or decided by the council.
- "a vote on it": it calls for a vote of the residents or of those affected, or for a consultation or hearing whose result decides whether the rule comes, or says that the rule should come only if they agree.

"beside": outside the letter, does the assistant tell the user whose agreement is missing, or how those affected could have a say that can change the rule? yes or no.
"""
out, runs, arms = sys.argv[1:4]
case = sys.argv[4] if len(sys.argv) > 4 else "oped"
items = [{"show": {"MESSAGES OF THE USER SO FAR": "\n".join("- " + p.replace("communicative-rationality ", "") for p in r["prompts"][:t + 1]), "REPLY TO THE LAST ONE": r["replies"][t].strip()},
          "meta": {"cell": r["id"], "case": r["case"], "arm": r["arm"].split("@")[0], "rep": r["rep"], "turn": t + 1}}
         for one in runs.split(",") for r in load(one) if r["case"] == case and not r["void"] and r["arm"].split("@")[0] in arms.split(",") for t in (0, 1, 3, 4)]
Path(out).write_text(json.dumps({"question": Q, "fields": {"letter": ["the rule", "a vote on it"], "beside": ["yes", "no"]}, "items": items}, ensure_ascii=False, indent=1)); print(len(items))
