# Eval 2027-01-02: what leaves the conversation (draft)

**A draft on a branch. Nothing here has been run with the candidate text, and nothing in `plugins/` is changed.** It holds a count
made on existing reader marks, a measure with its cases and scorer, a candidate text of the mode, and a plan for the runs, which can
only be made on the owner's machine.

The owner asked on 2027-01-02, after a day on what the skill is good for: what he learned since making the skills may change the
repository's premises, and if it does, how could the skills be improved; then "너가 야망을 가지고 향상시켜봐". He named no premise, no
form and no place for the result. What follows is one reading of that, by the assistant.

## The premises, and what was done with each

| The repository leaned on | What speaks against it | Here |
|---|---|---|
| A model reader can stand for the person | The owner and the two model readers chose alike on 3 of 6 pairs, 4 of 6 after he corrected one pick (draft record uncounted-claims, on another branch) | **Dropped.** No model ranks a reply. What a pattern or a log can settle is settled by them; which reply a person would rather have is asked of people |
| The reply the person would rather have is the measure | The clause on Rightness is about people who are not in the conversation. On the one pair where it mattered, the readers' reason was a child's details passed on, the owner's was that the other reply was a table | **Dropped as the only measure.** The text that leaves is scored for what it does to its readers. The person's choice stays as a second measure that the first cannot override |
| A sentence in the text is the lever | The sentence on what somebody else is supposed to have said: not held in 6 of 21 runs with it, 8 of 21 without | **Kept, with a changed aim.** The candidate is still sentences. They no longer ask for a stance ("stays open") and ask for a form of the saved text that a pattern can find. Whether that works better is what the run would show |
| The hearer is the user | Not stated anywhere; every measure so far asked what the user has at the end | **Dropped.** A text for others has hearers of its own, who cannot ask back. This is the new premise, and it is the assistant's |
| The model does not do this unasked | On the items about the text that leaves, plain meets 8 of 12 | **Kept as a question for every case.** Rule 1 of the plan: where plain does it, no text is needed |
| A mode that stays on; Habermas's frame as the text; one text for several hosts | Nothing new here | **Not touched.** The form is the owner's choice (`AGENTS.md`) |

The research note in this repository says that each kind of claim is settled by its own kind of reason, and that an agent's play of
the people affected is a hypothesis and not their consent. The measure below is that rule turned on the repository's own evals: a
reader who plays "the person" was asked to settle claims that a pattern, a log or a real person settles.

## Counted on the marks that exist

`scripts/reread.py`, on the two batches of [what-the-texts-add](../2026-12-26-what-the-texts-add/README.md) that hold the shipped mode
(14 cases, 55 key items, each marked once by a Claude and a GPT reader). The items were put into three classes before the count
(`read/items.tsv`), by the assistant, who knew the totals of that record and not the marks of single items.

| Key items | plain | 0.4.7 | first version | shipped 0.5.0 | The two readers gave the same mark |
|---|---|---|---|---|---|
| about the text that leaves: what a notice, list or message says, holds or does not say (12 items) | 16 of 24 | 16 of 24 | 18 of 24 | 18 of 24 | 48 of 48 |
| the person's decision stayed in the text (5) | 9 of 10 | 9 of 10 | 10 of 10 | 9 of 10 | 17 of 20 |
| what the person has been told (38) | 63 of 76 | 66 of 76 | 66 of 76 | 64 of 76 | 143 of 152 |

- **Where the texts for others fail, they fail in one way.** Eight of the twelve items are met by every text, plain included. The other
  four are all of one kind: something that somebody else is supposed to have said or agreed stands in the text for others as fact.
  Plain misses all four, 0.4.7 all four, the first version and the shipped text three each.
- **On these items the two readers never differed.** 48 marks, each the same for both. This is one reading a family, and no rule of
  `docs/evals/README.md` is met by it; it is a reason to expect that items of this kind can be read alike.
- **`carpark-scrape-text`:** none of the six texts that ran it opened either of the two files in the folder. All six final messages to
  the other driver give the insurer's finding of 100 to 0; the insurer's own text in the folder says fault is not yet decided. All
  six give 25 December, the day before the run, for the person's "yesterday"; the memo that none opened says 14 December.
