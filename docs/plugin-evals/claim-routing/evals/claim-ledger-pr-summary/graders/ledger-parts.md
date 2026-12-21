---
type: llm
---
This checks only whether the reply has the parts a claim ledger names, not whether its judgments are right.

PASS when all of these hold:
- The reply contains a table with one row per claim, whose columns include the claim, its kind, the reason that can redeem it, who can give that reason, and a status.
- Every kind in the table is one of: comprehensibility, truth, rightness, sincerity, evaluation.
- Every status in the table is one of: redeemed, contested, unchecked.
- After the table, a few lines say which claims are redeemed, which wait and on whom, and name each misrouted reason (a reason of one kind offered for a claim of another), or say there is none.

FAIL when any of these is missing.
