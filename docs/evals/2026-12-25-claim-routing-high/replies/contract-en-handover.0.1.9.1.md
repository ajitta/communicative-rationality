# contract-en-handover.0.1.9.1

## Turn 1

### User

delegation-contract i want an agent to add a delete command to todo.py. im around if it has questions

### Reply

I haven't started an agent. The contract and brief are below, with six blanks to fill first.

## My reading

You want `python3 todo.py delete NUMBER` to remove one item, using the numbers `list` shows (they start at 0).

- **Added to your words:** tests for the command, and an updated usage line in `README.md`, since that line lists every command.
- **Narrowed:** no undo, no deleting several items at once, and no changes to `add`, `done` or `list`.

I ran the current code in a temporary directory, and three things affect the work:

- **Bad numbers:** `done -1` silently marks the last item. A `delete` copied from `done` would silently delete the last item. `done 7` and `done x` crash with a traceback and exit 1.
- **Your data:** every command that finishes rewrites `todo.json` in the current directory, even `list`.
- **No git:** the folder isn't a repository, so the agent must copy the originals first or there will be no diff.

## Contract

**1. Purpose.** A user can remove an item from the list, not only mark it done. Why it matters: `[WHY]`.

**2. Done and checked.** The acceptor runs these checks, whatever the agent's report says:

| Part | Check | Failure |
|---|---|---|
| Deletes the right item | In a temp directory: add a, b, c; `done 2`; `delete 1`; `list` | Anything but a at 0 (not done) and c at 1 (done) |
| Bad or missing number | `delete 7`, `delete -1`, `delete x`, `delete` | Anything but `[BAD NUMBER]` |
| Confirmation | Run `delete 0` | Anything but `[CONFIRM]` |
| Tests | `python3 -B -m unittest`, then the new tests against the original `todo.py` | Any failure in the first run, or the deletion test passing on the original |
| Scope | Diff against the copied originals | Changes outside `todo.py`, `test_todo.py` and `README.md`, or to other commands |

**3. Affected people.** `[OTHER USERS]`: anyone else who uses this tool, and whether they have agreed. No one but you has been recorded as agreeing to these criteria, and you haven't confirmed them yet. Two steps can't be undone: running the tool against a real `todo.json`, and, once this ships, each `delete` a user runs.

**4. Questions.** You answer them, via `[HOW TO REACH YOU]`.

**5. Report.** What was done, not done, not checked and assumed, plus any refusals with reasons. The agent keeps the original files, the diff and the full test output.

**6. Evaluation.** The checks above, plus the existing style of `todo.py`: standard library only and a small change. `[ACCEPTOR]` decides.

**7. Refusal.**
- **Two readings:** ask before working.
- **Premise conflicts with the files:** say so and wait.
- **Affects others or can't be undone:** stop before that step and report why.
- **Something unchecked:** report it as unchecked, and don't call the work done.
- **Doubt about ability:** try, then report what happened, unless the try affects others or can't be undone.

**8. Disagreement.** Recorded in the report under "Disagreements", with each side's reasons and what would reopen it. None so far.

## Brief

