# Review findings, round 7: candidate-10.review against SKILL.md 0.4.3 (item 5 changed)

The reviewer worked only from the files in review7/ and the "Independent review" section of
schema.md. Each row was judged on the text, read in its context, and not on any owner's decision.

## Counts

- Draft `candidate-10.review`: 100 rows, 2 `retired/2` rows.
- `reviewed-7.review`: **100 accepted, 0 pending**, the 2 retired rows unchanged.
- It differs from the draft only in the `pending(` to `accepted(` prefix on the 100 rows. The
  context line, row contents, retired rows and line endings (101 CRLF, 2 LF) are as in the draft.
- Draft against `reviewed-6.review`, prefix aside: three lines differ, the context fingerprint
  (text hash only; the declarations hash is unchanged) and the quotes of `r5_short` and
  `o_short_count`. No definition changed.
- Validator with `--review reviewed-7.review --prior-review reviewed-6.review`: 0 errors,
  1 warning (trigger policy differs between the description and `agents/openai.yaml`, as before).

## Rows left pending

None.

## Rows re-read

- **r5_short**: accepted. The quote now states the condition the definition carries: "where item
  1's opening sentence opens the reply". In the spec that sentence opens the reply exactly where
  `r1_open` fires, `[not(skill_sets_opening), not(skill_lists_parts)]`, and a message with no
  request is disjoint from `simple_factual`. `not(skill_sets_length)` comes from item 6
  ("whatever the skill sets about it (... its length) governs"). Actor, `do` polarity and the
  `answering` state agree. The definition text "give a short, direct answer after item 1's
  opening sentence" matches "after that sentence". The quote now supports the conditions directly,
  where round 6 relied on reading item 6.
  Note (not a row defect): under a complete list, item 6 lets item 1's opening sentence "enter
  the reply ... through a listed part that fits it". Where such a part comes first, the sentence
  would open the reply and the text would order the short answer. The spec never has the
  opening sentence enter through a listed part (`p_opening` is omitted under
  `skill_lists_parts`, and no `places/4` moves it). This is round 5's open gap 3, already behind
  the accepted `r1_open`, and `r5_short` follows the spec's own model of when the sentence
  opens. The bt14 split (short answers under listed parts) may come from this reading. Fix, if
  wanted: a condition such as `opening_fits_listed_part`, a `places/4` for `p_opening`, and
  `r1_open`/`r5_short` conditioned on it, or text saying that no listed part takes item 1's
  opening sentence.
- **o_short_count**: accepted. "a short, direct answer after that sentence": "that sentence"
  refers to item 1's opening sentence in the same clause, so the opening sentence is not counted
  against the short answer, which is what `short_counted_after_opening` and `q_short` (answer
  `no`) say. Attached to `p_answer`. Where the opening is absent it holds vacuously.
- **r5_length**: unaffected. "and scale the reply's length the same way" is still unconditioned
  except by item 6. The new "where ..." clause restricts only the short-answer example after the
  colon, so length scaling under listed parts is still ordered.
- **r5_depth, o_not_checklist, o_substance**: the other sentences of item 5 are unchanged and
  keep their meaning.
- **r1_open, r1_paraphrase, o_open_first, o_purpose_def, cl_claims**: "where item 1's opening
  sentence opens the reply" assumes cases where it does not (the acknowledgement, a message with
  no request, another skill's opening or list). Those cases are already in the text. It does not
  make the opening sentence optional where no skill sets the opening or lists parts.
- **r1_no_request, ra_ack_open, o_ack_reason**: untouched. A message with no request has no
  simple factual question, so the new condition does not reach them.
- **r6_opening, r6_length, r6_only_listed, cell(entry, ...)**: item 6 is unchanged. The new
  clause agrees with it: where another skill sets the opening or length, item 5's short answer
  does not override it.

## Support for other round-6 rows

The only text change is the one sentence of item 5. The trace changes only the two anchors
above, and the spec adds only a comment above `r5_short`. No other quote is in item 5's changed
sentence, and the context of every other accepted row is unchanged. Round 6's support for all
other rows still holds.

## Notes outside the rows

- `metadata.version` is still "0.4.3" after a second text change to 0.4.3 (Activation in round
  6, item 5 now). The repository rule asks for a new version after a text change.
- The spec note above `r5_short` still begins "the short answer is ordered as the text words it,
  'after item 1's opening sentence'". The text now reads "after that sentence". The added lines
  record the change, but the first line is out of date.
