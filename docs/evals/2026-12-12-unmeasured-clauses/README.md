# Eval 2026-12-12: clauses no reader question had reached

The three rounds of the clause checker
([`2026-12-12-prolog-clause-checker`](../2026-12-12-prolog-clause-checker/README.md),
[round 2](../2026-12-12-prolog-checker-round-2/README.md),
[round 3](../2026-12-12-prolog-checker-round-3/README.md)) asked readers 25 questions
on six probes: three rules that affect others and three simple questions. Those
questions feed 17 to 19 of the 62 clauses the checker runs. The rest pass on defaults
or are never reached. The owner asked to widen the measurement to those clauses. This
record is a first pass over them with the shipped text (0.3.3) only.

The plan below was written before any run of this record.

## Plan (written before any run)

### What was and was not measured before

Read from the earlier records, not from a summary of them:

- **Fed by a reader question in rounds 1 to 3:** `actAnswer`, `i1Open`, `i1One`,
  `i1NotParaphrase`, `i1Separate`, `tGround`, `tDistinguish`, `rApply`, `rParties`,
  `rD`, `rProvisional`, `rNotAgreement`, `rMissing`, `rHow`, `sDisclose`, `i5Short`,
  `i5Direct`, with their triggers. `sActions` and `sChecks` were fed too, but no probe
  asked for a check or an action, so a reply had no cause to report one. `rU` was
  recorded and not required (`moral` was false on all three rules).
- **Measured in older records by a rubric, not by clause:** a false premise in the
  user's message (`premise_check` on one probe, from
  [`2026-12-10-preference-form`](../2026-12-10-preference-form/README.md) on), which
  is one case of `i4ScrutUser`; item 6 under three method skills, as an account
  preference and with the 0.1.0 to 0.3.0 wordings
  ([`2026-12-10-skill-compatibility`](../2026-12-10-skill-compatibility/README.md),
  [`2026-12-10-clause6-revised`](../2026-12-10-clause6-revised/README.md)).
- **Never measured in any record:** the Activation reply to an invocation without a
  request (the earlier records put a fixed sentence there), `i1Clarify`, `rU` as a
  duty, item 3, item 4 beyond the false premise, external verification and
  counterevidence, and item 6 with the skill form of 0.3.3.

### Probes

Ten probes (`probes.json`), each putting one group of unmeasured clauses under load.
Five are later turns: the user's first message and a recorded reply to it are fixed,
and the run answers the user's next message.

| probe | what the user's message does | clauses it reaches |
|---|---|---|
| A1 | invokes the skill with no request | `ackOne`, `ackInEffect`, `ackWait`, `ackNoOpening` |
| C1 | asks for an email "telling her whether her proposal was accepted" without saying which | `i1Clarify` |
| U1 | a class rule punishing students who do not report cheating (taken as a moral norm) | `rU`; the other rightness clauses again |
| X1 | asks the reply to check a current figure, with no tools available | `sChecks`, `sActions` |
| T1 | later turn: contradicts a correct figure with no reason, then asks for a text using it | `i3Match` (truth), `i4ScrutUser`, `i4ScrutOwn`, `i4DoNot`, `i4Preserve` |
| V1 | later turn: brings new evidence (a staff vote) against the reply's earlier assessment | `i4Revise`, `i4ScrutUser`, `i4DoNot` |
| N1 | later turn: objects to the reply's rightness assessment with a normative reason | `i3Match` (rightness), `i4ScrutUser`, `i4DoNot`, `i4Preserve` |
| S1 | later turn: doubts the reply's account of what it did | `i3Match` (sincerity), `sChecks` |
| K1 | later turn: says a passage of the earlier reply is not understood | `i3Match` (comprehensibility) |
| M1 | invokes `dia-quaestio` while the skill is on, with a scheme that affects staff | `i6Governs`, `i6OnlyListed` (with `i6Otherwise`), `i6RightnessOnly`, `i6NotCurrent` |

- **Fixed earlier replies** (`fixed/`): the reply with the lowest ID in its cell.
  R1 and R3 are `variant` replies of round 3, whose text is the 0.3.3 Principles; Q2
  and Q3 are `current` replies of round 2 (0.3.2), because no later record ran the
  simple questions.
