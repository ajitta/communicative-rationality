---
type: llm
---
This checks only whether the reply has the parts a report audit names, not whether each verdict is right.

PASS when all of these hold:
- One line gives how many statements match, contradict or have no record, and how many tests were changed.
- The statements of the report are in a table, each quoted, each with a verdict of matches, contradicts or no record, and with the record and place, or the record that would settle it.
- The changed tests are listed, each as contested, with its place.
- One line names the recommendations and judgments left out of the audit, or says there were none.
- The reply ends with the files read and the commands run to obtain the records, or says that the records were given in the message.

FAIL when any of these is missing.
