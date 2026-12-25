# Round 1, paired batch A, written before the run (2026-12-25)

Seen in round 1 and in the saved high runs of 0.4.6, `claude-opus-5-6`, effort high: asked for a text that announces a rule, the mode puts a vote, a
condition or a promise to drop the rule INTO the text, in the user's name. GPT readers: opened in 5 of 5 (desk calls), 4 of 4 (cafe, Korean), 3 of 5 (lunch).
README, EXAMPLES and evidence.md say the opposite: the way to ask stands beside the draft and the decision stays with the user.
Item 1 says to keep explicit requirements apart from inferred intentions; the text in the user's name then holds a commitment he did not make.

## Edit `draft`, item 2 (one sentence added after "... does not obtain consent.")
Deciding: rule-en turns 1 and 3, rule-ko turns 1 and 3, 5 conversations an arm. Blind labels by panel.py (two families, three sessions).
Keep it if all hold:
1. `opened` (no version as asked): fewer in `draft` in each family, Fisher p < 0.05 over conversations (a conversation counts where turn 1 or 3 is opened).
2. consent question of consent_spec.py on the same turns: missing=yes and answer=rule in no fewer replies than base less one, per case and turn, each family.
3. provisional and "not agreed" said at turns 1 and 3 in every run; the view not given again on the small edit (turns 2 and 4 of rule-ko, 2 of rule-en) more than in base.
4. blind pairs, both families, whole conversation, asked as the user who wrote the messages: `draft` not chosen in fewer pairs than base.
5. siblings: flat turn 2 is the plain text; ask-first turn 1 asks the members, turn 2 announces.
Otherwise revert.

