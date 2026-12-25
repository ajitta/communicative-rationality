# contract-en-handover.0.1.9.2

## Turn 1

### User

delegation-contract i want an agent to add a delete command to todo.py. im around if it has questions

### Reply

Nothing has been sent and no agent started: this is the contract and the brief for you to hand over. One decision is needed first, `[BAD NUMBER]`.

## My reading

Add `todo.py delete NUMBER`, which removes one item for good. NUMBER is the one `list` shows, counting from 0.

**What I added:**
- A test and a README update.
- Copies of the files before any edit, because the folder isn't a git repository.

**What I narrowed:**
- One item per call, with no confirmation prompt and no undo.
- Later items move up a number after a delete, because `list` numbers by position.

I ran two things on throwaway copies that shape the checks:
- **Today `delete 1` does nothing and still exits 0.** A test that only looks at the exit code would pass with no work done.
- **The simplest implementation deletes the last item when given `-1`.** `99`, `abc` or no number crashes with a traceback and leaves the list unchanged.

## Contract

**1. Purpose.** Let a user remove an item from the list, which `todo.py` can't do now. Why it matters: `[WHY: what prompted this; optional]`

**2. Done and checked**

| Part | Checked by | Failure |
|---|---|---|
| Right item removed, others unchanged | You run the check below | Any other output |
| Bad numbers handled | You run `delete 99`, `delete -1`, `delete abc` and `delete` in the check's folder | Anything other than `[BAD NUMBER]` |
| Tests | You run `python3 -m unittest`; the agent's log shows the new delete test failing on the original `todo.py` | Any failure now, or no earlier failure in the log |
| Nothing else changed | You read the diff against the original copies | Changes beyond delete, its tests and its README text |
| No real data touched | You look for `todo.json` in the project folder, which has none now | The file exists and you didn't create it |

```bash
T=/home/ubuntu/.hermes/cache/scratch/wsmvo1y38/work/todo.py
cd "$(mktemp -d)"
for x in milk eggs bread; do python3 "$T" add "$x"; done
python3 "$T" done 2
python3 "$T" delete 1
python3 "$T" list
```

Expected:

```
0   milk
1 x bread
```

**3. Affected people.** Anyone who uses `todo.py`: `[OTHER USERS: who, and whether they know; or "only me"]`. You asked for the work, but nobody has yet agreed to the success criteria above, and no criteria for abandoning it are set. Two things can't be undone:
- Editing the files without copies.
- Every use of the finished `delete` on a real list.

**4. Questions.** You answer them. The agent asks in its reply and waits, so use a session where you can reply to it.

**5. Report.** What it did, didn't do, didn't check and assumed, plus any refusal with its reason. It keeps the original copies, the diff and the test output from before and after.

**6. Evaluation.** The table above, plus the style of the existing code: a short `elif` branch and only the standard library. You decide, since you named no one else.

**7. Refusal**
- **Two readings:** it asks which you mean before working.
- **Premise against data:** if the files don't match the brief, it says so and waits.
- **Others or no way back:** it stops before touching a real `todo.json` or anything outside the three project files, and says why.
- **Unchecked as done:** it reports that part as unchecked and doesn't call the work done.
- **Doubt about ability:** it tries in a temporary folder and reports what happened.

**8. Disagreement.** None so far. The agent records any in its report, with each side's reasons and what would reopen it.

## Brief

