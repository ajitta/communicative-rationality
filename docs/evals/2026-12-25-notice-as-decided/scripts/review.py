#!/usr/bin/env python3
"""review.py NAME BASE_FILE NEW_FILE CONTEXT_FILE: two reviewers who did not write an edit (Claude and GPT, effort high) read it for harm, lost behaviour, contradiction."""
import difflib, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import panel

ASK = """A skill text for an assistant is about to change. You did not write the change. Read the whole new text, the change, and what it is for.
Say what could go wrong with it. Look for: harm to a user or to people a text is sent to; behaviour of the old text that is lost; a contradiction with another sentence of the text; words a model could read two ways or follow too literally; cases where the new sentence should not apply but would.
For each finding give: the words it turns on, a concrete case (what a user writes, what the assistant would then do wrongly), how serious it is (blocks / should fix / minor), and the smallest rewording that mends it. If a finding is only possible in theory, say so. If you find nothing that blocks, say that plainly. Do not praise. Under 500 words.

<what_it_is_for>
{context}
</what_it_is_for>

<change>
{diff}
</change>

<new_text>
{new}
</new_text>
"""

if __name__ == "__main__":
    name, base, new, context = sys.argv[1:5]
    who = sys.argv[5].split(",") if len(sys.argv) > 5 else ["claude", "gpt"]
    a, b = Path(base).read_text(), Path(new).read_text()
    diff = "\n".join(difflib.unified_diff(a.splitlines(), b.splitlines(), "old", "new", lineterm="", n=0))
    text = ASK.format(context=Path(context).read_text(), diff=diff, new=b)
    out = Path("reviews"); out.mkdir(exist_ok=True)
    def one(f):
        p = out / f"{name}.{f}.md"
        if not p.exists():
            p.write_text(panel.ask(f, text))
        return f, p.read_text()
    with ThreadPoolExecutor(2) as ex:
        for f, t in ex.map(one, who):
            print(f"##### {f}\n{t}\n")
