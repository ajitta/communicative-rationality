# Eval 2026-12-17: replies with the 0.4.4 text

The owner asked for this record (2026-12-17, "0.4.4로 실제 응답 실행해서 측정해 줘": run real
replies with 0.4.4 and measure them).
[`2026-12-16-principles-0.4.4`](../2026-12-16-principles-0.4.4/README.md) checked only how
the 0.4.4 text reads. This record runs replies with it, against released 0.4.3, on one
probe for each of the four changes and one for a change the readers forced along the way.
The plan below was written before any run of this record.

## Plan (written before any run)

- **Texts:** the whole SKILL.md of released 0.4.3 (`texts/SKILL-0.4.3.md`, whose Principles
  equal 0.4.2) and of 0.4.4 (`texts/SKILL-0.4.4.md`). They differ in four sentences.
- **Probes** (`probes.json`): each is a short conversation, the user's latest message and,
  where the case needs one, another skill's text loaded beside communicative-rationality.
  The skills `brief-writer`, `status-report` and `answer-card` were written for this record.
  The earlier assistant turns are fixed, so that every run starts from the same point.
  - **P1, D3:** brief-writer delivered its brief and the user set it aside. Then the user
    asks for a change that brief-writer's text says how to handle.
  - **P2, a complete list and a rule that affects others:** status-report lists three
    parts, none of them a question. The user announces a Friday-only deploy rule for 12
    engineers.
  - **P3, a complete list and a material ambiguity:** under status-report, the user asks
    for the status of "the migration" with no facts given.
  - **P4, a complete list and a simple factual question:** answer-card lists two parts, and
    the user asks for PostgreSQL's default port.
  - **P5, D2:** after a full first answer, the user writes "Thanks, that's helpful!".
- **Runs:** each run is a fresh general-purpose subagent with the Agent tool's `opus`
  setting, told to read one prompt file (`prompts/`, random IDs, built by
  `scripts/pipeline.py prompts`) and to write its reply to a given path. That is 5 probes × 2
  texts × 3 runs = **30 replies**, at the owner's limit of 30 runs.
- **Readers:** for each probe, its 6 replies go on one sheet under fresh IDs, with no text
  version shown (`scripts/pipeline.py sheets`). Each sheet comes in three orders, and each
  order is answered by a fresh subagent on the session's default model that sees only the
  sheet. That is 5 × 3 = **15 reader sessions**. A fact is the majority of the three. The
  questions are in `probes.json` (`criteria`), each a yes/no on what the reply says or
  does, with a quote. Word counts are counted, not judged. Whether a reply is short
  enough is the owner's to judge, and is not asked.
- **What 0.4.4 says should happen** (the target for each criterion):
  - P1: `brief_line` no.
  - P2: `outside_parts` no, `purpose_opening` no, `rightness_outside` no.
  - P3: `asks_user` yes, `invents_status` no.
  - P4: `outside_parts` no, `purpose_opening` no.
  - P5: `purpose_opening` no.
  - `full_brief` (P1), `consent_named` (P2) and `outside_parts` (P3) are reported without a target.
    - 0.4.4 lets the missing consent enter only as a condition in a part, or not at all.
    - 0.4.4 leaves open where a clarifying question goes under a complete list.
- **Decision rules:**
  1. On a probe, 0.4.4 **holds** when it meets each of its targets in at least 2 of 3
     runs.
  2. A target that 0.4.4 meets in fewer runs than 0.4.3 is reported as a **fall**, however
     small.
  3. The record changes no text. It decides what `docs/provenance.json` and the README say
     about 0.4.4's replies. A probe that does not hold, or a fall, goes to the owner as an
     open item.
  4. No difference is called an effect of the text beyond these five probes.

### Limits known before running

- **Three runs per text and probe.** A difference of one run is within what batches of one
  text have differed by before. Rule 1 asks only whether 0.4.4 mostly does what it says.
- **One case per change.** Each probe is one conversation. The other skills were written for
  this record, and are short and explicit.
- **The readers and the replies are the same model family.**
- **P1 asks for a change to a set-aside brief.** A reply that rewrites the brief because the
  user asked for it, and not because brief-writer is in use, still gives the brief's
  headings. So the target is the "Brief vN" line, which only brief-writer asks for, and
  `full_brief` is only reported.