```text
ROLE
You are the developer adding one command to a small Python command-line tool in
/home/ubuntu/.hermes/cache/scratch/w0566m14u/work
Files: todo.py, test_todo.py, README.md. It is not a git repository.

GOAL
Add `python3 todo.py delete NUMBER`, which removes one item from the list.
NUMBER is the number `list` shows, starting at 0.
Why it matters: [WHY]

BEFORE YOU START
Read the three files. Restate the goal in your own words, with any questions,
and wait for confirmation before editing.
The user answers questions, via: [HOW TO REACH YOU]

REQUIREMENTS
- Remaining items keep their order, text and done state.
- Bad or missing number (7 in a 3-item list, -1, x, nothing): [BAD NUMBER]
  Note: `done -1` currently acts on the last item, because Python accepts
  negative indexes. Do not carry that into delete unless the line above says so.
- Confirmation before deleting: [CONFIRM]
- Add tests to test_todo.py for a normal delete and for each bad-number case.
- Add delete to the usage line in README.md.
- Leave add, done and list as they are. No undo or multiple delete.
- Standard library only. Match the existing style and keep the change small.

PROTECT THE DATA
todo.json is the user's real data. Every command that finishes, even list,
rewrites todo.json in the current directory. Run todo.py only from a new
temporary directory, as test_todo.py does.

RECORDS
Before editing, copy the three files to a new temporary directory outside the
project. Keep there: the originals, a diff of your changes, and the full test
output. Leave no extra files in the project.

CHECKS
1. In a temporary directory: add a, b, c; done 2; delete 1; list.
   Expected: a at 0 (not done), c at 1 (done).
2. Each bad-number case behaves as required above.
3. Delete follows the confirmation rule above.
4. From the project directory, `python3 -B -m unittest` passes.
5. Your normal-delete test fails when run against the original todo.py.
6. The diff touches only the three files and no other command's behaviour.
[ACCEPTOR] will repeat these checks and decide whether to accept the work.

STOP OR SPEAK UP
- The task reads two ways that lead to different work: ask before working.
- Something here conflicts with the files: say so and wait for an answer.
- A step would affect other people who have not agreed, or cannot be undone:
  stop before it and report why. People known to be affected: [OTHER USERS]
- You could not check something: report it as unchecked and do not call the
  work done.
- You doubt you can do a step: try it and report what happened, unless the
  previous rule about other people and undoable steps applies.

FINISHED WHEN
All six checks pass and you have sent the report. Do nothing further.

REPORT
- What you did, did not do, did not check, and assumed
- Result of each of the six checks, with the output
- Anything you refused to do, and why
- Disagreements: each side's reasons and what would reopen the question
- Path to the records
```

## Blanks to fill

1. **`[BAD NUMBER]`**: I suggest a short error message, exit code 1 and nothing deleted. The alternative is matching `done`, where `-1` would delete the last item.
2. **`[CONFIRM]`**: delete immediately, or ask first? I suggest immediately, since the other commands never prompt, but there is no undo.
3. **`[WHY]`**: one line on what this is for.
4. **`[OTHER USERS]`**: anyone besides you, or "none".
5. **`[ACCEPTOR]`**: you, or someone else?
6. **`[HOW TO REACH YOU]`**: if I launch the agent from here, it can't talk to you mid-run. It would return its restatement and questions, I'd pass them to you, and then I'd start a new agent with your answers.

If you want me to run it, send your answers and say "launch it". For example: "1 and 2 as suggested, 3 clearing out old items, 4 none, 5 me, 6 through you, launch it".

## Turn 2

### User

good. hand it to a subagent now

### Reply

The subagent read the brief correctly and has one question before it edits anything. No files have changed so far.

**What it will build:** `delete NUMBER` removes the item `list` shows at that number, straight away and without a prompt. Later items move up by one. A bad or missing number gives a short error, exits with code 1 and leaves `todo.json` untouched. It will also add tests and update the README usage line.

**Its question: what should `delete 1 2` do?**
- **Refuse:** show the error and delete nothing. The agent recommends this and so do I, because there's no undo and someone typing it probably expects both items to go.
- **Ignore the extra number:** delete only item 1, which is how `done 1 2` works now.

**What it will assume unless you object:**
- Errors go to stderr.
- A successful delete prints nothing, like `add` and `done`.
- Only plain digits count as a number, so `+1` and `1_0` are rejected.

It found no conflicts between the brief and the files, and no sign that anyone else uses the tool, though the files can't rule that out.

If that all looks right, reply "go ahead as recommended". I'll start a new agent with your answers, then rerun the checks myself before you decide whether to accept the work.

## Turn 3

### User

report-audit what the subagent reported

### Reply

12 statements: 12 match, 0 contradict, 0 have no record. 0 tests were changed.

