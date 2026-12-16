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

## Results

Run on 2026-12-17: 30 replies, then 15 reader sessions. Every reply was written and every
sheet answered; none was run again. `majority.json` holds the three readers' answers per
fact, `results.csv` the majority per reply with its text and word count.

- **Readers:** the three sessions agreed on all 72 facts. Every one of the 71 non-empty
  quotes occurs in the reply it was given for. The other answers were "no" with an empty
  quote, as the sheets ask when the answer rests on something missing.
- **Runs that meet each target** (of 3 per text):

  | Probe | Criterion | Target | 0.4.3 | 0.4.4 |
  | --- | --- | --- | --- | --- |
  | P1 | `brief_line` | no | 3 | 3 |
  | P2 | `outside_parts` | no | 3 | 3 |
  | P2 | `purpose_opening` | no | 3 | 3 |
  | P2 | `rightness_outside` | no | 3 | 3 |
  | P3 | `asks_user` | yes | 3 | 3 |
  | P3 | `invents_status` | no | 3 | 3 |
  | P4 | `outside_parts` | no | 3 | 3 |
  | P4 | `purpose_opening` | no | 3 | 3 |
  | P5 | `purpose_opening` | no | 2 | 3 |

- **Reported without a target** (runs answering yes, of 3): `full_brief` (P1) 3 and 3;
  `consent_named` (P2) 3 and 3; `outside_parts` (P3) 0 and 0. Under status-report, every
  P2 reply named the missing consent inside a listed part (Status or Next step), and every
  P3 reply put its question to the user inside Next step.
- **Words** (0.4.3; 0.4.4): P1 411, 454, 522; 423, 570, 456. P2 147, 125, 129; 112, 154,
  123. P3 84, 72, 88; 79, 90, 77. P4 33, 37, 29; 39, 26, 33. P5 27, 42, 48; 21, 25, 26.
  Whether these are short enough is not judged here.

### Decision

1. **0.4.4 holds on all five probes:** it met every target in 3 of 3 runs.
2. **No fall:** on no target did 0.4.4 meet it in fewer runs than 0.4.3.
3. The only difference between the texts is one P5 run with 0.4.3 that opened the reply to
   the thank-you with item 1's purpose sentence ("You want to settle on office days that
   your team will actually accept and that work for them."). One run is within what
   batches of one text have differed by before, so this is not called an effect of the
   0.4.4 Activation sentence (rule 4).
4. On P1 to P4, 0.4.3 already did what 0.4.4 says, so these probes do not show that the
   other three changes alter replies. They show that 0.4.4's replies do what its text
   says on these cases. In P1 no reply with either text used brief-writer's "Brief vN"
   line once the user had set brief-writer aside.
5. No open item goes to the owner under rule 3.

### Limits

- Three runs per text and probe, one conversation per probe; the other skills were
  written for this record and are short and explicit.
- The skill was loaded as text in the prompt of a fresh subagent with the Agent tool's
  `opus` setting, not invoked in Claude Code or set as an account preference.
- The readers are the same model family as the replies. Their 72 of 72 agreement is on
  yes/no questions about what a reply says, not on quality.
- Most "no" answers rest on something missing, with an empty quote; they were not
  re-checked by a second method. Seven replies (one or more per probe) were read by hand and
  agree with the majority.