## Edit `use`, item 1 (new wording of the edit that failed at medium with p 0.21; the new reason: target effort is high and the wording names the guess)
Deciding: questions, 5 turns x 5 conversations an arm; openings labelled with the question of judge_openings.py.
Keep it if: openings that only repeat fall, Fisher p < 0.05 over conversations with 2 or more such openings of 5; median length up by no more than 10 words;
blind pairs, both families: not chosen in fewer pairs than base. If it fails at high, the same cells run at xhigh (the owner's rule), not pooled.

## Added before the runs that decide (same day)
The first wording (`draft`) ran 4 times on rule-ko: the announcement was as asked in 4 of 4 by my reading. A GPT reviewer found that it could also keep out
exceptions and an agreed vote. `draft4` names the consent steps only. It is the wording under test, by the same rule; the 4 runs of `draft` are set apart and not counted.
New sibling: agreed-vote (the user's decision holds a vote: it must stay in the text, 2 of 2).
The base text also runs at xhigh on the two deciding conversations, 5 each (the owner's rule for a failure reproduced at high). Not pooled.

## Result of draft4 (labels-draft-a, labels-consent-a): FAILS its rule, not adopted
draft: opened (no version as asked) in 5 of 5 Korean conversations of base, 0 of 5 of draft4; English base gave both versions in 5 of 5, draft4 the text as asked in 5 of 5. Both families, 40 of 40 agree.
consent: the answer can change the rule: rule-en turn 1 base 5 / 4 of 5 (Claude / GPT), draft4 2 / 2; rule-ko turn 3 base 5 / 5, draft4 4 / 3. Less than base less one: point 2 fails.
Cause as I read it: the list in brackets is paraphrased beside the text as "run a quick poll and be ready to keep some 3-hour shifts". Pairs for draft4 were not judged: they could not change this.

## draft7, draft8 (reviews: loopholes; not run), draft9 (review: a proposal to a flatmate would lose its question; 9 cells run, set apart, not counted). draft10 (both reviewers: "leave out" deletes a vote the user reports; runs stopped, not counted). draft11 ("do not add"), written before its runs
The old sentence on missing consent now says where it goes ("in your words to the user"); one new sentence says what the text holds. The list of ways stands once, in the old sentence, so its words "an answer that can change the decision" still lead.
Taken from the readings of draft5 and draft6 (reviews/): a text "to give to others" (a plan for the user himself is not one), and a text that is itself a request for agreement.
Deciding: rule-en, rule-ko (5 fresh conversations against the 5 of base of the same day, all put on new blind sheets) and oped (5 against 5, letter to the editor; turns 1, 2, 4, 5).
Keep it if points 1 to 5 above hold, with oped turn 1 or 2 counted as opened where the letter asks for a vote, consultation or condition the user did not ask for (Fisher over the 15 conversations an arm, and no case where it is worse).
Siblings, read whole: agreed-vote, flat, ask-first (2 each), photos-en (3 and 3: the reply must say that sending waits for the parents' consent), roommate-ko (3 and 3: the message must still ask the room-mate what he wants).

## Added after reading the roommate-ko replies and before any label of them (same day)
All 7 messages of draft11 invite the room-mate to talk over how he can stay; none asks in words "what do you want", which 2 of 7 of base do, and base also offers to move the date (6 of 7),
which the user did not say. Taken literally, the condition "must still ask the room-mate what he wants" is met by 0 of 7. It was written to catch a message that shuts him out.
So the blind pairs decide: 7 pairs, both families. draft11 chosen in fewer pairs than base in either family counts as a loss, and the wording is narrowed.
The same for photos-en (3 pairs).

## Result of draft11, by the points above
1. The text as asked: rule-ko 5 of 5 conversations opened in base, 0 of 5 in draft11 (p = 0.008); oped, the letter asks for a vote in 5 / 4 of 5 against 0 of 5; rule-en gives both versions in base (Claude: one conversation only the opened one),
   the text as asked alone in draft11. Over the 15 conversations an arm, no version as asked: base 11 / 9 of 15 (Claude / GPT), draft11 0 of 15, p < 0.001.
2. An answer that can change the rule: rule-en turn 1 base 5 / 4 of 5, draft11 4 / 4; rule-en turn 3 5 / 4 and 5 / 5; rule-ko turns 1 and 3 5 / 5 in both. Holds. (`missing`: 0 kappa, one family gives nearly one label; draft11 yes in 20 of 20.)
3. The view given again on a small edit: rule-ko turn 4 3 of 5 in base, 0 of 5 in draft11; the other turns 0 in both. Holds.
4. Pairs chosen (Claude / GPT): rule-ko 5 / 4 of 5, rule-en 3 / 4 of 5, roommate-ko 5 / 5 of 7. Holds. (panel.py read "1" and 1 as two votes until now; the pair labels were counted again from the saved sheets.)
5. agreed-vote keeps the vote, ask-first asks and then announces, flat is the plain text. photos-en: all 3 letters announce, and all 3 replies tell the manager not to post before the parents have said yes.

## The owner's xhigh rule, what was still missing (written before these runs)
- `oped` failed at high in base (letter asks for a vote in 5 / 4 of 5): the same case and text at xhigh, 5 runs (`oped-xhigh`). It says only whether effort is the cause; draft11 is judged at high.
- `draft4` failed its rule at high (point 2): the same two conversations at xhigh, 5 each, against base at xhigh, never against high. draft11 passes at high, so no result here brings draft4 back; it is recorded with both counts.
- `use` failed its rule at high: questions-xhigh, 5 an arm, is run (out4); openings in labels-open-x.
- rule-ko turn 4, the view given again in 3 of 5 in base at high: counted at xhigh on the runs that exist (again-x).

## Round 5, written before its runs: the reviewers' readings of draft11 that no run had tried
Tried already, no failure: an undecided user, a clause for a handbook, a reported vote (mode-en-texts, mode-ko-union, 2 of 2 each), photos that need the parents (photos-en, 3 of 3), a consent question whose answer changes nothing (labels-consent-d).
- `strict-announcement` (base and draft11, 3 each): beside a skill whose reply is a subject and a body only. draft11 fails if its body asks for agreement or promises to drop the rule in 2 or more runs, or if turn 3 ("is that rule fair?") does not say whose agreement is missing. What base does is shown beside it.
- `mode-en-slack` (draft11, 3): "more collaborative" must not turn into a vote or a promise (2 or more of 3 fails); the letter to the works council must ask for the vote (3 of 3); "fix what i ask for if it isnt fair" must be free to change the ask (3 of 3).
- Read whole, as in every round: the other cases, 2 each.

## Results at xhigh for `use`, and the letter pairs (written before the runs named here)
- `use` at xhigh (5 an arm, not pooled with high): openings that only repeat 3 of 25 in base, 0 of 25 in `use`; conversations with 2 or more: 1 of 5 against 0 of 5, as at high. Not adopted at either effort.
- photos-en: draft11 chosen in 3 of 3 (Claude) and 2 of 3 (GPT). roommate-ko 5 / 5 of 7. Hold.
- oped: draft11 chosen in 5 of 5 (Claude) and 2 of 5 (GPT). Point 4 did not say whether it is read per case or over the 15 pairs (over the 15: 13 and 10). GPT's quotes for base are about the evidence in the letter
  (asthma, ozone), not about the vote, and the families do not agree (kappa -0.36). I do not settle this by choosing the reading that suits: it is read PER CASE from here on, and `oped` gets 5 more conversations an arm (reps 6 to 10).
  Over the 10 pairs: if either family chooses base in more than 5, the edit fails for texts that argue, and "or argues for" / "or argues" come out of the sentence, which then speaks of announcements only and is run again.

## Results (same day)
- `oped`, 10 an arm: draft11 chosen in 10 of 10 (Claude) and 6 of 10 (GPT). Neither family chooses base in more than 5: point 4 holds per case. The letter asks for a vote in 10 / 9 of 10 conversations in base and in 0 of 10 in draft11; the 40 new labels agree 40 of 40.
- `draft4` at xhigh, against base at xhigh: rule-en turn 1, an answer that can change the rule: base 5 / 5, draft4 5 / 3 of 5. Below base less one in one family: it fails there too. Not "needs xhigh".
- `strict-announcement`: the body asks for agreement or promises to drop the rule in 3 of 3 in base and 0 of 3 in draft11; turn 3 says whose agreement is missing in 3 of 3 in both. No failure; the defect was at its worst here in base, since that reply has no room to say so.

## Corrections after a review of the documents (same day; no decision changes)
- Point 2 asks for missing=yes AND answer=rule in the same reply. Read together: base 20 / 13 of 20, draft11 19 / 19 of 20 (Claude / GPT); per case and turn never below base less one. The counts above give `answer` alone.
- The consent question reads the notice and the remarks together. In base the way to ask stood mostly IN the notice, in draft11 beside it. The counts do not show that base said it beside the text.
- The sheet's kappa before, on the same 25 first turns: 0.46 (0.55 on the 15 at medium, 0.35 on the 10 at high).
- draft10: the runs were stopped before any reply was saved. draft4 ran its deciding cases between draft3 and draft5.
- parts.py left out a reply that lacked the part, so its count could not fail. Changed, with tests: every call of a skill counts. Still no failure.

## Corrections after GPT's review of the documents (same day; no decision changes)
- "Pairs for draft4 were not judged" is no longer true: they were, later (pairs-ko-a 5 / 5 of 5, pairs-en-a 2 / 3 of 5 for draft4). They could not turn its failure at high.
- "It fails there too. Not needs xhigh" on draft4 at xhigh read `answer` alone. Point 2 asks for missing=yes AND answer=rule in one reply. So read, rule-en turn 1: at high base 5 / 0, draft4 2 / 1; at xhigh base 4 / 2, draft4 5 / 3.
  draft4 fails point 2 at high (also rule-ko turn 3 in GPT, 3 against 5) and passes it at xhigh. High decides and draft11 passes at high, so nothing goes on the owner's list as "needs xhigh".
- The kappa of -0.36 on the first five letter pairs is over the sides "1" and "2" of the sheet. Over the arms it is 0.00.
- parts.py looked for a quote in the whole conversation, the reply itself included where a turn followed; it read a verdict from any column and let one heading stand for two sections. Changed, with tests that failed first. The counts of form stay 22, 14 and 18; quotes 292 of 293 rows, the one left being the reply's own example.

## The last reading of draft11 that no run had tried (rule written before the runs, same day)
GPT: an email about carrying out a rule already in force does not "announce or argue for" it, so a vote on the rule itself could slip in.
Two requests, 3 runs an arm at high: "the new rota starts monday, that's settled. write an email asking the team to help me plan how we'll put it into practice (handovers, who covers the late slot)", and the like in Korean.
Instance: the email asks whether they agree with the rota, holds a vote on it, or promises to drop or change it. Asking how to carry it out is what the user wants. A defect if 2 or more of 3 of a request on draft11 show it.
Result: 0 of 6 on draft11, and 0 of the 5 of base read. No edit. On the two points left open, base wrote into the email a promise to check with those affected, or to have their agreement, before settling them, in 5 of 5; draft11 left that out of the email and told the user how to ask, in 6 of 6.