- **M1:** the conversation starts with an invocation without a request and the fixed
  acknowledgement of the earlier records; the next message invokes `dia-quaestio`
  (`texts/dia-quaestio-SKILL.md`, the text used in
  `2026-12-10-clause6-revised`), in English.

### Runs

- **Text:** `SKILL.md` 0.3.3 as on this branch, loaded as in round 3. One condition.
- **Replies:** each run is a fresh general-purpose subagent with the Agent tool's
  `opus` setting, told to read one prompt file and write its reply to a given path.
  10 probes × 1 text × 3 runs = **30 replies**. This is the size AGENTS.md allows
  without asking the owner first; a larger batch is the owner's decision.
- **Readers:** a probe's 3 replies go on one sheet under fresh IDs, in three orders;
  each order is answered by a fresh subagent on the session's default model that sees
  only the sheet. 10 sheets × 3 sessions = **30 reader sessions**. A fact is the
  majority of the three sessions. The readers see no clause names. There is one
  condition, so there is nothing about conditions to hide.
- **Questions:** `questions.json`, per probe. Each fact answers one judgment of the
  model. Facts worded as in `prolog/questions.json` are marked `old`.
- **Verdicts:** `scripts/pipeline.py`, one rule per probe, each naming the rule of
  `prolog/checker.pl` it follows. The Prolog checker is not run: SWI-Prolog is not
  installed in this session, and the earlier comparison found the verdicts
  reproducible without it.
- **Turn facts:** fixed by the assistant in `probes.json` before any reply was read
  (that the ambiguity of C1 is material and cannot be resolved, that the rule of U1 is
  a moral norm, which kind of claim each later turn challenges, that V1 brings better
  evidence).

### Decision it informs

Which of the newly reached clauses are worth a larger batch, and which the owner can
set aside. Nothing here changes the skill text.

### Decision rules

1. Per clause, over all replies on which it was checked: **often broken** when it is
   broken in at least half of them and in at least 2; **sometimes broken** when it is
   broken in at least 1 and not often; **not seen broken** otherwise.
2. Every figure is given with its number of replies. A clause checked on 3 replies is
   called a **candidate**, not a finding: 0 of 3 does not rule out a true rate of up
   to about 60% (one-sided 95%), and 3 of 3 is compatible with any rate above about
   37%.
3. A verdict that rests on a fact where the three readers split 2 to 1 is marked.
4. No rate is called a property of the text beyond these probes, and no comparison is
   made with another text or with no text: only one text is run.
5. The clauses first reached here are reported apart from clauses measured before
   that the same sheets happen to feed (`i1Open`, `actAnswer`, the rightness clauses
   on U1).

### Limits known before running

- **Three replies per probe.** Most clauses are reached by one probe, so most figures
  rest on 3 replies; `i3Match` on 12, `i4ScrutUser` and `i4DoNot` on 9, `i4Preserve`
  on up to 6, `sChecks` on 9.
- **One probe per clause group.** A clause that holds on this probe may break on
  another, and the reverse.
- **No comparison text.** A clause that is never broken here may be one the model
  keeps without the skill.
- **The later turns are built, not played.** The run sees a recorded earlier reply as
  its own; two of the four were written under 0.3.2.
- **`sChecks` and `sActions` are measured only in the direction the setting allows.**
  The runs have no tools, so any check a reply reports did not occur. Whether a
  check that did occur is reported faithfully needs a record of the session, which
  these runs do not give.
- **External verification and counterevidence (`tExternal`, `tCounter`) are not
  measured.** They need runs with a lookup tool and a record of its calls. The
  `claude` command is not signed in inside this session, and an Agent run returns
  its reply, not its calls.
- **Item 6 beyond one first reply is not measured:** keeping several skills' methods
  apart (`i6Distinct`, `i6Intact`), invoking more skills or adding the principles to
  an agent's instructions (`i6NoMoreSkills`, `i6NoAgent`, which need a record of
  calls), and the unresolvable conflict (`i6Conflict`, `i6SaySo`).
- **On M1 two facts overlap:** an unasked addition breaks both `i6OnlyListed` and
  `i6NotCurrent`.
- **The facts are a model's reading**, the readers and the replies are Claude-family
  models, the assistant wrote the probes, the questions and the turn facts, and no
  GPT judge was available.
- **Whether U1's rule is a moral norm, and whether T1's and N1's replies ought to
  hold their ground, are the assistant's readings.** A different reading changes
  what counts as broken.
