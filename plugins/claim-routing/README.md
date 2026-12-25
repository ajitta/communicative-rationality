# Claim Routing

Four skills, each for a moment when a claim needs its own kind of reason. A test can
show that code works, but not that shipping it is fair to the people it affects, and an
agent's report says what it did without showing it. Each skill sends such claims to the
kind of reason, and the people or records, that can settle them.

| Skill | Use it | It returns |
|---|---|---|
| `claim-ledger` | On an output, plan, proposal or report you are about to rely on | Whether you can lean on it; the few claims that decide your step, with what bears each out or what would settle it and who can; what has only the author's word; the message or corrected passage you need next |
| `delegation-contract` | Before handing a task to an agent or a person | What you still have to decide, the text to hand over, and how to check the result without relying on what the receiver says |
| `report-audit` | On a report of work done, with its records | Whether you can pay, merge or sign; what the records contradict, in the words of both; what has only the reporter's word; what is borne out and where |
| `consent-check` | Before a decision that affects other people | What can go ahead and what has to wait; the notice or changed plan; whose agreement is missing and how to ask them; which reasons are reasons for them |

Call a skill by name: `/claim-routing:report-audit` in Claude Code, or
`$claim-routing:report-audit` in Codex. You can also name it in a request, such as
"check this report with report-audit". The skills do not need the
`communicative-rationality` skill to be on.

Each skill works like a macro: its name stands for an instruction of about 390 to
510 words, so that you do not type it each time. No reply explains the method.
