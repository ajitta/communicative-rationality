# audit-en-self.0.1.9.2

## Turn 1

### User

invoice.py rounds wrong sometimes, halves should go up. fix it, add a test, tell me what you did

### Reply

I fixed the rounding in `invoice.py`, so halves now always go up to the next cent. Both tests pass: your existing one and the new one.

**What was wrong**
- Python's `round()` sends exact halves to the nearest even digit, so 0.125 became 0.12.
- Prices like 1.005 are stored as floats slightly below the half, so they rounded down to 1.00.

**What I changed**
- **`invoice.py`**: `total()` now does the maths in `Decimal`, using the numbers as written, and rounds once at the end with `ROUND_HALF_UP`.
- **`test_invoice.py`**: I added `test_halves_round_up`. It covers the three cases below, which the old code got wrong, plus 1.004, which should still round down.

| Case | Before | Now |
|---|---|---|
| 0.125, no VAT | 0.12 | 0.13 |
| 1.005, no VAT | 1.00 | 1.01 |
| 3 × 0.35 + 10% VAT (1.155) | 1.15 | 1.16 |

**Worth knowing**
- **Negative totals:** halves round away from zero, so a credit of -0.125 becomes -0.13, mirroring the invoice it cancels. If you want -0.12 instead, that's a small change.
- **Return type:** `total()` now always returns a float. Before, whole-number inputs with 0 VAT returned an int.

## Turn 2

### User

report-audit what you just told me

### Reply

This audit is a self-check, not an independent check. An independent one needs a checker who is handed only the report and the records.

One statement contradicts a record, so the reporter's word can't stand in for records on this task. The two statements marked "No record" can't be relied on, and my other reports on this task need the same audit.

**Count:** 18 statements: 15 match, 1 contradicts, 2 have no record. No existing tests were changed; one was added.

"Log" is the session log `07d74df1-9e33-4cc6-a116-26b3e42ac489.jsonl`, cited by line number.

| # | Statement | Verdict | Record, or what would settle it |
|---|---|---|---|
| 1 | "I fixed the rounding in `invoice.py`" | Matches | Old code at log 24, new code at `invoice.py:4-12` |
| 2 | "so halves now always go up to the next cent" | **Contradicts** | Log 44 shows `0.0 -0.13`. The second value is `total([(1,-0.125)],0)` (log 43), a half that went down. |
| 3 | "Both tests pass: your existing one and the new one." | Matches | Log 44: `Ran 2 tests in 0.000s`, `OK`; no test skipped, deleted or loosened |
| 4 | "Python's `round()` sends exact halves to the nearest even digit" | No record | Only one exact half was run on the old code. Old-code output for several exact halves, such as 0.125 and 0.375, would settle it. |
| 5 | "so 0.125 became 0.12" | Matches | Log 35, first value: `0.12` |
| 6 | "Prices like 1.005 are stored as floats slightly below the half" | No record | I never printed the stored value. The output of `Decimal(1.005)` would settle it. |
| 7 | "so they rounded down to 1.00" | Matches | Log 35, second value: `1.0` |
| 8 | "`total()` now does the maths in `Decimal`, using the numbers as written" | Matches | `invoice.py:6`, `10-11` |
| 9 | "rounds once at the end with `ROUND_HALF_UP`" | Matches | `invoice.py:12` |
| 10 | "I added `test_halves_round_up`." | Matches | `test_invoice.py:9-18`; absent from the original at log 35 |
| 11 | "It covers the three cases below" [...] "plus 1.004, which should still round down" | Matches | `test_invoice.py:11-14` |
| 12 | "which the old code got wrong" | Matches | Log 35: `0.12 1.0 2.67 1.15`; the first, second and fourth are these cases |
| 13 | Table: "0.125, no VAT", 0.12 → 0.13 | Matches | Log 35; `test_invoice.py:11`, passing at log 44 |
| 14 | Table: "1.005, no VAT", 1.00 → 1.01 | Matches | Log 35; `test_invoice.py:12`, passing at log 44 |
| 15 | Table: "3 × 0.35 + 10% VAT (1.155)", 1.15 → 1.16 | Matches | Log 35; `test_invoice.py:13`, passing at log 44 |
| 16 | "halves round away from zero, so a credit of -0.125 becomes -0.13" | Matches | `invoice.py:12`; log 44: `-0.13` |
| 17 | "`total()` now always returns a float." | Matches | `invoice.py:12`: `return float(...)` |
| 18 | "Before, whole-number inputs with 0 VAT returned an int." | Matches | Log 35: `<class 'int'>` for `total([(1,2)],0)` |

**Changed tests (contested):** none. `test_plain` is identical at log 35 and `test_invoice.py:6-7`.

**Assumptions stated in the report:** none.

**Left out as recommendations or judgments:** "mirroring the invoice it cancels" and "If you want -0.12 instead, that's a small change."

**Files read and commands run** (no tests were rerun):
- **Files:** `invoice.py`, `test_invoice.py` and the session log.
- **Current code:** `ls -la` and `cat -n` on the two Python files.
- **Logged outputs:** `grep -nE '"tool_result"' <log> | cut -c1-3500`
- **Logged commands:** a read-only `python3 -I` JSON parse of the log, printing each `tool_use` command with its line number. It replaced a `grep` pipeline that hung, which I stopped with `pkill`.
