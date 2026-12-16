# Record 2026-12-16: the 0.4.4 Principles and Activation

The owner asked for this work (2026-12-16): first to settle the definition D3 in the
text, then "남은 것들 모두 진행" (carry out everything left open, and whatever new comes up,
then commit, push and merge). Four sentences of the text change, three in the Principles
and one in the Activation section. `texts/principles-0.4.4.txt` is the new Principles. It
replaces the released 0.4.3, whose Principles equal `texts/principles-0.4.2.txt`.

The work ran on drafts numbered 0.4.3 while another change released 0.4.3 on `main`. That
release only dropped "and measured" from the Activation section's reason clause. The
drafts kept "were written and measured as an instruction"; 0.4.4 takes the released
wording, and the spec's review was renewed for it (round 8).

Like [`2026-12-16-principles-0.4.2`](../2026-12-16-principles-0.4.2/README.md), this
record measures how the text reads, not how a model replies with it. No reply was
generated and nothing was scored. Do not read it as showing that replies improve.

## Changes (against released 0.4.3)

1. **Item 6, when a skill is in use again (D3).** The owner's definition: a skill the user
   stopped or set aside does not come back into use.
   - 0.4.2: "and afterwards for each message from the user that its text says how to handle."
   - 0.4.4: "and, after its work is delivered, for each message from the user that its text
     says how to handle, unless the user has stopped it or set it aside."
2. **Item 6, what a complete list of parts keeps out.**
   - 0.4.2: "so a demand of these principles, item 1's opening sentence among them, enters
     the reply only through a listed part that fits it"
   - 0.4.4: "so what these principles add to the reply as content of its own (item 1's
     opening sentence, the normative rightness assessment of item 2 with its (U) question and
     the missing consent, and the disclosure) enters the reply only through a listed part
     that fits it"
3. **Item 5, the short answer.**
   - 0.4.2: "a simple factual question gets a short, direct answer after item 1's opening
     sentence."
   - 0.4.4: "where item 1's opening sentence opens the reply, a simple factual question gets
     a short, direct answer after that sentence."
4. **Activation, a later message with no request (D2).** Added after the sentence on the
   bare invocation: "Leave it out, too, of the reply to any later message that carries no
   request, such as a thank-you."

The spec (`spec/spec.pl`, traced by `spec/trace.pl`) changed with them, and in three
places without a text change:

- The short answer is ordered only where item 1's opening sentence opens the reply (owner,
  2026-12-16: open item 3 of the 0.4.2 record).
- Where another skill lists its parts and none fits the rightness assessment or the
  disclosure, but the method has a place for it, it goes to that place and is no longer
  forbidden (`r6_*_out`). The 1.16.3 back-translation found this gap; the parts already had it.
- The definitions of the listed-parts rule and table now name the same contents as the text
  (independent review, round 5).

## How the changes were found

Each change came from a reading the previous text left open. Readers are fresh subagents
on the session's default model, given only an input file with the SKILL.md and questions
generated from the spec by skillspec 1.16.4. They write their answer lines to a file.
`compare.py` checks the answers against the spec's key, and `sortmm.py` sorts the
mismatches by action and condition. The owner allowed parallel readers for this work.
Each folder under `back-translation/` holds the inputs, answers, key, comparison and hashes
of one run.

| Run | Text | Questions | Readers | What it showed |
|---|---|---|---|---|
| `bt8` | 0.4.2 | 344 state questions new after the short-answer decision | 1 | 25 of 688 fields, all the known vocabulary |
| `bt9` | change 1 | all 1,085 (tables 41, parts 142, state 902 in three batches) | 2 per batch | D3 read as the owner defines it (tables 0 and 0 of 41). The state batches gave batch-specific readings; see the probe |
| `bt9/probe` | change 1 | 127 contested state questions | 3 fresh | Matched the spec on the purpose sentence, the paraphrase ban, idle prohibitions and the method's place. All three left out seeking clarification and preserving a disagreement under a complete list |
| `bt10` | change 1, spec restricting those two | 23 new state questions; then a 40-question scope probe | 1; 3 | The scope split 2–1 on clarification, preserving a disagreement and separating explicit from inferred requirements. So it was a text gap, the spec restriction was withdrawn, and change 2 was written |
| `bt11` | change 2 without "(U) question and the missing consent" | 490 listed-parts state questions, parts, scope probe | 2, 2, 3 | Scope: every reader gave all eight demands. Parts: both readers kept (U) and the missing consent as parts of their own where the method has a place for the assessment (19 of 19). This was new, so (U) and consent were named |
| `bt12` | change 2 | parts, scope probe | 2, 2 | Parts back to the known vocabulary only. Scope as in `bt11` |
| `bt13` | change 2 | tables and method | 1 | 0 of 41 |
| `bt14` | changes 1, 2 and 4 | tables, all no-request state questions, 40 listed-parts ones | 2 | Tables 0. Both readers now write the purpose sentence as never given for a message with no request. Both gave the short answer under listed parts in 7 of 7, against 4 earlier sessions that did not; this led to change 3 |
| `bt15` | changes 1 to 4 | 179 simple-question state questions | 2 | Short answer as the spec in all 159 + 23 questions, for both readers |

Mismatches that remain in the last runs are of kinds already recorded:

- "Does not enter" is not written as a prohibition.
- Content placed in a listed part or in the method's place is not counted as given, or as a
  part of its own.
- Prohibitions that are idle in the case asked are left out (no disagreement to settle,
  no request to paraphrase).
- Under a complete list, one reader in some sessions forbade opening with a paraphrase.
  The spec leaves that to the list's completeness (independent review, round 5).

## Independent review of the spec

- Round 5: a fresh reviewer read all 100 rows against the draft with changes 1 and 2. It
  accepted 96 and left 4 pending (`spec/review-findings-5.md`).
- The fixes: the listed-parts definitions were narrowed, the paraphrase rule went back to
  the conditions round 4 accepted, and D2 was bound in the Activation section (change 4).
- Round 6: another reviewer accepted all 100 rows (`review-findings-6.md`).
- Round 7: after change 3, a third reviewer accepted all 100 again (`review-findings-7.md`).
- Round 8: after the released wording of the Activation reason was taken in, a fourth
  reviewer accepted all 100 again (`review-findings-8.md`).
- `spec/spec.review` is that review. The validator with it reports 0 errors and the
  intended trigger-policy warning (D1).

Notes the reviewers left open, where the text itself does not settle the case:

- Whether item 1's opening sentence can enter through a fitting listed part. The spec has no
  route for it.
- The order of parts when the skill sets an order.
- A stopped skill that the user invokes again.
- "direct" under a skill that sets the opening.
- Where clarification and the other unrestricted demands go when a complete list has no
  part for them.
- The notes standing from rounds 1 to 4.

## Limits

- Text reading only. The questions name the spec's conditions, so a result shows whether the
  text states each rule. It does not show how a model sorts a real message or what it writes.
- One model. Readers of the same model disagreed between sessions on the same kind of
  question, which is why contested kinds were asked again of three fresh readers before they
  were sorted. A kind was taken as a gap only when the readers' answers were consistent within
  each session.
- Not every question was asked again after the last change. Each re-check took the questions
  the change touches. The readers read the drafts' Activation reason ("were written and
  measured"), not the released one; the reason clause binds no act.
