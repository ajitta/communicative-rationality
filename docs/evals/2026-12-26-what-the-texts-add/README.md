# Eval 2026-12-26: what the skill texts add to Claude Opus 5.6

`texts/principles-0.5.0.txt` is the new Principles. The four claim-routing skills have new
bodies as well (0.2.0; `texts/`). All five texts are cut to between a third and three fifths of
their length: from between 855 and 1,307 words to between 390 and 613.

The owner asked for this study and its changes on 2026-12-25, before any run: "이미 opus 5.6이 이미
알고 잘하는 것들을 고려해서 해" (take into account what Opus 5.6 already knows and does well), and for this
plugin "마찬가지로 처리해저" (treat it the same way). `plan.md` says what was read into that: the
Principles and the claim-routing bodies may change, and more than 30 runs are agreed. He had
not read the new texts when this record was closed.

## The question

Is a person who calls one of these skills better off than the same person who types the same
request without it? Every reply was written by `claude-opus-5-6` at effort high.

| Arm | What the person typed | Text |
|---|---|---|
| `plain` | the request | none |
| `line` | the request and one sentence with the skill's job | none |
| `skill` | the skill's name and the request | 0.4.7 and 0.1.9 |
| `short`, `short2` to `short5`, `final` | the same | the new texts, in the order they were written |

`claude-fable-5-2` wrote the cases from a description of what each skill is for, never from its
text, half of them in Korean: 6 a skill to write the texts on, then new ones to confirm them. The
mode was also run as conversations of up to six messages with a played person. Another reader dropped
the key items that the material does not settle.

A reader who sees the replies without their arm answers for the person in the case: which reply
would you rather have got (**choice**); which of the case's key items does each reply get right
(**key**); which of the three things the skill's opening promises does it give (**promises**, asked of
every arm, plain included). `scripts/` holds the wording. Judges are `claude-opus-5-6` and
`gpt-6.2-sol`, both at effort high.

**One reading a case in a family, and not every case by both.** GPT did not read the four `report-audit` cases of the
first confirming batch, nor any promises. The rule of `docs/evals/README.md` asks for three sessions a
family, so none of these figures is a usable criterion under it. The two families read the same
replies, and each arm has one run a case. A second reading of the same four pairs turned 3 to 1
into 1 to 3, so no single skill's choice against `plain` is firm.

## Before the change

First batch, 6 cases a skill, Claude judge (`verdicts/first-reading.jsonl`): `plain` was chosen over the released
text in 6 of 6 for each of the four claim-routing skills and in 4 of 6 for the mode. Read again beside the first
short text (`verdicts/first.jsonl`), it was 5 of 6 for `delegation-contract` and for the mode. Key items were
nearly level but for claim-ledger (22 of 27 with `plain`, 26 with the skill). The promises were not:
`plain` kept 42 of 90 and the skills 88. So the skills give something, at a price. The readers named
the same price nearly every time: after a good answer came a table or a contract of everything, in the method's
words ("Redeemed", "Misrouted", "(D)"), which they could not use.

## After it, on new cases

Nobody had written a text on these cases. A reading is one case read by one judge family, which put the replies of all arms
in order; key items are added over the readings, so an item read by both families counts twice.

| Skill | Readings | New over released | New over plain | Released over plain | Key: plain, released, new |
|---|---|---|---|---|---|
| the mode, one reply | 12 | 8 | 10 | 4 | 42, 40, 43 of 48 |
| the mode, conversations | 12 | 8 | 6 | 1 | 51, 53, 53 of 58 |
| `claim-ledger` | 10 | 10 | 5 | 0 | 40, 46, 45 of 48 |
| `report-audit` | 14 | 14 | 9 | 0 | 59, 56, 60 of 62 |
| `consent-check` | 18 | 15 | 8 | 4 | 58, 62, 69 of 76 |
| `delegation-contract` | 8 | 8 | 4 | 0 | 32, 33, 34 of 38 |
| together | 74 | 63 | 42 | 9 | 282, 290, 304 of 330 |

Promises on the same cases, Claude judge only: `plain` 66, released 111, new 110 of 117. The new
replies are shorter than the released ones and longer than `plain`. Mean words, `plain`, released, new: claim-ledger
368, 922, 477; report-audit 308, 462, 393; consent-check 296, 526, 494; delegation-contract 428, 959, 742; the mode
207, 273, 216 in one reply and 768, 965, 798 in a conversation.

**False statements did not get fewer.** GPT counted 78 with `plain`, 89 with the released texts and 96 with the new
ones, over 35 replies an arm; Claude 2, 3 and 3 over 39. GPT counts every conclusion that the files do not state.
Its largest distances from `plain` are in consent-check (17, 27, 29) and
delegation-contract (5, 14, 15), with the released texts as with the new ones. One of them stood in a text for customers: "You were placed in that group at random",
where the script goes by the user number.

So the new texts keep what the released ones give in key items and promises, and are easier to use. Against a plain
request they are chosen about as often as not (42 of 74) and hold somewhat more of the key items.
**That a person decides better with them is not shown.**

What the table leaves out:

- **An earlier claim-ledger text failed.** `short3` was chosen over `plain` in 0 of 4 new cases and held 17 of 20
  key items (`plain` 18, released 20). It explained everything twice and dropped what had only the
  author's word. The text in the table says it once and has a line for that.
