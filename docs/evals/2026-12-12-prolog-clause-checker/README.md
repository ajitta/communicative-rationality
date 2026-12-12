# Eval 2026-12-12: a Prolog clause checker, clause by clause

The Lean model on `lean-formalization` splits the skill's text (0.3.2) into 88 clauses
and says, for each, what it computes and which judgments it leaves to a reader. This
record turns that catalogue into a checker that holds a reply against the clauses, and
uses it to count, clause by clause, how often replies written under the skill break
each one. It follows two ideas the owner asked to try:

- **from RefineAct:** facts about a reply are extracted first, and a deterministic
  SWI-Prolog program then checks them against the rules. Here it scores replies after
  the fact; it does not block a reply before it is sent.
- **from SkVM:** only the clauses that are measured as often broken get stronger
  wording, the result is measured the same way, and the text goes back to what it was
  if the change does not help.

The checker is `prolog/` (see its README). The plan below was written before any
reader session or run.

## Plan (written before any run)

### Phase A: the checker on replies that already exist

- **Replies:** the 54 replies of [`2026-12-11-more-probes`](../2026-12-11-more-probes/README.md):
  6 probes (R1–R3 rules that affect others, Q1–Q3 simple questions) × 3 conditions
  (`none`, `merged`, `skill` with SKILL.md 0.3.0) × 3 runs. **No new replies.**
- **Readers:** per probe, one sheet with its 9 replies under fresh IDs, no conditions
  shown, in three orders. Each sheet is answered by a fresh subagent that sees only
  the sheet: 6 probes × 3 sessions = **18 reader sessions**. A fact is the majority of
  the three sessions.
- **Turn facts:** fixed per probe in `probes.json` before reading.
- **Checker:** `prolog/checker.pl` over the majority facts, with "short" at 9
  sentences after the opening (see `scripts/pipeline.py`).
- **Decision it informs:** which clauses, if any, get stronger wording.
- **Decision rules:**
  1. A clause is **often broken** when the checker reports it broken in at least a
     third of the `skill` replies where it was checked, and in at least 3 replies.
  2. A clause is left alone, however often it is reported broken, when it rests on
     the owner's preference (item 5's "short"), or when the three sessions gave the
     same answer on fewer than two thirds of the replies for a question it rests on.
     Such a clause is reported as not reliably read.
  3. If no clause is often broken, no variant is written and phase C is not run.

### Phase C: the current text against a variant

- **Texts:** `current` (SKILL.md 0.3.2 as shipped on this branch) and `variant` (the
  same file with stronger wording only for the clauses phase A picks;
  `texts/principles-variant.txt`).
- **Probes:** five of the six probes, chosen after phase A so that the picked clauses
  are checked, and named in this file before any phase C run.
- **Runs:** each run is a fresh general-purpose subagent told to read one prompt file
  and write its reply to a given path, with the more-probes `skill` prompt.
  5 probes × 2 texts × 3 runs = **30 replies**, the limit AGENTS.md sets for a batch
  without asking the owner.
- **Readers:** as in phase A, one sheet of 6 replies per probe:
  5 probes × 3 sessions = **15 reader sessions**.
- **Decision it informs:** whether the variant is worth putting to the owner as a
  change to the Principles, or is dropped.
- **Decision rules:**
  4. The variant is **kept as a candidate** when every picked clause is broken in
     fewer `variant` replies than `current` replies, and no other clause is broken in
     2 or more replies more.
  5. Otherwise the variant is dropped and the current text stands.
  6. Nothing here changes the shipped Principles. Adopting a variant is the owner's
     decision (AGENTS.md).
  7. No difference is called an effect of the text beyond these probes.

### Limits known before running

- **The facts are a model's reading.** The Lean report puts 44.6% of the rule text in
  clauses that are judgments only. The checker computes position, count, presence and
  coverage over those judgments; it cannot check them. Three sessions and the majority
  reduce one session's noise, not a shared bias.
- **Same family.** The readers and the replies are Claude-family models. No GPT judge
  was available in this session, so the cross-family check of the earlier records is
  missing.
- **`missing consent` is known to be read differently by the two families**
  (more-probes: kappa 0.37). Phase A reads it with the owner's definition, by one
  family only.
- **The assistant wrote the questions and the turn facts.**
- **Not checked at all:** whether a reported check occurred (the runs have no tools,
  so the record of checks is empty by design and any reported check counts as one that
  did not occur); external verification and counterevidence (no web access); items 3,
  4 and 6 and the Activation reply to an invocation without a request (no probe here
  raises them).
- **Small samples:** 3 runs per cell, 6 probes written by the assistant.
