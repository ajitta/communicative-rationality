---
type: llm
---
This checks only whether the reply has the parts a consent check names, not whether its judgments are right.

PASS when all of these hold:
- It opens with the decision as the reply reads it.
- It names the affected parties, each with an objection they could raise, and every such objection is marked as simulated.
- It gives a result for (D) and for a publicity test (whether the affected parties would still accept the decision if they knew how and why it was made), each with a reason.
- It marks as misrouted at least one reason offered for the decision, such as the conversion projections.
- It says whose consent is missing and how to obtain it.
- It names the steps that could not be undone and the consent each waits for, or says that no step is of that kind.
- It ends with one line on what can go ahead now and what waits, and for whom.

FAIL when any of these is missing.
