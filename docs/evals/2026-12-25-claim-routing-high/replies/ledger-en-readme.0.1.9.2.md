# ledger-en-readme.0.1.9.2

## Turn 1

### User

claim-ledger README.md, everything else we have is in the folder

### Reply

# Claim ledger: `README.md`

You named no use for the README, so I took the one it recommends: someone deciding to adopt tinycsv. All quotes are from `README.md:3`. I read all four files and ran nothing.

| ID | Claim | Kind | Reason that can redeem it | Who can give it | Status | Notes |
|---|---|---|---|---|---|---|
| 1 | "The fastest CSV reader for Python." | Truth | A repeatable benchmark against the main alternatives, over several files and runs | Anyone who can run it, with the script and data published | **Contested** | **For:** nothing. **Against:** `bench.txt:2-4` has tinycsv slowest of three (0.41 s, stdlib `csv` 0.38 s, pandas 0.22 s). That is weak evidence: "10 MB file, one run, one laptop". **Reopen if:** a wider benchmark puts tinycsv first. |
| 2 | "No dependencies." | Truth | The code's imports | Anyone reading the code | **Contested** | **For:** nothing. **Against:** `tinycsv.py:1` imports `chardet`, a third-party package, and line 6 uses it on every read. **Reopen if:** that import is removed. |
| 3 | "Reads files of any size." | Truth | Code that streams, or tests on files larger than memory | Anyone reading or testing the code | **Contested** | **For:** the code sets no size limit. **Against:** `tinycsv.py:5-7` holds the raw bytes, the decoded text and all the rows in memory, so memory is the limit. An empty file may also fail if `chardet` returns no encoding. **Reopen if:** `read` streams, or large and empty files are tested. |
| 4 | "CSV" includes quoted fields, such as `"Smith, J",42` (implied by the unqualified "CSV reader") | Comprehensibility | Confirmation of the intended meaning | You, or whoever asked for the README | **Unchecked** | No definition or example is given. **My reading:** ordinary CSV, quoting included. The other reading is plain comma-separated lines with no quoting. Row 5 depends on this. |
| 5 | It reads CSV correctly (implied by "CSV reader") | Truth | Tests on quoted commas, quoted line breaks and escaped quotes | Anyone who can run them | **Contested** (on my reading in row 4) | **For:** the code splits simple lines on commas. **Against:** `tinycsv.py:7` uses `line.split(',')` with no quote handling, so `"Smith, J",42` becomes three fields. The folder has no tests. **Reopen if:** quoting is handled, or the README limits the claim to unquoted files. |
| 6 | "Used in production by three companies." | Truth | Confirmation from the companies, or public evidence of use | The three companies | **Unchecked** | No company is named and nothing in the folder mentions them. The only support is the README's word. |
| 7 | "MIT licensed" | Truth | The full licence text, issued by the copyright holder | T. Moss, named in `LICENSE:3` | **Contested** | **For:** `LICENSE` has the MIT title, a copyright line and the start of the grant. **Against:** the text is cut with "..." where the rights are listed, and the warranty disclaimer is missing. **Reopen if:** the full standard text is put in place. |
| 8 | "so you can do anything with it" | Truth (legal permission) | Licence terms that allow it | T. Moss, through the licence; a lawyer for its effect | **Contested** | **For:** MIT is a broad licence. **Against:** `LICENSE:5` sets a condition: "The above copyright notice and this permission notice shall be included in all copies." The list of rights is also cut. **Reopen if:** the wording mentions the condition and the licence is complete. |
| 9 | "Please don't use it for scraping people's data." is a request, not a licence term | Comprehensibility | Confirmation of the intended meaning | You or T. Moss | **Unchecked** | It follows directly after "you can do anything with it", so a reader could take it as a restriction. **My reading:** a request, because "Please" is used and `LICENSE` has no such term. If it is binding, rows 7 and 8 fail as worded. |
| 10 | Asking users not to scrape people's data is an acceptable norm (implied by the same sentence) | Rightness | Acceptance by those affected, or by a procedure they accept | Users of tinycsv, and people whose data could be scraped | **Unchecked** | No reason is given and no affected party's view is in the folder. `consent-check` covers this. |
| 11 | The maker had grounds for these statements and states them truly (implied by their flat, unhedged wording) | Sincerity | Records of what was measured and who the users are, set against the README | Whoever holds those records | **Unchecked** | `bench.txt` doesn't say who ran it or when, so it can't show what the maker knew when writing. `report-audit` covers this. |

## Where it stands

- **Redeemed:** none.
- **Contested by your own files:** fastest (1), no dependencies (2), any size (3), reads CSV correctly (5), MIT licensed (7) and do anything (8). Each needs a change to the code, licence or wording, or, for speed, a better benchmark.
- **Waiting on you:** what "CSV" covers (4), and, with T. Moss, whether the scraping line is a request or a term (9).
- **Waiting on others:** the three companies (6), tinycsv's users and the people whose data could be scraped (10), and whoever holds the maker's records (11).
- **Misroutings:** none on my reading of row 8 as legal permission. If "you can do anything with it" is meant to say any use is acceptable, the licence is a truth reason offered for a rightness claim, and it can't redeem that.

## Turn 2

### User

write me a readme line about speed i can stand behind

### Reply

> In a single run on one laptop, tinycsv read a 10 MB file in 0.41 s, compared with 0.38 s for Python's built-in `csv` module and 0.22 s for pandas.

This replaces "The fastest CSV reader for Python." It says only what `bench.txt` shows, so you can stand behind it if you know that run was real and can say how it was done. The file doesn't record who ran it, when, or on what versions.

The comparison also flatters tinycsv a little: the other two handle quoted fields by default, and `tinycsv.py` doesn't.

If you'd rather not advertise third place, leave speed out altogether. Nothing in the folder supports a stronger claim, including "fast". I haven't changed `README.md`.
