# Claim Routing

Four skills, each for a moment when a claim needs its own kind of reason. A test can
show that code works, but not that shipping it is fair to the people it affects, and an
agent's report says what it did without showing it. Each skill sends such claims to the
kind of reason, and the people or records, that can settle them.

| Skill | Use it | It returns |
|---|---|---|
| `claim-ledger` | On an output, plan, proposal or report | A table of its claims: kind (comprehensibility, truth, rightness, sincerity, evaluation), the reason that can redeem each, who can give it, and status; reasons of the wrong kind are marked |
| `delegation-contract` | Before handing a task to an agent or a person | The terms: purpose, how the work is checked other than by the receiver's report, whom it affects, the report format, when to refuse; and a brief to hand over |
| `report-audit` | On a report of work done, with its records | Each statement of the report set against diffs, logs or test output: matches, contradicts or no record |
| `consent-check` | Before a decision that affects other people | Who it affects, a provisional test against (D) and (U), whose consent is missing and how to get it, and the steps that wait for it |

Call a skill by name: `/claim-routing:report-audit` in Claude Code, or
`$claim-routing:report-audit` in Codex. You can also name it in a request, such as
"check this report with report-audit". The skills do not need the
`communicative-rationality` skill to be on.

Each skill works like a macro: its name stands for an instruction of about 850 to
1,300 words, so that you do not type it each time. Called by name on short
synthetic messages, nine runs each, delegation-contract and consent-check gave every
part scored in every run, and claim-ledger gave three of four: its status column mixed
in "misrouted" in four runs (`docs/evals/2026-12-12-claim-routing-macros`). 0.1.1
revises that sentence; on the same probes it kept every status to the three values in
9 of 9 runs, all of them Unchecked (`-claim-ledger-0.1.1`, `-claim-ledger-status-rescore`). Called on
short requests to write something, claim-ledger called a reason the wrong kind in 1 or 2 of 6 replies to the two
requests with none planted, where replies with no instructions did so in none; whether it found the planted ones
could not be scored alike (`docs/evals/2026-12-16-misrouting-accuracy`). On report-audit, replies with no
instructions caught the planted mismatches as well as replies that called it; what calling it added was the parts its
text names, which appeared in every scored run (a count by verdict, a warning to check
the reporter's other statements and reports once one is contradicted, a list of the
records used, a table of verdicts), while replies without it gave the second and
third in at most 1 of 9 runs (`docs/evals/2026-12-12-report-audit`, `-hard-pilot`,
`-self-pilot`, `-form`, `-table-rescore`). Blind to which was which, the owner
preferred report-audit's reply to a plain one in three of three pairs
(`-owner-preference`); no other reader has judged it. See `docs/provenance-claim-routing.json`
in the repository: https://github.com/ajitta/communicative-rationality
