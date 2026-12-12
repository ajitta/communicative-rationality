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

## Files

- `texts/`: the two Principles texts. `probes.json`: the probes and turn facts of
  round 3.
- `scripts/pipeline.py`: `prompts F`, `bundles F`, `tally F`. It uses
  `prolog/reader.py`, `prolog/questions.json` and `prolog/checker.pl`.
- `prompts/`, `mapping-F.json`: the 30 runs.