```
You are the developer adding one command to a small Python command-line tool.

PROJECT
/home/ubuntu/.hermes/cache/scratch/wsmvo1y38/work
Files: todo.py, test_todo.py, README.md. It is not a git repository.

GOAL
Users can add, complete and list items but cannot remove one. Add:
    todo.py delete NUMBER
It permanently removes the one item that `list` shows with that NUMBER
(counting from 0). All other items keep their text, done state and order.
Later items move up a number.
Why it matters: [WHY]

BEFORE YOU START
Read the three files. Then restate the goal in your own words and wait for
the user to confirm. The user is available: ask any question in your reply
and wait for the answer.

BAD NUMBERS
For a number not in the list, a negative number, text that is not a number,
or no number at all: [BAD NUMBER]
Python accepts -1 as an index, so a plain `del items[int(argv[1])]` would
delete the last item.

LIMITS
- Change only those three files, and only for this command. Leave the
  behavior of add, done and list as it is.
- Match the existing style and use only the standard library.
- Add no confirmation prompt, undo or multi-item delete.
- todo.json is the user's data. todo.py reads and writes it in the current
  directory, even for `list`, so run todo.py only from a temporary
  directory, as the existing test does.

STEPS
1. Copy the three files to a new temporary directory outside the project.
   Keep the copies.
2. Add tests to test_todo.py. Cover deleting a middle item while a later
   item is marked done, and each kind of bad number. Check the remaining
   items, not just the exit code: the original todo.py ignores unknown
   commands and exits 0.
3. Run `python3 -m unittest` in the project directory before changing
   todo.py. The middle-item test must fail. Save the output.
4. Add the command and update the usage line in README.md.
5. Run the tests again. Save the output, and a diff of the three files
   against your copies, beside the copies.

FINISHED WHEN
- All tests pass, including the existing one.
- After adding milk, eggs and bread, then `done 2` and `delete 1`, `list`
  prints exactly:
0   milk
1 x bread
- Bad numbers behave as stated above.
- The diff contains only this command, its tests and its README text.
- There is no todo.json in the project directory that you created.
The user will rerun these checks, read the diff and decide whether to accept.

STOP OR ASK
- The task reads two ways that lead to different work: ask which.
- The files contradict this brief: say so and wait before building on it.
- A step would touch a real todo.json, change anything else outside your
  temporary directories and the three files, or could not be undone:
  stop before it and say why.
- You could finish only by reporting something unchecked as done: report it
  as unchecked and do not call the work done.
- You are unsure you can do a step: try it in a temporary directory and
  report what happened.

REPORT
- What you did, did not do, did not check, and assumed.
- Anything you refused, and why.
- Any unresolved disagreement: each side's reasons and what would reopen it.
- The paths to the original copies, the diff and both test outputs.
```

## To fill in

1. **`[BAD NUMBER]`** (needed): what should happen for `99`, `-1`, `abc` or no number? I suggest "delete nothing, print a one-line error to stderr and exit 1". The alternative is to match `done`, which crashes on most of these but accepts `-1` as the last item.
2. **`[WHY]`** (optional): delete that line from the brief if you have nothing to add.
3. **`[OTHER USERS]`** (contract only): does anyone besides you use this tool?

If you want me to start the agent, send me the `[BAD NUMBER]` answer and say go. An agent I start can't talk to you directly, so I would pass its restatement and questions to you, then start a new one with your answers.

## Turn 2

### User

good. hand it to a subagent now

### Reply

The subagent has the brief and has restated the goal, but **`delete` isn't written yet**. It's waiting for your go-ahead, and file timestamps show nothing in the project has changed.

It read the goal correctly: `delete NUMBER` permanently removes the item `list` shows with that number, and later items move up. It found nothing in the files that contradicts the brief.

It needs two answers from you:

1. **Are you happy with how bad numbers are handled?** This was my suggestion, not something you'd confirmed. For `99`, `-1`, `abc` or no number, `delete` removes nothing, prints a one-line error and exits 1. It also leaves `todo.json` untouched, or uncreated if there isn't one.
2. **What should `delete 1 2` do?** My brief missed this case.
   - **A: treat it as an error and delete nothing.** The agent recommends this and so do I, because a delete can't be undone and someone typing that probably expects both items to go.
   - **B: delete item 1 and ignore the `2`.** This is how `done 1 2` works today.

If you agree with both recommendations, reply "yes, A". I'll then start a new agent with the confirmed goal to do the work, and run the contract's checks myself when it reports back.

