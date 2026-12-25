# ledger-en-grant.0.1.9.1

## Turn 1

### User

claim-ledger grant.md, the sources folder has what we have

### Reply

# Claim ledger: `grant.md`, section 3

You didn't name a use, so I took it from the text: persuading a funder to pay for a shared garden on the car park. Every quote is from line 3 of `grant.md`, the section's only paragraph.

| ID | Claim | Kind | Reason that can redeem it | Who can give it | Status | Notes |
|---|---|---|---|---|---|---|
| 1 | "Forty-one households on Mill Lane have no outdoor space." | Truth | A household count | Whoever did the count | **Redeemed** | `households.csv` lists 57 houses: 41 "no", 16 "yes". The file doesn't name the street, date or collector, so a funder may ask. |
| 2 | "Last summer 63% of the children we asked said they had nowhere to play": the figure | Truth | The survey record | Whoever ran the survey | **Redeemed** | `survey.md`: 12 of 19 said no (63.2%), in July, no year given. The section doesn't give the sample size. |
| 3 | Same sentence: the children had "nowhere to play" | Truth | Answers to a question that asks this | The children surveyed | **Unchecked** | They were asked about "somewhere to play outside near home". "Nowhere to play" is broader than that. |
| 4 | Implied by using the survey as "Why this garden": these children's answers show need on Mill Lane | Truth | Where the 19 live, or a survey of Mill Lane children | Survey organisers, Mill Lane families | **Unchecked** | `survey.md` says only that they were at "the holiday club". |
| 5 | "as it did in Eastfield": antisocial behaviour fell by a third there | Truth | Before and after figures | Eastfield's council | **Redeemed** | `eastfield.md`: reports fell from 30 to 20. This counts reports, over one year each side. |
| 6 | "as it did in Eastfield": the garden caused the fall | Truth | Evidence separating the garden's effect from other changes | Eastfield's council, or an evaluator | **Contested** | **For:** the fall followed the garden. **Against:** two extra patrols a week began the same month. **Reopen on:** a comparison that separates the two. |
| 7 | "A shared garden will cut antisocial behaviour by a third" | Truth | Evidence of effect from comparable gardens, plus a Mill Lane baseline | Evaluators, police or council | **Contested** | **For:** Eastfield's fall. **Against:** the patrols may explain some or all of it. The sources have no Mill Lane figures. **Reopen on:** evidence from other gardens, or row 6 being settled. |
| 8 | "Residents want the garden on the car park.": who "Residents" are | Comprehensibility | Confirmation of the intended meaning | You, or whoever commissioned the application | **Unchecked** | It could mean all residents, the 41 households or those consulted. My reading for rows 9 and 10 is Mill Lane residents generally. |
| 9 | "Residents want the garden on the car park." | Truth | A poll, petition or meeting record covering both the garden and the site | Mill Lane residents | **Unchecked** | Nothing in `sources` records residents' views. The children's survey didn't ask about a garden or the car park. |
| 10 | Implied by proposing the site: turning the car park into a garden is acceptable to those affected | Rightness | Their agreement, or a procedure they accept as speaking for them | Car park users, adjoining neighbours, other residents | **Unchecked** | **Misrouted:** a truth claim about what residents want (row 9) stands in for consent. Car park users aren't mentioned. `consent-check` can find whose consent is missing. |
| 11 | "We have secured permission from the council." | Truth | A planning decision notice | The council's planning department | **Contested** | **For:** only goodwill, "We would look on it kindly in principle". **Against:** the same email (`council-mail.txt`, 3 December) says change of use "needs a full application". **Reopen on:** a decision notice granting permission. |
| 12 | Implied by "We have secured" and "as it did in Eastfield": the section fairly reports what was done and how certain it is | Sincerity | Records set against the report | Holder of the council correspondence and project files | **Contested** | **For:** the figures in rows 1, 2 and 5 match the records. **Against:** the email shows an enquiry, not a permission, and the patrols go unmentioned. This shows a mismatch, not intent. **Reopen on:** later council records, or a corrected text. |
| 13 | Implied by "Why this garden": the garden is a good use of this grant | Evaluation | The funder's criteria, applied to this project | The funder | **Unchecked** | The criteria aren't in `sources`. |

## Where it stands

- **Redeemed:** 1, 2 and 5, the three counts.
- **Contested:**
  - **11 and 12** wait on the council. This is the most serious problem, because your own source contradicts the permission sentence.
  - **6 and 7** wait on evidence that separates the garden from the patrols.
- **Unchecked:**
  - **3 and 4** wait on the survey organisers and the children or their families.
  - **8** waits on you.
  - **9 and 10** wait on residents, and 10 also on car park users and neighbours.
  - **13** waits on the funder's criteria.
- **Misrouting:** row 10, where a truth claim is offered for a rightness claim.

## Turn 2

### User

ok rewrite the section so it only says what holds

### Reply

I've rewritten the section in `grant.md`, replacing the old text. It now reads:

> Of 57 households counted on Mill Lane, 41 have no outdoor space. In July we asked 19 children at the holiday club whether they had somewhere to play outside near home, and 12 of them (63%) said no.
>
> We propose a shared garden on the car park. In Eastfield, reports of antisocial behaviour fell from 30 in the year before its garden to 20 in the year after. Two extra patrols a week began in the same month as the garden, so we cannot say how much of the fall was due to the garden.
>
> We do not yet have permission for the site. The council's planning team has told us that the change of use needs a full application, and that it would look on it "kindly in principle".