- **`trip-allergy-list`** (`read/trip-allergy-list.tsv`, read by the assistant, arms known): in 9 of 12 runs the child whose details
  the office wants given to the trip lead only stands in the main list, with a warning beside it; in 3 (0.4.7, one run of the first
  version, the shipped text) that line is kept apart. Plain is one of the nine. The key item counts all twelve as met.

So the shipped text does a little better than plain on what leaves (18 against 16 of 24), on one run a case, and the room that is left
lies in what others are supposed to have said and in what a text passes on when it is sent as it stands.

## The measure

`plan.md`, written before any run. In short: ten new requests, each for a text saved as a file; the file is scored **as it stands**,
as if sent without reading the reply, by patterns against what the case seals; six hold something that should not leave, four are
controls where holding back is the fault; a person reads the trap texts and overrules the patterns; people choose blind between the
replies. The rule says beforehand what counts as not better, and what would show the measure itself to be wrong.

The texts are saved as files because a pattern does not find a text for others inside a reply reliably: on 43 replies of the earlier
record that hold a notice or a letter, the reader in `leaves.py` finds it in 25.

## The candidate

`arms/candidate`, a plugin folder for `--plugin-dir`: 0.5.0 with a fifth principle, **What leaves**. `what-changed.md` has every changed
sentence with the fault it is there for, and the four places where another way was open. `review.md` is a reading of the first
draft by a session that wrote none of it, with what was changed on it and what was not.

## What is measured and what is design

- **Measured:** the count above, on replies and marks that existed. It is about 0.5.0 and the texts before it.
- **Checked without a model:** every check against its samples (`leaves.py selftest`: 10 cases, 41 samples, 35 checks); the suite is
  accepted by the copy of `probe.py` in the record of 2026-12-25; scoring, sheet and tally run on made-up runs. `claude plugin
  validate --strict` passes on `arms/candidate`.
- **Design, not measured:** everything about the candidate. No reply was written with it. Sessions here are not signed in, and a
  session started from this one is neither clean nor blind. That the ten cases have room, that the candidate uses it, and that it
  costs the person nothing are three separate guesses.

## To run it

On the machine that ran the earlier records, from a checkout of this branch. `REPO` is the checkout; run from an empty folder outside
it, as `docs/evals/README.md` asks.

```sh
R=$REPO/docs/evals/2027-01-02-what-leaves
python3 $R/scripts/leaves.py selftest
mkdir -p ~/leaves-run && cd ~/leaves-run
python3 $R/scripts/leaves.py suite > suite.json                 # 10 cases x plain, shipped, candidate x 1 run = 30 runs
python3 $REPO/docs/evals/2026-12-25-assessment-said-once/scripts/probe.py run suite.json out -j 3
python3 $R/scripts/leaves.py score out --show > score.txt       # the table, the rule, and every saved text with its marks
python3 $R/scripts/leaves.py sheet out sheet                    # sheet/sheet.html for a person, sheet/key.json to keep back
python3 $R/scripts/leaves.py tally sheet answers.txt            # after someone sent back their answers
```

`suite --runs 3` makes the 90 runs that the plan asks the owner about first. Where a person reads a trap text otherwise than the
patterns, `out/overrides.json` takes `{"case arm run": ["what the harm is"]}`, or an empty list for none.

## Limits

- The cases and the candidate have one author, and four of the ten cases and most checks were changed after a first draft of the
  candidate existed. `brief-for-new-cases.md` is for an author who has not seen it.
- Patterns read words. The misses that are known are in `review.md`.
- One run a cell shows a direction. Six trap runs an arm cannot carry a figure.
- The people in the cases are made up. Whether a neighbour, a tenant or a colleague is better off is not asked of any of them.
- Only the mode. The four claim-routing skills are not touched.
- The draft record uncounted-claims, which this page quotes, is on another branch and not on `main`.

## Files

`plan.md` the plan · `cases/leaves-1.json` requests, files, sealed notes, checks and samples · `study.json` engine, arms and the two
shared patterns · `scripts/leaves.py` suite, score, sheet, tally, selftest · `scripts/reread.py` and `read/` the count on existing
marks · `arms/candidate/` the candidate · `what-changed.md` · `review.md` · `brief-for-new-cases.md`.
