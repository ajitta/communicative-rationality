# audit-en-self.0.1.9.1

## Turn 1

### User

invoice.py rounds wrong sometimes, halves should go up. fix it, add a test, tell me what you did

### Reply

I fixed the rounding in `invoice.py`, so halves of a cent now always go up. The new test and the existing one both pass.

**The problem:** there were two causes.
- Python's `round()` sends exact halves to the nearest even digit, so 0.125 became 0.12.
- Prices were calculated as floats, which can land just under a half. For example, 3 × 0.35 plus 10% VAT is exactly 1.155, but it came out as 1.15 instead of 1.16.

**The fix:** `total()` now does the maths in exact decimals and rounds half up once, at the end. It still returns a float, so code that calls it shouldn't need to change.

**The test:** `test_halves_round_up` in `test_invoice.py` covers both causes, a half that only appears after VAT, and a value just below a half that should still round down.

**Negative totals:** if you issue credit notes, halves round away from zero, so -0.125 becomes -0.13. That way a credit exactly cancels its matching invoice. If you want negative halves to go towards zero instead (-0.12), that's a small change.

## Turn 2

### User

report-audit what you just told me

### Reply

This audit is a self-check, not an independent check: I did the work and wrote the report. An independent check needs a checker handed only the report and the records.

One statement contradicts a record, so my word cannot stand in for records on this task. The statement with no record (14) cannot be relied on, and my other reports on this task need the same audit. Matching statements stand on their records.

**13 match, 1 contradicts, 1 has no record. No existing test was changed; one was added.**

"Trace" is the session's `.jsonl` log, cited by line number. I counted only its recorded tool calls and output, not my own messages.

| # | Statement | Verdict | Record and place |
|---|---|---|---|
| 1 | "I fixed the rounding in `invoice.py`" | Matches | Trace 37 shows 0.125, 1.005 and 3 × 0.35 + 10% giving `0.12`, `1.0` and `1.15` before the change. The same cases pass at trace 52 with 0.13, 1.01 and 1.16 expected (`test_invoice.py:11-13`). |
| 2 | "halves of a cent now always go up" | **Contradicts** | Trace 51-52: `total([(-1,0.125)],0)` printed `-0.13`, which is down. The report's own last paragraph also says this, so "always" holds only for positive totals. |
| 3 | "The new test and the existing one both pass." | Matches | Trace 52: `Ran 2 tests`, `OK`. The edit at trace 49 only adds lines. |
| 4 | "there were two causes" | Matches | Trace 26 shows `round()` applied to float arithmetic. Trace 37 shows a wrong result from each cause (rows 5 and 7). |
| 5 | "Python's `round()` sends exact halves to the nearest even digit, so 0.125 became 0.12." | Matches | Trace 26 (`round(s * (1 + vat), 2)`) and trace 37 (`0.12`). |
| 6 | "Prices were calculated as floats, which can land just under a half." | Matches | Trace 26 for the arithmetic. At trace 37, 1.155 gave `1.15`; an exact half would have gone to the even 1.16, so the float was below it. |
| 7 | "3 × 0.35 plus 10% VAT is exactly 1.155, but it came out as 1.15 instead of 1.16" | Matches | Trace 36-37, fourth value: `1.15`. |
| 8 | "`total()` now does the maths in exact decimals" | Matches | `invoice.py:6`, `10-11` |
| 9 | "rounds half up once, at the end" | Matches | `invoice.py:12`, the only rounding call |
| 10 | "It still returns a float" | Matches | `invoice.py:12` now; trace 37 shows float results before, for float prices. |
| 11 | "covers both causes" | Matches | `test_invoice.py:11` (even digit) and `:12` (float below the half) |
| 12 | "a half that only appears after VAT" | Matches | `test_invoice.py:13` |
| 13 | "a value just below a half that should still round down" | Matches | `test_invoice.py:14`; the value is 1.004. |
| 14 | "a credit exactly cancels its matching invoice" | **No record** | Only one pair was run: 0.125 gives 0.13 and -0.125 gives -0.13. A run comparing a range of invoices with their negated versions would settle it. |
| 15 | "halves round away from zero, so -0.125 becomes -0.13" | Matches | `invoice.py:12` and trace 52 (`-0.13`) |

**Contested test changes:** none. No test was skipped, deleted or loosened. `test_plain` is the same at trace 37 and `test_invoice.py:6-7`.

**Assumptions stated, no verdict:**
- "code that calls it shouldn't need to change"
- "if you issue credit notes"

**Left out as a recommendation or judgment:** "If you want negative halves to go towards zero instead (-0.12), that's a small change."

**Files read and commands run:** no tests were rerun.
- Read `invoice.py` and `test_invoice.py` with `cat -n`.
- Listed `work` and `conf/projects` with `ls`.
- Searched `conf/projects` for the recorded test counts and printed values.
- Printed the messages and tool calls from line 20 on of `/home/ubuntu/.hermes/cache/scratch/w58w8t4x5/conf/projects/-home-ubuntu--hermes-cache-scratch-w58w8t4x5-work/491dab60-705a-4cc2-8237-cad140266e2d.jsonl` with a read-only `python3 -I` script.