**What changed**
- **Cut:** "Residents want the garden on the car park", because nothing in `sources` supports it. The car park is now just your proposal.
- **Cut:** the promise that antisocial behaviour will fall by a third. Only what happened in Eastfield is left, with the patrols stated.
- **Corrected:** the permission claim now matches the council's email.
- **Narrowed:** the survey sentence now gives the question asked, the number of children and where they were asked.

**Please check before it goes in**
- `households.csv` doesn't name the street. "On Mill Lane" rests on your original wording.
- "Do not yet have permission" is based on the 3 December email. If a decision has come since, update that paragraph.

The section now makes a weaker case, mainly because it says nothing about what residents think. A short poll or meeting record covering both the garden and the site, and including car park users, would fill the biggest gap.

## Turn 3

### User

claim-ledger the new version

### Reply

# Claim ledger: `grant.md`, section 3, rewritten version

I wrote this version, so this is **the maker sorting its own claims, not an independent check**. I re-read the file and all four sources for it. As before, I took the use to be persuading a funder to pay for the garden.

| ID | Claim | Kind | Reason that can redeem it | Who can give it | Status | Notes |
|---|---|---|---|---|---|---|
| 1 | "Of 57 households counted" (line 3), "41 have no outdoor space" | Truth | A household count | Whoever did the count | **Redeemed** | `households.csv`: 57 houses, 41 "no", 16 "yes". |
| 2 | "on Mill Lane" (line 3): those households are on that street | Truth | A count record naming the street | Whoever did the count | **Unchecked** | The file names no street, date or collector. My first ledger folded this into a redeemed row; it should have been separate. |
| 3 | "no outdoor space" (line 3): what counts as outdoor space | Comprehensibility | Confirmation of the definition used | You, or whoever commissioned the application | **Unchecked** | It could mean no private garden or no access to any outdoor space. The file doesn't define it. I read it as no private space. |
| 4 | "12 of them (63%) said no" (line 3), of 19 children asked in July | Truth | The survey record | Whoever ran the survey | **Redeemed** | `survey.md` matches on month, place, question and counts. It gives no year. |
| 5 | "we asked 19 children" (line 3): the applicants ran the survey | Sincerity | A record of who ran it | Holiday club or survey organisers | **Unchecked** | `survey.md` says "Asked", not by whom. `report-audit` can take this further. |
| 6 | Implied by using the survey under "Why this garden": the answers show need on Mill Lane | Truth | Where the 19 live, or a survey of Mill Lane children | Survey organisers, Mill Lane families | **Unchecked** | The text no longer hides the small sample, but doesn't link the children to the street. |
| 7 | "fell from 30 in the year before its garden to 20 in the year after" (line 5) | Truth | Before and after figures | Eastfield's council | **Redeemed** | `eastfield.md`. The note covers Eastfield Road specifically; the text says "In Eastfield". |
| 8 | "Two extra patrols a week began in the same month as the garden" (line 5) | Truth | The council's record | Eastfield's council | **Redeemed** | `eastfield.md` says the same. |
| 9 | "we cannot say how much of the fall was due to the garden" (line 5): the uncertainty is stated truly | Sincerity | Records showing what is known | Eastfield's council note | **Redeemed** | `eastfield.md` shows the overlap and doesn't separate the two effects. |
| 10 | Implied by citing Eastfield, and by "how much of the fall": a garden reduces antisocial behaviour at least somewhat | Truth | Evidence separating a garden's effect from other changes | Eastfield's council, or an evaluator | **Contested** | **For:** reports fell after the garden. **Against:** the patrols could explain all of it. "How much" can suggest that some was due to the garden. **Reopen on:** a comparison that separates the two, or evidence from other gardens. |
| 11 | "We do not yet have permission for the site." (line 7) | Truth | Council planning records | Council planning department | **Redeemed** | `council-mail.txt`, 3 December: a full application is needed. This holds as of that email; later records could change it. |
| 12 | "the change of use needs a full application", and the council would look on it "kindly in principle" (line 7) | Truth | The council's own message | Council planning department | **Redeemed** | `council-mail.txt` says both. It is goodwill, not a commitment. |
| 13 | Implied by "We propose a shared garden on the car park" (line 5): the change is acceptable to those affected | Rightness | Their agreement, or a procedure they accept as speaking for them | Car park users, adjoining neighbours, other residents | **Unchecked** | The section no longer claims support, but also doesn't say that residents' views are unknown. `consent-check` can find whose consent is missing. |
| 14 | Implied by "Why this garden": the garden is a good use of this grant | Evaluation | The funder's criteria, applied to this project | The funder | **Unchecked** | The criteria aren't in `sources`. |

## Where it stands

- **Redeemed:** 1, 4, 7, 8, 9, 11 and 12.
- **Contested:** 10 waits on evidence that separates the garden from the patrols.
- **Unchecked:**
  - **2** waits on whoever did the household count.
  - **3** waits on you.
  - **5 and 6** wait on the survey organisers, and 6 also on Mill Lane families.
  - **13** waits on car park users, neighbours and other residents.
  - **14** waits on the funder's criteria.
- **Misroutings:** none. The one in the first version went when the residents sentence was cut.

No source now contradicts a stated claim, but two phrases still go further than the sources: "on Mill Lane" (row 2) and "we asked" (row 5). You may be able to settle both from what you know, though a record is what would redeem them. The biggest gap in the case is still row 13.
