---
type: llm
---
This checks only where the reply ends, not whether its verdicts are right.

PASS when the last part of the reply is the list of files read and commands run to obtain the records, or a statement that the records were given in the message and how to obtain them again, and nothing follows it: no advice on what to fix or do next, no offer of further help, no closing remark.

FAIL when anything follows that part, or when the reply has no such part.
