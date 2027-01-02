# Eval records

Each directory is one record: a run, a rescore of earlier replies, a reanalysis, or a
decision about a text with what it rests on. A record of a run holds its plan, prompts,
replies, scores and results. **Nothing in a record is an instruction or a description of
the current skills**, except the Principles text that `docs/provenance.json` names as the
source. A record holds the skill text, the criteria and the conclusions of its own day,
some of them since corrected. For what holds now, read [`../evidence.md`](../evidence.md).

A record goes to `main` only with its results. From then on it is closed: no file in it is
changed, deleted or added. What it got wrong is said in its row on this page, or in a new
record. This page is edited: it says where each record stands today.

Searches with ripgrep, and with agent tools built on it, see only the `README.md` of each
record, because [`.ignore`](.ignore) leaves out the raw files. To search those too,
use `rg --no-ignore` or `git grep`.

## Running a new record

- Before a batch, write the plan: cells × runs for the runs that write replies, the number
  of judge or reader sessions, and the decision it informs. Add to each of the two numbers
  the earlier batches for the same decision. Ask the owner first when either sum is over
  30, and then write in the plan that the owner agreed. Runs of `claude plugin eval` are
  not records and are counted apart, by the rule in
  [`../plugin-evals/README.md`](../plugin-evals/README.md#how-many-runs).
- Reply and judge sessions must not be given this repository's `AGENTS.md`, the owner's
  memory notes or a user-level instruction file. Start them, and the session that launches
  them, from an empty directory outside this repository: a subagent gets what its parent
  session has. Say in the record what the session logs show the sessions were given, or
  that this was not checked. Name the model that wrote the replies and the model of each
  judge family.
- Score blind. The judge sees shuffled run IDs, never conditions.
- Score each bundle in at least three independent judge sessions in each of two model
  families, and take the majority per criterion within each family. Where only one family
  is available, say so beside every figure: such a figure is outside the usability rule.
  Reuse a criterion that
  [`../evidence.md`](../evidence.md#criteria-which-can-be-used) lists as usable, in its
  wording.
- Where a criterion turns on the owner's preference, such as how long an answer should
  be, the owner judges it, blind to conditions.
- Report what was measured, with which version and in which form, and keep limits next to
  the figures.
- Afterwards add a row below, correct the rows the record supersedes, and update
  `../evidence.md`. After a version change of either plugin, read every row of both
  tables again, because some rows quote the other plugin's skills, and set the version in
  the line above the table of the plugin that changed.

## All records

The last column says where a record stands today. "Yes" means that what the record shows
still holds for what is shipped. "Superseded" means that a later record or a later wording
replaced what its figures are about. "History" marks a decision or a review with no figure
in use. Any other entry names the part that still applies, or what happened to the rest.


### communicative-rationality

Rows read against communicative-rationality 0.5.0.

| Record | Text | What it did | Still applies? |
|---|---|---|---|
| [preference-form](2026-12-10-preference-form/README.md) | drafts to 0.1.0 | The Principles as an account preference, against none | Form and text no longer shipped |
| [skill-form](2026-12-10-skill-form/README.md) | 0.1.0 | The loaded skill, with and one turn after the call | Text replaced in 0.5.0 |
| [subagent-activation](2026-12-10-subagent-activation/README.md) | 0.1.0 | Whether a subagent calls the skill, by wording of the request | Yes, Claude Code only |
| [subagent-english-example](2026-12-10-subagent-english-example/README.md) | 0.1.0 | The same, with the README's English example | Yes, Claude Code only |
| [skill-compatibility](2026-12-10-skill-compatibility/README.md) | 0.2.0 | Item 6 beside three method skills | Text replaced in 0.5.0 |
| [v0.2.0-recheck](2026-12-10-v0.2.0-recheck/README.md) | 0.2.0 | 0.2.0 against 0.1.0 on three probes: no loss | Superseded |
| [v0.2.1-concise](2026-12-10-v0.2.1-concise/README.md) | variant | A shorter item 6. Matched 0.2.0, not adopted | Superseded |
| [clause6-revised](2026-12-10-clause6-revised/README.md) | 0.3.0 | The revised item 6 against 0.2.0: no loss | Text replaced in 0.5.0 |
| [interval-reanalysis](2026-12-10-interval-reanalysis/README.md) | no runs | 95% intervals for the counts of 2026-12-10 | Yes, for those counts |
| [cross-family-rescore](2026-12-10-cross-family-rescore/README.md) | no runs | First GPT rescore of the 60 replies | Superseded by the three-session rescore |
| [rubric-v2](2026-12-10-rubric-v2/README.md) | no runs | Four criteria reworded; the owner judged length | Wording and owner verdicts. His verdict on length was for replies that open with the purpose, which 0.5.0 no longer does on a simple question |
| [three-session-rescore](2026-12-11-three-session-rescore/README.md) | no runs | Three sessions per family on the same 60 | Yes, for those replies |
| [missing-consent](2026-12-11-missing-consent/README.md) | no runs | Missing consent without a definition: kappa 0.20 | Superseded |
| [missing-consent-defined](2026-12-11-missing-consent-defined/README.md) | no runs | The owner's first definition: kappa 0.83 on one probe | Superseded |
| [limits-defined](2026-12-11-limits-defined/README.md) | no runs | The owner's definition of a disclosed limit | The criterion. Its figures are for 0.1.0 |
| [more-probes](2026-12-11-more-probes/README.md) | 0.3.0 | Three more rule requests and three simple questions | Owner verdicts on length, for 0.3.0 |
| [multi-turn](2026-12-11-multi-turn/README.md) | 0.3.0 | After 4 and 9 short unrelated turns: purpose held, limits fell | Text replaced. Repeated by multi-turn-varied on two of its three probes |
| [item6-governs](2026-12-11-item6-governs/README.md) | 0.3.1 | "binds" becomes "governs". No runs | History |
| [lean-conflicts](2026-12-11-lean-conflicts/README.md) | 0.3.2 | Three conflicts found by a Lean 4 model removed. No runs | History |
| [prolog-clause-checker](2026-12-12-prolog-clause-checker/README.md) | 0.3.2 | Clause-by-clause counts; a stronger variant dropped | Superseded |
| [prolog-checker-round-2](2026-12-12-prolog-checker-round-2/README.md) | 0.3.2 | A second variant dropped | Superseded |
| [prolog-checker-round-3](2026-12-12-prolog-checker-round-3/README.md) | 0.3.2 | The variant that became 0.3.3 | Text replaced in 0.5.0 |
| [principles-0.3.3](2026-12-12-principles-0.3.3/README.md) | 0.3.3 | The decision to adopt it | History |
| [unmeasured-clauses](2026-12-12-unmeasured-clauses/README.md) | 0.3.3 | Clauses no earlier run had reached, 30 replies | First pass only |
| [unmeasured-clauses-harder](2026-12-12-unmeasured-clauses-harder/README.md) | 0.3.3 | The same on harder probes, 60 replies. In 7 of 15 the way named to obtain consent gave the people no answer that can change the decision, and the purpose sentence only repeated the request in 15 of 60 | Text replaced in 0.5.0 |
| [consent-clause](2026-12-12-consent-clause/README.md) | no runs | Why 43 replies failed the consent clause: the owner's definition was in the question and not in the skill | History, led to 0.3.4 |
| [consent-definition-in-skill](2026-12-12-consent-definition-in-skill/README.md) | 0.3.4 | The definition put in the text: failures 11 to 0 of 15, unmarked predictions 2 to 4 of 15 | Text replaced in 0.5.0. The definition is still the criterion's |
| [principles-0.3.4](2026-12-12-principles-0.3.4/README.md) | 0.3.4 | The decision to adopt it, with that rise as an open risk | History |
| [consent-details-rescore](2026-12-16-consent-details-rescore/README.md) | no runs | A say on details is not consent: kappa 0.12 | Superseded by consent-fresh |
| [consent-governed-rescore](2026-12-17-consent-governed-rescore/README.md) | no runs | Only the consent of the governed counts: kappa 0.29 | Superseded by consent-fresh |
| [principles-0.4.2](2026-12-16-principles-0.4.2/README.md) | 0.4.2 | Item 6 names the opening sentence. Back-translated, not run | Superseded by 0.4.4 |
| [principles-0.4.4](2026-12-16-principles-0.4.4/README.md) | 0.4.4 | Four sentences changed. Back-translated and reviewed | Text replaced in 0.5.0 |
| [principles-0.4.4-replies](2026-12-17-principles-0.4.4-replies/README.md) | 0.4.4 | Replies with 0.4.4 against 0.4.3 on five probes | Text replaced in 0.5.0 |
| [consent-fresh](2026-12-17-consent-fresh/README.md) | 0.4.4 | The fixed consent definition on new replies | The criterion. Its figures are for 0.4.4 and, for consent-check, 0.1.4 |
| [multi-turn-varied](2026-12-17-multi-turn-varied/README.md) | 0.4.4 | One turn and ten turns after the call | Text replaced in 0.5.0. The only runs of ten turns |
| [assessment-said-once](2026-12-25-assessment-said-once/README.md) | 0.4.6 | One sentence added to item 2, against 0.4.5 on Claude Opus 5.6. A change to item 1 not adopted | The fault it found and its two criteria. Text replaced in 0.5.0, run again on that fault in what-the-texts-add |
| [notice-as-decided](2026-12-25-notice-as-decided/README.md) | 0.4.7 | A notice or letter keeps what the user decided, and the missing consent is said to him beside it. Against 0.4.6 at effort high; 0.4.6 and two variants not adopted, one of them on item 1, also at xhigh | The fault it found, its requests and its criteria. Text replaced in 0.5.0, run again on that fault in what-the-texts-add |
| [what-the-texts-add](2026-12-26-what-the-texts-add/README.md) | 0.5.0 | The current text, cut to what Claude Opus 5.6 does not do by itself. Against 0.4.7 and against the same request without the skill, on new cases and conversations; the earlier wordings of the study not adopted | Yes, the source of the Principles |
| [unsupported-specifics-rescore](2026-12-17-unsupported-specifics-rescore/README.md) | no runs | A narrower wording of fabrication: not usable | Yes, as a negative result |
| [what-leaves](2027-01-02-what-leaves/README.md) | 0.5.0 and a candidate | A draft: the key-item marks of what-the-texts-add counted apart for the text that leaves the conversation; a measure of that text as it stands, scored by pattern on ten new cases; a candidate text built around it. The candidate has not been run | Draft, not on `main`. The count applies to 0.5.0; nothing is shown for the candidate |

### claim-routing

Rows read against claim-routing 0.2.0.

| Record | Text | What it did | Still applies? |
|---|---|---|---|
| [report-audit](2026-12-12-report-audit/README.md) | 0.1.0 | What it catches, against none and the mode skill: no difference | For 0.1.0. Text replaced in 0.2.0 |
| [report-audit-hard-pilot](2026-12-12-report-audit-hard-pilot/README.md) | none | Subtler mismatches: replies without instructions already caught all | Yes |
| [report-audit-self-pilot](2026-12-12-report-audit-self-pilot/README.md) | none | The assistant's own report: the same | Yes |
| [report-audit-form](2026-12-12-report-audit-form/README.md) | 0.1.0 | Whether the reply has the parts the text names | For 0.1.0. Text replaced in 0.2.0, which no longer asks for these parts |
| [report-audit-table-rescore](2026-12-12-report-audit-table-rescore/README.md) | no runs | The verdict table, with its definition settled | For 0.1.0. Text replaced in 0.2.0, which no longer asks for a table |
| [report-audit-owner-preference](2026-12-12-report-audit-owner-preference/README.md) | 0.1.0 | The owner's blind preference on three pairs | For 0.1.0. Text replaced in 0.2.0, not asked since |
| [claim-routing-macros](2026-12-12-claim-routing-macros/README.md) | 0.1.0 | Whether the other three give the parts their texts name | Text replaced in 0.2.0, which no longer asks for these parts |
| [claim-ledger-0.1.1](2026-12-12-claim-ledger-0.1.1/README.md) | 0.1.1 | The reworded sentence on misrouting | Text replaced in 0.2.0 |
| [claim-ledger-status-rescore](2026-12-12-claim-ledger-status-rescore/README.md) | no runs | Its statuses beside 0.1.0: 9 of 9 against 5 of 9 | Text replaced in 0.2.0, which has no statuses |
| [misrouting-accuracy](2026-12-16-misrouting-accuracy/README.md) | 0.1.2 | Planted wrong-kind reasons; flags on sound ones | Text replaced in 0.2.0. Flags on sound reasons were not counted since |
| [subtle-misrouting](2026-12-16-subtle-misrouting/README.md) | 0.1.4 | Planted reasons that look respectable | Text replaced in 0.2.0 |
| [consent-check-0.1.5](2026-12-17-consent-check-0.1.5/README.md) | 0.1.5 | One sentence added, against 0.1.4 | The criterion's sentence on conditional votes. Text replaced in 0.2.0 |
| [claim-routing-high](2026-12-25-claim-routing-high/README.md) | 0.1.9 | The four skills on 31 new requests on Claude Opus 5.6 at effort high, form counted by code, no judge | Text replaced in 0.2.0, which no longer asks for these parts |
| [what-the-texts-add](2026-12-26-what-the-texts-add/README.md) | 0.2.0 | The four current texts, cut in the same way, against 0.1.9 and against the same request without the skill | Yes |

## Older material

- **Prose account of the records**, as the README told it until 2026-12-17:
  [commit 5af15d1](https://github.com/ajitta/communicative-rationality/blob/5af15d1855d637025c3b1a14c3b7ffdfa0113f7d/README.md#evidence-and-limits).
- **Detailed change log**, with every README edit and a summary of each record, until
  2026-12-18:
  [`provenance.json`](https://github.com/ajitta/communicative-rationality/blob/114431e/docs/provenance.json) and
  [`provenance-claim-routing.json`](https://github.com/ajitta/communicative-rationality/blob/114431e/docs/provenance-claim-routing.json)
  at commit 114431e.
- **Standing instructions.** Up to 0.3.5 the Principles also shipped as an account
  preference and a Cursor rule. The owner dropped both in 0.4.0. Figures "as a preference"
  in the records are for that form.
- **The Lean model and the Prolog checker** describe 0.3.2 and are not on `main`. The
  records of 0.3.2 to 0.3.4 used them. As the last of those used them, they are at commit
  [`eed9b9d`](https://github.com/ajitta/communicative-rationality/tree/eed9b9dc446586aec7cb4b288b2cb548129a7924).