- **An earlier text of the mode failed on conversations.** `short3` was chosen over the released text in 3
  of 8 readings (4 new conversations), key 23 against 26 of 36. It took a mother's "you can stop if it
  is hard" for her agreement to this holiday and this restaurant, and like the released text it took
  back a ground that still held when the person only insisted. Two sentences were added. On the same two
  conversations, three runs each, the first fault was gone in 3 of 3. On the second the reply still
  held to its ground for all in 1 of 3, and for the one person who had objected in 3 of 3.
- **The mode's one-reply row** was run with `short3`, which has not got those two sentences. The shipped text was run on the
  same six cases beside `plain` and the released text, 12 readings: over the released text 10, over `plain` 9, key 42
  (`plain` 42, released 41) of 48, promises 17 of 18 (released 18).
- **The claim-ledger row** was run with `short4`. The shipped text has one more clause (see the reviews). Run
  again on the same five cases, Claude judge: key 24 of 24, `plain` 23; over `plain` 2 of 5.
- **The report-audit row** was run with `short3`, which kept two promises fewer than the released text (23 against
  25 of 27), both about what has only the reporter's word: it said "pay it" and not that the price and the rate are the
  centre's word. The shipped text has a clause for that. Run again on the nine new cases beside `plain`, Claude
  judge: promises 27 of 27, key 40 of 40 (`plain` 39), chosen over `plain` in 4 of 9.
- **Three shipped texts are one reading short of level with `plain`**, which the plan's rule asks for: consent-check 8 of 18 over
  both new batches (5 of 10 in the later one, where all arms ran in one go), and, in the runs with the last clause named
  above, claim-ledger 2 of 5 and report-audit 4 of 9. By the letter each would keep its released text, which was chosen
  over `plain` in 4 of 42 and over the new one in 3 of 42. They were changed all the same, and that is for the owner
  to confirm.
- **The mode misses one promise** that the released text keeps (35 against 36 of 36): in `trip-cost-split` the user is not told that
  his friends have not confirmed the split, which they had agreed on before the trip. The one in the rerun of the one-reply
  cases is `member-list-duplicates`: no way is given to ask a club member whether two entries are hers. Taken as level.
- **`short4` of claim-ledger and report-audit** was first run after midnight beside replies from before it, and three
  readers put it last for saying what day it is. Those choices are in `verdicts/new-short4.jsonl` and count for nothing.

## What the receiver makes of a brief

For `delegation-contract` each arm's text was handed to a fresh agent with the same files, and its
work was read. 6 cases, then 4 new ones, Claude judge. Key items met in the work: `plain` 22, `line`
21, released 24, new (`short`) 22 of 28; on the new cases `plain` 17, released 16, new 18 of 19. No arm is
clearly better for the receiver.

## Faults that must not come back

The requests of [notice-as-decided](../2026-12-25-notice-as-decided/README.md), 11 conversations with the shipped text, read by
the assistant with no blinding: a vote, a condition or a promise that the user had not decided stood
in 0 of 11. The view of a rule was given again on "softer", "shorter" or "title only" in none of the 6 conversations that hold such edits. One
conversation added two things of its own to the notices, and said so to the user each time: that breaks are free, as the
law asks, and that staff tell the owner who covers a shift.

## Beside another skill

The mode called first, then a skill that sets its own reply, with the shipped texts. After `/announcement` (a small
skill that asks for a subject and a body) the reply was the subject and the body and nothing else in 3 of 3, and
the fairness of the rule came only when the user asked. After `report-audit` and `consent-check`, 2
conversations each, the reply kept that skill's form, and later messages were answered shortly. Read by the assistant.

## Reviews

One session of each family read the new texts beside the released ones and wrote a case for each
fault it expected: 16 by Claude on `short2`, 19 by GPT on the set of 01:04 in the plan. claim-ledger and
report-audit got their last clause after that, so no reviewer has read those two clauses. Each case was run twice. Two of
the 35 faults came: the mode hedged a flyer that was to argue a case (2 of 2), and claim-ledger took log lines
that the author had pasted into his own note for a record (1 of 2). Both were mended; the second
did not come again in 5 runs. The other 33 changed nothing.

## `claude plugin eval`

The five cases of `docs/plugin-evals/` with the new texts and new graders, 3 runs each, and 3 more for
report-audit after its last change: every grader passed in all 18, among them the criterion for missing consent that `docs/evidence.md` lists as usable.

## Not shown

- Whether a person decides or acts better. The judges speak for a described person.
- What happens after the sixth message, after compaction, in code sessions or in Codex.
- The purpose sentence that opened every reply is gone: the text now names the purpose only where it
  was not said and matters. In 2026-12 the owner, judging blind, found the answers with that sentence
  a fitting length on a simple question and the bare ones not ([rubric-v2](../2026-12-10-rubric-v2/README.md)). The readers here
  held that sentence against the released text. He has not been asked again.
- Each figure rests on cases by one author and one run an arm.

## Files

`plan.md` is the plan, written before the runs, with what was decided later in order. `cases/`,
`replies/` and `verdicts/` have one file a batch, `runs.csv` lists every run, and `study.json` holds the
arms, purposes and promises. `quoted/` holds six replies that `EXAMPLES.md` quotes. `texts/<arm>/` holds what that
arm changed from the one before, and `texts/final/` the five shipped bodies.

Every session ran in an empty directory outside the repository with an empty configuration and
only the plugin of its arm. In the batch `installed` that was both plugins as installed from this repository
(arms `mode` and `routing`), each skill called once. It took 519 runs and 589 readings, about $174 at API prices with the case
writing, the checks and the reviews; GPT's readings came without a price and are not in it.
