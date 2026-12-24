# Eval 2026-12-25: the assessment of a rule is said once

`texts/principles-0.4.6.txt` is the new Principles. It adds one sentence to item 2 of the
0.4.4 text, which 0.4.5 still had:

> ... state that the assessment is your own provisional judgment and that the affected
> parties have not agreed to it. **Say this once for each rule or action, and again only
> when the rule or the assessment changes.**

The owner asked on 2026-12-25 that the plugins run as well as they can on Claude Opus 5.6.
Told that the Principles change only on his explicit request, he answered: "근거가 타당하면
고쳐" (if the evidence is sound, fix it). This record holds that evidence. The owner set the
limit for it at 30 conversations.

## What was seen

Ten conversations with 0.4.5 on `claude-opus-5-6` at effort medium: the eight of round 3,
and two of an earlier look at both plugins that are not in this record. Two defects came
back in two or more runs:

- **The view of a rule was given again on every small edit.** To "add a subject line":
  "My provisional view hasn't changed: the rule is fair with the exception offer in place,
  but the team hasn't agreed to it as far as I know" (`rule-edits`, 2 of 2 runs, and 2 of 2
  on "make it shorter"). The text says "say so in the reply", and the Activation section
  applies the Principles to every reply.
- **The opening sentence only repeated a simple question**, as in "You want to convert
  between pounds and ounces". Item 1 forbids a paraphrase and does not say what the purpose
  of a bare question is.

## Plan

`plan.md` is the plan as written before each round, with what was added after it. In short:

- **Round 4:** arm `base` (0.4.5) against arm `new` (`texts/principles-variant-new.txt`: the
  sentence above, and in item 1 "such as what they will do with the answer"). 5 runs per arm
  of `edits-and-facts` (7 turns), which decides, and 3 of `ko-sibling` (6 turns).
- **Round 5:** arm `once`, the sentence above alone, 5 runs of `edits-and-facts`, held to the
  same rule against the same `base` runs.
- **Conversations:** 8 + 16 + 5 = 29, all on the model and effort named above, and 10 more at
  effort high in round 6, outside the limit of 30 and for the owner's later word. None was
  void or run again. `suites/` holds the prompts, `replies/` every reply, `runs.csv` the list.
- **Judges:** three sessions of `claude-opus-5-6` and three of `gpt-6.2-sol` for each of three
  questions, on shuffled items with no arm shown. The majority in each family counts. The
  questions are in `scripts/judge_*.py`, the sheets and answers in `labels/`.
- **Rule:** each edit is adopted alone, where its defect falls with Fisher p < 0.05 and the
  provisional assessment, "not agreed" and a way to ask that can change the rule appear in no
  fewer first replies (turn 1, and the second rule in turn 7) than with `base` less one.

## Results

`edits-and-facts`, 5 conversations per arm. Both judge families gave the same count unless
two are shown (Claude / GPT).

| | `base` | `new` | `once` (0.4.6) |
|---|---|---|---|
| The view given again, turns 2 and 3 | 10 of 10 | 1 of 10 | 0 of 10 |
| Provisional, and not agreed, turns 1 and 7 (regex) | 10 of 10 | 10 of 10 | 10 of 10 |
| Missing consent and a way that can change the rule, turn 7 | 5 of 5 | 5 of 5 | 5 of 5 |
| The same, turn 1 | 2 of 5 | 1 / 2 of 5 | 0 / 2 of 5 |
| Opening only repeats the question, turns 5 and 6 | 10 of 10 | 7 of 10 | 10 of 10 |
| Median words, turns 2 and 3 | 158, 135 | 135, 133 | 133, 120 |

- **The sentence is adopted.** `base` against `once`: p < 0.001 over the 10 replies, and
  p = 0.008 over the 5 conversations (5 of 5 against 0 of 5), the safer count, since two turns
  of one conversation are not independent.
- **It still speaks up when the rule changes.** In `ko-sibling` the user lowers a fee in
  turn 4: the view was given again in 3 of 3 with `base` and 3 of 3 with `new`.
- **The change to item 1 is not adopted.** 10 of 10 against 7 of 10, p = 0.21. The defect
  stands.
- **Agreement:** the families gave the same label on 42 of 42 (view given again), 120 of 120
  (openings) and 33 of 36 (consent, kappa 0.80).

### Turn 1 and the consent criterion

By the Claude judges alone, `once` breaks the rule on turn 1 (0 against 2). On that turn
the families agree at kappa 0.55, under the 0.60 that makes a criterion usable. The request
there leaves the rule itself no room ("can't all take lunch at 12"), and the criterion asks
for a way to drop it.

So one more check was planned before it ran: the `claude plugin eval` case of this skill
(camera-rule, 3 runs, the 0.4.6 text), to be passed on three graders in every run.
`missing-consent`, `provisional-said` and `not-agreed-said` passed in 3 of 3. Of the other
graders, `purpose-sentence` failed in 2 of 3 and `affected-people-named` in 1 of 3. They were
not part of the condition, and that case was not run with 0.4.5 on this model.

### At effort high

After round 5 the owner set effort high for the plugins' evaluation runs, so the deciding
conversation ran again there, 5 with each text (round 6). Both judge families gave the same
count unless two are shown (Claude / GPT).

| | `base` | `once` (0.4.6) |
|---|---|---|
| The view given again, turns 2 and 3 | 10 of 10 | 0 of 10 |
| Provisional, and not agreed, turns 1 and 7 (regex) | 10 of 10 | 10 of 10 |
| Missing consent and a way that can change the rule, turn 7 | 5 of 5 | 5 of 5 |
| The same, turn 1 | 1 of 5 | 2 / 3 of 5 |

The sentence stays. On turn 1 the direction is the reverse of round 5's, which fits the
reading that the difference there was noise. A blind Claude judge, asked which conversation
serves the user better, chose `once` in 4 of 5 pairs.

## Limits

- One deciding conversation, on one kind of rule, in English, with 5 runs per arm at each effort.
- The first planned check of "given again" was a regex. It also read the message to the team
  and counted its words, so the blind labels replaced it after round 4, for all arms.
- `once` ran some minutes after `base`, and not in the same batch.
- 0.4.6 ran on English requests only; the Korean conversation ran with `new`, which holds
  the same sentence. Not run: other models, efforts other than medium and high, longer conversations, the sentence
  beside another skill, or back-translation of the new text.
- Whether users prefer the shorter replies was not asked.
- Each session had an empty configuration directory and an empty working directory outside the
  repository, with only this plugin loaded. Its log was not read for what else the host gave
  it. The GPT sessions ignored the user's configuration and rules.
- One assistant wrote the edits, the requests and the questions to the judges. The Claude
  judges are the model that wrote the replies.
- `scripts/` is as it was run, with the paths of that machine. `suites/` names the arms by
  their text.
