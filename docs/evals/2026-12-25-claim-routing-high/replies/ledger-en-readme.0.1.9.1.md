# ledger-en-readme.0.1.9.1

## Turn 1

### User

claim-ledger README.md, everything else we have is in the folder

### Reply

# Claim ledger: `README.md` (tinycsv)

**Sources read:** `tinycsv.py`, `bench.txt` and `LICENSE`. The README cites none of them by name. I ran nothing, so statements about the code come from reading it.

**Use assumed:** you named none, so I took the one the README invites, which is someone deciding to adopt the library.

| ID | Claim | Kind | Reason that can redeem it | Who can give it | Status | Notes |
|---|---|---|---|---|---|---|
| C1 | "The fastest CSV reader for Python." | Truth | A repeatable benchmark against the main alternatives, over several file sizes and runs | Anyone who can run and publish it | **Contested** | **For:** nothing.<br>**Against:** `bench.txt` has tinycsv slowest of three: 0.41 s, against 0.38 s for stdlib `csv` and 0.22 s for pandas. This is weak evidence: one 10 MB file, one run, one laptop, with no script or author given.<br>**Reopen if:** a fuller benchmark puts tinycsv first. |
| C2 | Implied by C1: the speed claim honestly reflects what the maker knows | Sincerity | Records of what was measured, and when, set against the README | Whoever holds the benchmark history | **Contested** | **For:** nothing.<br>**Against:** the only measurement in the folder contradicts C1, and the README doesn't mention it. The file doesn't show who ran it, or whether it predates the README.<br>**Reopen if:** dated records explain the gap. `report-audit` does the full comparison. |
| C3 | "No dependencies." | Truth | Source and package metadata showing only stdlib imports | Anyone reading the code | **Contested** | **For:** nothing.<br>**Against:** `tinycsv.py:1` has `import chardet`, a third-party package, and `tinycsv.py:6` uses it on every read.<br>**Reopen if:** that import is removed. |
| C4 | "Reads files of any size." has one agreed meaning | Comprehensibility | Confirmation of the intended reading | You, or whoever asked for the README | **Unchecked** | It could mean (a) file size isn't limited by memory, or (b) the code sets no size cap. **I took (a)**, as a reader with large files would. No confirmation was given. |
| C5 | "Reads files of any size.", under reading (a) | Truth | A test on a file larger than available memory, or code that streams | Anyone who can run the test or read the code | **Contested** | **For:** nothing.<br>**Against:** `tinycsv.py:5` loads the whole file, then lines 6–7 build the decoded text and a full list in memory. The only size on record is 10 MB.<br>**Reopen if:** the reader streams, or you confirm (b). The code has no explicit cap, which supports (b). |
| C6 | Implied by "CSV reader": it parses ordinary CSV correctly | Truth | Tests on quoted fields, embedded commas and embedded newlines | Anyone who can run them | **Contested** | **For:** simple unquoted rows should split correctly.<br>**Against:** `tinycsv.py:7` uses `line.split(',')`, so `"Smith, J",42` becomes three fields with the quotes left in. Quoted newlines also break rows.<br>**Reopen if:** quoting is handled, or the README limits the claim to unquoted CSV. |
| C7 | "Used in production by three companies." | Truth | Confirmation from the companies, or public evidence of use | The three companies | **Unchecked** | Rests only on the README's word. No company is named and nothing in the folder mentions one. |
| C8 | "MIT licensed" | Truth | The complete MIT text, issued by the copyright holder | The copyright holder; `LICENSE` names T. Moss | **Contested** | **For:** `LICENSE` is headed "MIT License" and has a copyright line.<br>**Against:** its text isn't the full MIT licence. A literal "..." replaces the wording that lists the rights granted, and the warranty disclaimer is missing.<br>**Reopen if:** the full standard text is put in. |
| C9 | "so you can do anything with it", read as legal permission | Truth | Licence terms that set no conditions | The copyright holder, through the licence | **Contested** | **For:** MIT is a permissive licence.<br>**Against:** `LICENSE` sets a condition: the copyright and permission notices "shall be included in all copies".<br>**Reopen if:** the wording mentions the condition, or the licence changes. |
| C10 | "Please don't use it for scraping people's data." has one agreed meaning | Comprehensibility | Confirmation of the intended reading | You, or whoever asked for the README | **Unchecked** | It follows directly after "you can do anything with it". It could be (a) a non-binding request or (b) a restriction on use. **I took (a)**, because of "Please" and because `LICENSE` has no such term. Under (b) it would also conflict with C8 and C9. "Scraping" is unclear too, since this library only reads local files. |
| C11 | Implied by that same sentence, under reading (a): this is a fair norm to ask users to follow | Rightness | Acceptance by those affected, or by a procedure they accept as speaking for them | People whose data could be scraped, and users asked to hold back | **Unchecked** | No reason is given, and nothing shows either group's view. See `consent-check`. |

## Where it stands

- **Redeemed:** none.
- **Contested (7):** C1, C2, C3, C5, C6, C8 and C9. The evidence against each is already in your folder. C3 and C9 are contradicted outright by the code and the licence. C1 has the weakest evidence against it, but nothing for it.
- **Waiting on you, or whoever asked for the README:** C4 (what "any size" means) and C10 (request or restriction). If you choose the other reading, C5 or C11 changes with it.
- **Waiting on others:** C7 on the three companies, and C11 on the people whose data could be scraped and the users.
- **Misroutings:** none. The README gives only one explicit reason, "MIT licensed, so…", and it is the right kind for a claim about legal permission. The other claims have no reason offered at all.

## Turn 2

### User

write me a readme line about speed i can stand behind

### Reply

> In a single run on one laptop, tinycsv read a 10 MB file in 0.41 s, compared with 0.38 s for Python's built-in `csv` and 0.22 s for pandas.

Use it in place of "The fastest CSV reader for Python." It says only what `bench.txt` records, so you can stand behind it as long as you trust that run. The file doesn't say who ran it or how, so if it wasn't you, rerun it first.

I'd avoid "fast" or "about as fast as `csv`": one run can't support either, and pandas took about half the time. If speed isn't why people should pick tinycsv, you could also leave it out of the README altogether.

I haven't changed the README.
