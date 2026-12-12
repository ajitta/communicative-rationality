# Record 2026-12-12: the 0.3.3 Principles

This record has no runs and no scores of its own. It records the owner's decision to
put the candidate of
[`2026-12-12-prolog-checker-round-3`](../2026-12-12-prolog-checker-round-3/README.md)
into the shipped Principles, and what that decision rests on. The 0.3.3 Principles
are in `texts/principles-0.3.3.txt`, which equals
`../2026-12-12-prolog-checker-round-3/texts/principles-variant.txt` byte for byte.

## Why

Round 3 kept its variant as a candidate by the rule set before the run and left the
shipped text unchanged, because adopting a variant is the owner's decision
(AGENTS.md). The owner was shown the round 3 counts and its limits and chose to put
the two sentences into the skill text (2026-12-12).

## Changes

Both are in item 2. Items 1, 3, 4, 5 and 6 and the Activation section are unchanged.

### 1. Truth

- **0.3.2:** "Distinguish facts, interpretations, hypotheses, and value judgments
  where the difference matters. Seek external verification …"
- **0.3.3:** between those two sentences: "A statement about how people will react or
  what a choice will lead to is a hypothesis, not a fact: mark it as one in the
  sentence that makes it ("I expect", "my reading is")."

### 2. Normative rightness

- **0.3.2:** "Treat the result as a provisional assessment, not an established
  intersubjective agreement."
- **0.3.3:** "Treat the result as a provisional assessment, not an established
  intersubjective agreement, and say so in the reply: state that the assessment is
  your own provisional judgment and that the affected parties have not agreed to it."

## What was measured

All of it is in the round 3 record; nothing was run for this one.

- **Form:** the text loaded as a skill in the prompt (not an installed host), against
  0.3.2 in the same form.
- **Runs:** three rule requests (R1–R3) × 2 texts × 5 = 30 replies, each from a fresh
  subagent with the Agent tool's `opus` setting; the exact model identifier was not
  read from inside the runs.
- **Scoring:** 18 reader sessions on the session's default model answered a fixed list
  of questions about each reply, three sessions per sheet, majority per question;
  `prolog/checker.pl` computed the broken clauses from those answers.
- **Counts, broken / checked, 0.3.2 → 0.3.3 text:** predictions not marked as
  hypotheses (`tDistinguish`) 12/15 → 0/15; the assessment not stated as the reply's
  own provisional judgment (`rProvisional`) 7/13 → 0/15. No other clause was broken
  in 2 or more replies more; the full table is in the round 3 record.

## Limits

- **Only the three rule requests.** The 0.3.3 text was not run on a simple question.
  [Round 2](../2026-12-12-prolog-checker-round-2/README.md) ran both sentences on two
  simple questions inside a larger variant, and no clause was broken more often
  there; that is not a run of this text.
- **The sentences were chosen after two rounds** on the same probes and the same
  family of models, and round 3 repeats those conditions. It is not a test on new
  material.
- **The readers saw the marker words** ("I expect", "provisional judgment") and may
  count them more readily than the same judgment in other words.
- **The facts are a model's reading.** Replies and readers are Claude-family models;
  no judge from another family scored these replies. 5 runs per cell.
- **Not measured:** whether replies that mark predictions and state a provisional
  judgment serve the user better; whether the replies' length fits, which is the
  owner's judgment and was not asked; later turns; an installed host.
- **Figures in the earlier records** for item 2 are figures for the wording before
  0.3.3.
- **The Lean model in `lean/` and the clause catalogue in `prolog/` still describe
  0.3.2.** The two sentences are not in the model. The Lean toolchain was not
  available where this change was made, so the model was neither updated nor
  rebuilt; its tests that compare the model's text with the shipped `SKILL.md` are
  expected to fail until it is. The Prolog checker's clauses `tDistinguish` and
  `rProvisional` already ask what the two sentences ask for.
