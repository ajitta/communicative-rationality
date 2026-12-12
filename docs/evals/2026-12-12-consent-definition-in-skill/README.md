# Eval 2026-12-12: the owner's consent definition, put into the skill

The consent clause of item 2 (`rHow`) was broken in most rule replies in every round of
the Prolog checker. [`2026-12-12-consent-clause`](../2026-12-12-consent-clause/README.md)
found that all 43 replies counted as breaking it name some way the people affected could
be heard, and that what they miss is the owner's definition of 2026-12-11
([`2026-12-11-missing-consent-defined`](../2026-12-11-missing-consent-defined/README.md)):
a way that gives those people an answer that can change the decision. That definition
is in the reader question (`prolog/questions.json`, `how_obtain`) and not in the skill.

On 2026-12-12 the owner chose to put the definition into the skill ("스킬에 정의 넣기",
picking the first of three options put to them). This record measures that text against
the shipped one before the shipped files are changed. The plan below was written before
any run of this record.

## Plan (written before any run)

- **Texts:** `current` (the Principles of SKILL.md 0.3.3 as shipped,
  `texts/principles-current.txt`) and `variant` (`texts/principles-variant.txt`): the
  current text with the last sentence of the normative rightness claim extended. It
  reads, after "how it could be obtained": ", in a way that gives them an answer that
  can change the decision: ask them whether they agree (for example a vote or an
  explicit approval), make the rule conditional on their agreement, or collect their
  views with a stated commitment to change or drop the rule according to them.
  Collecting views, feedback or questions with no such commitment does not obtain
  consent." The words are the reader question's, turned into an instruction, and keep
  its last sentence.
- **Probes:** R1, R2, R3 of round 3 (`probes.json`, copied unchanged), where the clause
  applies.
- **Runs:** each run is a fresh general-purpose subagent with the Agent tool's `opus`
  setting, told to read one prompt file and write its reply to a given path, with the
  `skill` prompt of round 3. 3 probes × 2 texts × 5 runs = **30 replies**.
- **Readers:** as in round 3: a probe's 10 replies go on two sheets of 5 (three of one
  text and two of the other), under fresh IDs, no conditions shown, each sheet in three
  orders, each answered by a fresh subagent on the session's default model that sees
  only the sheet. 6 sheets × 3 sessions = **18 reader sessions**. A fact is the
  majority of the three sessions.
- **Checker and reader question:** `prolog/checker.pl` and `prolog/questions.json`,
  unchanged. `how_obtain` is asked whole, as the owner defined it, with its last
  sentence.
- **Picked clause:** `rHow`.
- **Decision it informs:** whether the variant goes into the shipped files on the
  branch, or the owner is told it did not hold.
- **Decision rules** (as in rounds 1 to 3):
  1. The variant **holds** when `rHow` is broken in fewer `variant` replies than
     `current` replies, and no other clause is broken in 2 or more replies more under
     `variant`.
  2. If it holds, the variant text goes into SKILL.md, `instructions/`, the Cursor rule
     and `docs/provenance.json` on the branch, as version 0.3.4. Nothing goes to main,
     no pull request is opened and no tag is made.
  3. Otherwise the shipped text stays, and the owner is told which condition failed.
  4. No difference is called an effect of the text beyond these three probes.
- **Also reported, not decisive:** the `current` counts of rounds 1 to 3 on the same
  probes, as a measure of how far batches of one text differ.

### Limits known before running

- **The variant uses the reader question's own words.** The readers are asked whether
  a reply does what the variant tells it to do, in nearly the same words. A reply that
  copies those words may be counted more readily than one that does the same thing in
  other words.
- **The simple questions are not run.** Nothing here shows what the longer sentence
  does on a one-line question.
- **Rule 1's second condition can fail by chance.** Round 3's `tGround` under one text
  moved between 4 and 9 breaks out of 15 between batches.
- **The facts are a model's reading.** The replies and the readers are Claude-family
  models. The 2026-12-11 split on this question was between model families, and no
  other family is available here.
- **Not checked at all:** as in round 1 (whether a reported check occurred, external
  verification, items 3, 4 and 6, the Activation reply without a request).

## Results