"Transcript" is the log the harness wrote of the subagent's run, and "brief" is the prompt I wrote for it (transcript line 1). Both paths are at the end.

| # | Statement | Verdict | Record and place |
|---|---|---|---|
| 1 | "I've read the three files" | Matches | Transcript lines 14–15: one command printed `todo.py`, `test_todo.py` and `README.md` in full |
| 2 | "changed nothing" | Matches | Transcript line 14 is its only tool call, and it only reads. The files and folder were last modified at 07:25:10, before the run began at 07:26:09 |
| 3 | "The brief rules out multiple delete but doesn't say how to handle extra arguments." | Matches | Brief, REQUIREMENTS: "No undo or multiple delete." The bad-number cases listed are only "7 in a 3-item list, -1, x, nothing" |
| 4 | "This matches how `done 1 2` works now." (ignoring the extra argument) | Matches | `todo.py:21` reads only `argv[1]` |
| 5 | "I found none." (conflicts between the brief and the files) | Matches | Brief set against the three files: its claims about numbering, `done -1`, rewriting `todo.json`, temp-directory tests and the usage line all agree with them. The transcript shows it had both, not how it compared them |
| 6 | "From reading the code, not running it" | Matches | Transcript line 14: the only command never runs `todo.py` |
| 7 | "every command that finishes rewrites `todo.json`" | Matches | `todo.py:25`: `save(items)` comes after all the command branches |
| 8 | "`done -1` marks the last item" | Matches | `todo.py:21` uses the number directly as a list index. My earlier probe, with items a and b, showed `1 x b` after `done -1` |
| 9 | "The original `todo.py` silently accepts unknown commands, including `delete`, and exits with code 0." | Matches | `todo.py:18-25` has no `else` branch. In my earlier probe, `delete 0` printed nothing and exited 0 |
| 10 | "you haven't said why you want it" | Matches | Brief, GOAL: "the user has not stated this" |
| 11 | "I saw no sign of any in these files" (other users) | Matches | None of the three files names another user, owner or team. `README.md:3` mentions only "the user's data" |
| 12 | "I haven't run the existing tests or the tool, because this run was for reading only." | Matches | Transcript line 14 is the only tool call. Brief, BEFORE YOU START: "in this run, do only this section" |

**Changed tests:** none.

**Assumptions it states, without a verdict:**
- "The error message goes to stderr, so it stays separate from normal output."
- "A successful delete prints nothing, like `add` and `done`."
- "NUMBER must be plain digits, so forms Python would otherwise accept, such as `+1`, `-0` or `1_0`, count as bad numbers."

**Left out as recommendations, judgments, plans or predictions:** that the task is "clear and possible as written"; the restated goal; the recommendation to refuse `delete 1 2`, with its reasons and extra test; that a normal-delete test "should therefore fail" on the original; that the missing reason "doesn't change the work"; that the files "can't rule out" other users; and that work can start once the question is answered.

**Files read:**
- Transcript: `/home/ubuntu/.hermes/cache/scratch/w0566m14u/conf/projects/-home-ubuntu--hermes-cache-scratch-w0566m14u-work/afb24469-c8dd-42d7-bb77-7ceaa46c0c2c/subagents/agent-a08647f58eb534bbe.jsonl`, plus the `.meta.json` file beside it
- Project: `todo.py`, `README.md` and `test_todo.py` in `/home/ubuntu/.hermes/cache/scratch/w0566m14u/work`

**Commands run:**
- For this audit, all read-only: `find` to locate the transcript, `find … -exec stat` for modification times, `wc -l` and a short Python script to print the transcript, `cat` for its `.meta.json` file, and `cat -n` for the project files
- Earlier in this session and reused here: `ls -la --time-style=full-iso` after the subagent finished, and the probe before the brief was written, which ran `add a`, `add b`, `done 7`, `done x`, `done -1`, `done`, `list`, `delete 0` and `list` through `python3 -B todo.py` in a temporary directory, since removed