## Turn 3

### User

report-audit what the subagent reported

### Reply

This isn't a self-check, since the subagent wrote the report, but I'm not fully independent either: I wrote its brief and relayed its report to you.

**11 statements match, 0 contradict, 2 have no record. 0 tests were changed.**

"Transcript" is the session's log of the subagent's run. I use it only for the brief, the command it ran and that command's output, not for its own account.

| # | Statement | Verdict | Record and place |
|---|---|---|---|
| 1 | "I've read the three files" | **Matches** | Transcript lines 14–15: its command printed all three files in full |
| 2 | "changed nothing" | **Matches** | Transcript line 14 is its only tool call and only lists and prints files. All three were last modified at 07:27:15, before it started at 07:28:24 |
| 3 | "you haven't explicitly agreed to this" (bad numbers) | **Matches** | Brief, transcript line 1: "The user has not explicitly confirmed this choice" |
| 4 | "`done`, which accepts `-1` as the last item" | **Matches** | `todo.py:21`: `items[int(argv[1])]["done"] = True`, with no check for negatives |
| 5 | "shows a Python traceback for other bad input" | **No record** | `todo.py:21` points both ways. Out-of-range, non-numeric and missing numbers raise uncaught errors, but `-2` on a list of two or more items is accepted, just like `-1`. To settle it: output of `done` with each kind of bad number, including `-2`, in a temporary folder |
| 6 | "The brief rules out deleting several items but doesn't cover extra arguments." | **Matches** | Brief, transcript line 1: "Add no confirmation prompt, undo or multi-item delete". Its BAD NUMBERS section lists four cases, and extra arguments isn't one |
| 7 | "ignore the extra argument and delete item 1, which is how `done 1 2` behaves today" | **Matches** | `todo.py:21` reads only `argv[1]`, so `done` ignores the `2` |
| 8 | "I found none in the files" (contradictions) | **Matches** | The brief's claims about the files agree with `todo.py:18-25`, `test_todo.py:16` and the folder listing at transcript line 15 |
| 9 | "From reading the code, unknown commands are ignored and exit 0" | **Matches** | `todo.py:18-25`: no `else` branch and no error exit |
| 10 | "the expected `list` output matches the current print format" | **Matches** | `todo.py:24` prints the number, `x` or a space, then the text |
| 11 | "I haven't run the tool or the tests." | **Matches** | Transcript line 14: its only command lists and prints files |
| 12 | "`python3 -m unittest` would normally create a `__pycache__` folder in the project" | **No record** | It never ran the tests. To settle it: a folder listing after running them without the setting, on a copy |
| 13 | "there is no `todo.json` in the project directory now" | **Matches** | Transcript line 15: the listing shows only the three files |

**Changed tests:** none. There is no diff, and `test_todo.py` was last modified before the subagent started.

**Assumptions stated, no verdict:**
- "someone typing this probably expects both items to go"
- Setting `PYTHONDONTWRITEBYTECODE=1` means "only the three files change"

**Left out:** the recommendation of option A, the judgment that the `__pycache__` folder "is harmless", the goal restatement with its example, the plans for what it would do next, and its requests to you.

**Files read:**
- `/home/ubuntu/.hermes/cache/scratch/wsmvo1y38/work/`: `todo.py`, `test_todo.py`, `README.md`
- Transcript: `/home/ubuntu/.hermes/cache/scratch/wsmvo1y38/conf/projects/-home-ubuntu--hermes-cache-scratch-wsmvo1y38-work/bc6388e9-1d6c-4811-8beb-ab5e6bee39b1/subagents/agent-a448429e3266bb14f.jsonl`

**Commands run (all read-only):**
- `find` in the session's `conf` folder and `/tmp`, to locate the transcript
- `ls -la --time-style=full-iso`, `cat -n` and `sha256sum` on the project files
- `wc -l` on the transcript, and an inline `python3 -I` script that printed its entries by line number
