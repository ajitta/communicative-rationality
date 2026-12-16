# Review findings, round 6: candidate-9.review against SKILL.md 0.4.3 (changed)

The reviewer worked only from the files in review6/ and the "Independent review" section of
schema.md. Each row was judged on the text, read in its context, and not on any owner's decision.

## Counts

- Draft `candidate-9.review`: 100 rows, 2 `retired/2` rows.
- `reviewed-6.review`: **100 accepted, 0 pending**, the 2 retired rows unchanged.
- It differs from the draft only in the `pending(` to `accepted(` prefix. The context line, row
  contents, retired rows and line endings (101 CRLF, 2 LF) are byte for byte as in the draft.
- Validator with `--review reviewed-6.review`: 0 errors, 1 warning (trigger policy differs
  between the description and `agents/openai.yaml`, as before).
- With `--prior-review reviewed-5.review` added, the validator reports one error: reviewed-5
  itself still has its 4 pending rows. No historical ID is reported as missing.

## Rows left pending

None.

## The four rows pending in round 5

- **r6_only_listed**: resolved. `text(add_demand_outside_listed_parts)` now reads "let content
  the Principles add of their own (item 1's opening sentence, the rightness assessment with its
  (U) question and the missing consent, the disclosure) enter the reply other than through a
  listed part that fits it". This is the round-5 fix word for word. It matches the quote's three
  named contents. Clarification, the explicit-versus-inferred distinction and a preserved
  disagreement are no longer covered. Condition (`skill_lists_parts`) and polarity (a
  restriction, not a duty to fill a part) agree with "enters the reply only through".
- **cell(entry,[listed,no_part_fits]) -> left_out**: resolved. `text(entry)`, `text(a_part_fits)`
  and `text(no_part_fits)` now speak of "content the Principles add of their own" and "that
  content". "and otherwise does not enter it" therefore no longer keeps a clarifying question
  out, and no longer conflicts with `r1_clarify`. The other three entry cells were re-read under
  the narrowed definitions. They still hold, because narrowing the subject does not change their
  outcomes.
- **r1_no_request** (D2): resolved by the text. Activation now adds "Leave it out, too, of the
  reply to any later message that carries no request, such as a thank-you." The anchor is that
  sentence. "it" refers to item 1's opening sentence in the sentence before it. "too" extends
  the bare-invocation exemption, and "any later message" puts it in `answering` (reached by
  `t_noreq_late` and `t_next`). The case in round 5, a thank-you after a request has been made,
  is now named in the text. Condition `message_has_no_request` ("a thank-you, say"), the forbid
  polarity and the override of `r1_open` all match.
- **r1_paraphrase**: resolved. The conditions `[not(skill_sets_opening), not(skill_lists_parts)]`
  are restored, as round 4 accepted and round 5 suggested. "not a paraphrase of the request
  itself" now qualifies item 1's opening sentence only where that sentence is ordered.

## Accepted rows touched by the context change

- **Activation rows** (`o_ack_reason`, `o_ack_one`, `ra_ack`, `ra_ack_open`, `ra_ack_wait`,
  `ra_answer`, `o_every_reply`, `cl_rest`): the new sentence comes after "that reply ... because
  there is no request yet ...". It does not change what "that reply" refers to, and it does not
  change the acknowledgement's one sentence or its reason. `o_every_reply` still holds: the new
  sentence leaves out a single part, and the Principles still apply to that reply.
- **r1_open, r5_short, o_short_count, cl_claims**: unaffected. `r1_no_request` overrides
  `r1_open` only on a message with no request. `message_has_no_request` is disjoint from
  `simple_factual`.
- **r6_rightness_out, r6_u_out, r6_consent_out, r6_disclosure_out, o_list_complete,
  o_rightness_fit**: the narrowed entry definitions name exactly the contents these rows
  restrict, so their support is unchanged.
- **r1_clarify, r1_separate, r4_preserve**: no longer caught by `r6_only_listed` or by the entry
  table, which agrees with their unconditioned form. Round 5's gap 2 still stands: where such a
  demand goes under a complete list when no listed part takes it is not modelled.

## Notes outside the rows

- `metadata.version` is still "0.4.3", although the Activation text changed. The repository rule
  asks for a new version after a text change. The changed sentence also calls for a
  back-translation.
- The spec's design note above `r1_open` still says "The text is unchanged; this is how it
  reads". The new Activation sentence makes this stale. The note added above `r1_no_request`
  records the change.
- Round 5's other gaps (items 3 to 7: the purpose sentence through a fitting listed part, the
  order of parts, re-invoking a stopped skill, "direct" in item 5, and the older items) are
  untouched by these changes.