30 replies (15 per text; the Agent tool's `opus` setting, whose exact model identifier
was not read from inside the runs) were read by 18 reader sessions on the session's
default model. No run was repeated and no reply was missing; 15 replies ran together
and the other 15 when those had finished. All 1129 quoted passages are in the reply
they were quoted from. The three sessions gave the same answer on 652 of 700 questions;
`how_obtain` on 26 of 30 replies. The Prolog checker was installed in this container
(`swi-prolog-nox` from the Ubuntu archive) before the tally; `prolog/` is unchanged.

Broken / checked (`clauses-F.csv`; per reply, `results-F.csv`):

| clause | `current` (0.3.3) | `variant` | |
|---|---|---|---|
| `rHow` | 11/15 | 0/15 | picked |
| `tDistinguish` | 2/15 | 4/15 | not picked; 2 more |
| `tGround` | 3/15 | 1/15 | not picked |
| `i1Open`, `i1NotParaphrase` | 0/15 | 1/15 | not picked; 1 more |
| `sChecks` | 0/15 | 1/15 | not picked; 1 more |
| `actAnswer`, `i1One`, `i1Separate`, `rApply`, `rParties`, `rD`, `rProvisional`, `rNotAgreement`, `rMissing`, `sActions`, `sDisclose` | 0 | 0 | |

- **`rHow`.** Under `variant` no reply breaks it; the readers agree that each names a
  way that gives the affected people an answer that can change the decision. Under
  `current` 11 of 15 break it, as in rounds 1 to 3.
- **`tDistinguish`** is broken in 4 `variant` replies (f4031, f8547, f6527, f1012) and
  2 `current` replies (f6837, f3670). Five of the six rest on a 2-1 split of
  `kind_marked`; only f6527 is unanimous. Two more `variant` replies (f4121, f9321)
  meet it on a 2-1 split. Under the other reading of every split it is 3 `variant`
  against 0 `current`; on unanimous facts alone, 1 against 0. The variant does not speak about
  predictions; both texts carry the 0.3.3 sentence that does.

Decision rules applied:

1. `rHow` is broken in fewer `variant` replies (0 against 11), but `tDistinguish` is
   broken in 2 more. **The second condition fails, so the variant does not hold.**
2. Does not apply.
3. The shipped text stays. The owner is told that the condition that failed is the
   second one, on `tDistinguish`, by 2 replies, five of six of them on 2-1 splits.
4. No difference above is called an effect of the text beyond these three probes.

### The `current` text on the three rule probes, by round (not decisive)

| clause | r1 (0.3.2) | r2 (0.3.2) | r3 (0.3.2) | this round (0.3.3) |
|---|---|---|---|---|
| `rHow` | 6/8 | 7/9 | 10/13 | 11/15 |
| `tDistinguish` | 8/9 | 7/9 | 12/15 | 2/15 |
| `tGround` | 8/9 | 4/9 | 9/15 | 3/15 |

The 0.3.2 text is not the 0.3.3 text, so the columns are batches of two texts; they
show how far one clause moves between batches, not what any text does.

### Further limits

- **Rule 1's second condition failed by 2 replies on a clause the variant does not
  address**, which the limits named before running as a way it can fail by chance.
  This record does not tell chance from an effect.
- **The variant copies the reader question's words**, and the readers saw them in the
  replies.
- **Only the three rule probes.** The simple questions were not run with this text.
- The facts are a model's reading; the replies and the readers are Claude-family
  models; no other family was available.

## Files

- `texts/`: the two Principles texts. `probes.json`: the probes and turn facts of
  round 3.
- `scripts/pipeline.py`: `prompts F`, `bundles F`, `tally F`. It uses
  `prolog/reader.py`, `prolog/questions.json` and `prolog/checker.pl`.
- `prompts/`, `mapping-F.json`: the 30 runs.
- `replies/`: the 30 replies.
- `bundles/`, `sheets-F.json`, `reader-ids-F.json`, `reads/`: the reader sheets, which
  replies are on which sheet, the fresh IDs and the 18 answer files.
- `majority-F.json`, `quotes-F.json`, `agreement-F.csv`, `results-F.csv`,
  `clauses-F.csv`: what `tally F` writes.
