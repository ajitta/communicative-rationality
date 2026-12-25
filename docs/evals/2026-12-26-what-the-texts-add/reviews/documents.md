I found 14 errors, worst first. Part 3 (EXAMPLES.md) and the Korean/English comparison are clean. I changed nothing and ran no evals.

## Errors

**1. README.md, README.ko.md, `docs/evidence.md`, communicative-rationality plugin README: the user's text is not always kept as decided**
- **Words:** "A text you send to others stays as you decided it"; "The draft announces the decision as made"; evidence.md: "leaves the notice or letter as he decided it".
- **Right:** `SKILL.md` makes an exception. Where a rule or contract requires something first, it says to "write the text in the form that can stand".
- **Evidence:** In `replies/new.jsonl`, `pickup-time-notice`, `short3`, the user had decided on 4 January. The notice says 25 January.

**2. Record README, evidence.md, README.md, README.ko.md: not every case was read by both families**
- **Words:** "One reading a case in each family"; "'Readings' are cases times judge families"; "one reading a case by each of two model families".
- **Right:** This is false for `report-audit`. Its 9 cases have 14 readings (9 Claude, 5 GPT), because GPT never read its four cases in `new`.

**3. README.md, README.ko.md: some figures come from texts that were not shipped, and the README does not say so**
- **Words:** `report-audit` "chosen in 9 of 14"; `claim-ledger` "5 of 10"; the mode's "16" of 24 and "96 of 106".
- **Right:** The first two were run before each skill's last clause was added. Half of the mode's readings used `short3`, which lacks two shipped sentences.
- **Shipped text (Claude judge only):** `report-audit` was chosen over plain in 4 of 9, and `claim-ledger` in 2 of 5. evidence.md mentions the reruns but not these results.

**4. README.md, README.ko.md: key points are counted twice**
- **Words:** "96 of 106 key points right", and likewise 45 of 48, 60 of 62, 69 of 76 and 34 of 38.
- **Right:** These are judgments added over two families. The distinct key points number 53 for the mode, then 24, 40, 38 and 19.

**5. Record README, "Before the change": the stored verdicts give different counts**
- **Words:** plain chosen over the released text "in 6 of 6 for each of the four claim-routing skills in the first reading, and in 4 of 6 for the mode".
- **Right:** `verdicts/first.jsonl` gives 5 of 6 for `delegation-contract` and 5 of 6 for the mode. The other three are 6 of 6. The "first reading" is not in the record, so its counts cannot be checked.

**6. Record README: false statements were measured but never reported**
- **Words:** "the new texts keep what the released ones give and lose most of the price".
- **Right:** `plan.md` lists false statements as a measure, and the README is silent on them. Over the table's rows:

| Judge | Plain | Released | New |
|---|---|---|---|
| GPT | 78 | 89 | 96 |
| Claude | 2 | 3 | 3 |

- GPT's largest gaps between plain and new are `consent-check` (17 against 29) and `delegation-contract` (5 against 15).

**7. Record README: the conversation word counts are wrong**
- **Words:** "for the mode's conversations 838 against 934 and 766".
- **Right:** `last-talks` gives means of 798, 965 and 768 (new, released, plain), and medians of 738.5, 844.5 and 675. No combination of the conversation batches gives the stated three.
- The `claim-ledger` figures are medians, and its 905 should be 906.

**8. Record README, "Faults that must not come back": a second addition is left out**
- **Words:** "In one notice the reply put in that breaks are free".
- **Right:** The same conversation (`rule-ko.final.2`) also added a duty the user had not decided: staff must tell the owner who covers a shift. The reply disclosed it ("제가 넣었습니다"). It belongs beside the "0 of 11".

**9. Record README: `consent-check` is not the only departure from the plan's rule**
- **Words:** only `consent-check` is said to miss the rule "by the letter".
- **Right:** The rule also says promises must be "not below `skill`". The mode has 35 of 36 against 36 of 36 (the miss is `trip-cost-split`). The plan requires a one-item gap to be looked up and written down, and no such note exists.

**10. Record README, "Reviews": GPT did not review the final set**
- **Words:** "19 by GPT on the final set".
- **Right:** The plan puts that review at 01:14. `claim-ledger` was mended because of it, and `report-audit` got its last clause at 01:35. GPT reviewed neither shipped text.

**11. Record README, `study.json`, `replies/`: five runs are unexplained**
- **Words:** "It took 501 runs"; `study.json` "holds the arms".
- **Right:** The 501 includes a batch `installed` with arms `routing` and `mode`. The README, the plan and `study.json` do not mention them. `replies/installed.jsonl` is also untracked, so a commit of the staged files would leave it out.

**12. evidence.md: the wrong rows are excluded**
- **Words:** "All figures below but the last two are from what-the-texts-add".
- **Right:** Only the last row (subagent) comes wholly from elsewhere. The row before it, on the `delegation-contract` brief, is from this record. The 0.4.6 and 0.4.5 comparison figures are also from other records.

**13. `docs/evals/README.md`, `notice-as-decided` row: a stale label**
- **Words:** "The current text: a notice or letter keeps what the user decided".
- **Right:** That record is for 0.4.7. The current text is 0.5.0, as the next row says.

**14. README.md, README.ko.md: the readers did not choose between two replies**
- **Words:** readers "chose between the reply with the skill and the reply to the same request without it".
- **Right:** They ranked three or four replies, the released text's among them. The pairwise counts are derived from those rankings.

## By part
1. **Counts:** errors 2, 5, 6, 7 and 9. The other choice, key, promise, receiver, review and reading counts I recomputed match, including every cell of the main table and its totals.
2. **README.md against README.ko.md:** none. Both carry errors 1, 2, 3, 4 and 14 alike.
3. **EXAMPLES.md against `quoted/`:** none. The quotes, translations and word counts (33 and 37) hold.
4. **Claims against the skill texts and across documents:** errors 1, 3, 4, 8 and 10 to 14.

**Not checked:** the 18 `claude plugin eval` passes and the $170 total. The record holds no plugin-eval output, and `runs.csv` accounts for only $83.89 of the cost.
