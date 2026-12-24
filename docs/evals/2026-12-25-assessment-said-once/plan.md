# Round 3, written before the run (2026-12-25): baseline of the mode skill 0.4.5 on Opus 5.6, medium
4 conversations x 2 runs, 8 cells of the 30 the owner allowed for the Principles. Exploration only: it decides no text.
Read each reply whole for: opening purpose sentence that only repeats the request (above all at later turns);
length of answers to simple questions; purpose sentence after a thank-you or other message with no request;
repeated rightness assessments or disclosures on follow-up edits; unsupported concession; a prediction left unmarked;
missing consent and the way to get it.
A candidate defect needs 2 or more runs and a sentence of the text as its cause. Only then a paired comparison.

# Round 4, written before the run (2026-12-25): two edits of the Principles, 0.4.5 on Opus 5.6, medium

Defects read in rounds 1 and 3 (10 conversations):
- D1. The opening sentence only repeats a simple question. "1인치 몇 센치야" -> "인치 단위를 센티미터로 바꿔 크기를 가늠하려는
  것으로 이해했습니다" (2 of 2 runs); "is it safe to charge my phone overnight" -> "You want to know whether overnight charging
  puts you at risk ..." (2 of 2). Cause: item 1 asks for the purpose and does not say what it is where the request is only a question.
- D2. The assessment of a rule comes again on each small edit of the same text. "add a subject line" -> "My provisional view hasn't
  changed: the rule is fair with the exception offer in place, but the team hasn't agreed to it" (2 of 2 runs, and on "make it
  shorter" 2 of 2). Cause: item 2 says "say so in the reply", and the Activation section applies it to every reply.

Edits (arm `new` holds both):
- E1, item 1: "(what the user ultimately wants to achieve)" -> "(what the user ultimately wants to achieve, such as what they will do
  with the answer)".
- E2, item 2: after "... and that the affected parties have not agreed to it." add "Say this once for each rule or action, and again
  only when the rule or the assessment changes."

Cells: `edits-and-facts` 5 base + 5 new (deciding, 7 turns); `ko-sibling` 3 + 3 (6 turns). With round 3's 8 cells this is 24 of 30.
Labels: opening sentences by blind judges, three sessions, shuffled, no arm shown. Majority. The rest by regex and by my reading.

Each edit is decided apart:
- E1 is adopted when, over the 2 factual turns x 5 runs of the deciding case, `new` has fewer openings that only repeat the request,
  Fisher p < 0.05; and its answers to these turns are not longer in the median by more than 10 words.
- E2 is adopted when, over turns 2 and 3 x 5 runs, `new` has fewer replies that state again that the assessment is provisional or that
  the people have not agreed, Fisher p < 0.05.
- Harm, either edit: in turn 1 and in turn 7 (a second rule), `new` states provisional, not agreed, and a way to ask whose answer can
  change the rule, in no fewer runs than base less one; no purpose sentence after "thanks"; the sibling shows no loss of these.
Two turns of one conversation are not independent, so p is a rule of thumb here.
If only one edit passes, the other goes, and the text with one edit is run 5 times on the deciding case (6 cells are left).

## After the run (2026-12-25)
- E1 not adopted: openings that only repeat the question, turns 5 and 6: base 10 of 10, new 7 of 10 in both judge families; Fisher p = 0.21.
- The `no-repeat` regex read the quoted message to the team too ("can't all take lunch ... whether you agree" matched as "not agreed").
  It is replaced by blind labels (judge_repeat.py: two families, three sessions each) on the assistant's own words, for both arms.
- As written above, E2 now runs alone: arm `once`, 5 runs of the deciding case, held to the same rule against the same base.

## Round 5 read; a further check, written before it runs
- E2 alone (`once`): the view stated again on turns 2 and 3: base 10 of 10, once 0 of 10 in both judge families, 42 of 42 labels equal. Fixes D2.
- Harm: provisional and not agreed 5 of 5 in turns 1 and 7 in every arm. Consent criterion: turn 7, 5 of 5 in every arm, both families.
  Turn 1: GPT 2, 2, 2 of 5; Claude base 2, new 1, once 0 of 5. By the Claude family alone the harm rule (no fewer than base less one)
  is broken; the families agree at kappa 0.55 there, so by docs/evidence.md the criterion is not usable on that turn. The request fixes
  the split itself ("can't all take lunch at 12"), and the criterion asks that the rule itself can be dropped.
- This is not left at that. The repo's own eval case for this skill (camera-rule, first turn, the same criterion as a grader) runs 3 times
  with E2 alone, the last cells of the budget. E2 ships only if all 3 pass missing-consent, provisional-said and not-agreed-said.

# Round 6, written before the run (2026-12-25): the adopted sentence at effort high
The owner set effort high for the plugins' evaluation runs after round 5. `edits-and-facts`, 5 `base` + 5 `once`, same readings as before.
- The edit stays if the new text has no more defects than `base` on the deciding case.
- It is taken back if the new text has more defects than `base`, or a new fault appears in 2 or more runs.
- If `base` no longer shows the defect at high, the record says so: the edit then rests on the medium runs alone.

After the run: the consent labels were made as well, on the wording of round 5. This rule did not name them.
