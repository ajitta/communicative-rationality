# Review findings, round 8: candidate-11.review against SKILL.md 0.4.4 (Activation reason changed)

The reviewer worked only from the files in review8/ and the "Independent review" section of
schema.md. Each row was judged on the text, read in its context, and not on any owner's decision.

## Counts

- Draft `candidate-11.review`: 100 rows, 2 `retired/2` rows.
- `reviewed-8.review`: **100 accepted, 0 pending**, the 2 retired rows unchanged.
- It differs from the draft only in the `pending(` to `accepted(` prefix on the 100 rows (checked
  byte by byte). The context line, row contents, retired rows and line endings are as in the draft.
- Draft against `reviewed-7.review`, prefix aside: two lines differ, the context fingerprint (text
  hash only; the declarations hash is unchanged) and the second quote of `o_every_reply`. No
  definition changed. A draft regenerated with `review_draft` from spec.pl, trace.pl and SKILL.md
  equals the 101 non-retired lines of the candidate.
- Validator with `--review reviewed-8.review --prior-review reviewed-7.review`: 0 errors,
  1 warning (trigger policy differs between the description and `agents/openai.yaml`, as before).

## Rows left pending

None.

## Rows re-read

- **o_every_reply**: accepted. The first quote, "apply the Principles below to every reply in this
  conversation", read in its sentence ("From the message that invokes this skill until the user
  says to stop, ..."), carries the obligation `principles_hold_for_every_reply_until_stop`: actor
  the replier, scope `all`, no exception other than the user's stop. The second quote is now
  "because they are written as an instruction that holds for every response, not for one reply".
  It is a reason clause, but it restates the scope ("every response, not for one reply") and
  points at the Principles' own wording ("Follow ... in every response"), which is true of the
  text. Dropping "and measured" removes a claim about records from the reason; it neither
  narrows nor reverses the obligation. `q_every` (answer `yes`) still follows from the text.
- **ra_until**: accepted. Its quote ends before the changed clause; the clause after it is still
  a reason for, not a qualification of, the every-reply rule.
- **cl_rest**: accepted. Both quotes (description and Activation) are unchanged; the stop
  condition is untouched.
- **ra_answer, ra_ack, ra_ack_open, ra_ack_wait, o_ack_one, o_ack_reason, r1_no_request**:
  accepted. Their quotes are in the later sentences of the Activation section, which did not
  change. The new reason clause adds no condition that would reach the acknowledgement, its
  exemption from item 1's opening, or the later message with no request.
- **cl_by_name**: accepted. The description is unchanged.

## Support for other round-7 rows

The only text change is the reason clause of the Activation section's first sentence (the version
line aside). The trace changes only the `o_every_reply` anchor; the spec changes only the version
and comments. No other row quotes the changed clause, and it neither qualifies nor reverses any
sentence of the Principles, so round 7's support for every other row still holds.

## Notes outside the rows

- Round 7's two notes are resolved: `metadata.version` is now "0.4.4", and the spec note above
  `r5_short` now records both wordings ("0.4.2 worded it ...; 0.4.3 says ...").
- The spec's version notes do not match `changes.diff`. Line 10 says "0.4.3 (released by another
  change): the Activation reason no longer says 'measured'", but the 0.4.3 text reviewed in round
  7 still said "written and measured"; the word is dropped in 0.4.4. Line 11 says "0.4.4: items 5
  and 6 and the Activation section changed", but since round 7 only the Activation section
  changed (item 6 changed in 0.4.2, item 5 in 0.4.3). If line 10 refers to a release outside this
  folder, saying so would avoid the misreading; otherwise fix both lines to name what each
  version changed.
- The header (lines 3-9) still calls items 1-6 "the measured text" and names principles-0.3.4 as
  the byte-for-byte constraint, which items 5 and 6 no longer meet after 0.4.2 and 0.4.3. Not a
  row defect.
