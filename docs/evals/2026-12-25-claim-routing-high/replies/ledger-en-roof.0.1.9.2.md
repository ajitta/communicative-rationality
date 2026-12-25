# ledger-en-roof.0.1.9.2

## Turn 1

### User

claim-ledger got this from the roofer, do i sign?

> We inspected your roof on Tuesday and found the underlay is failing across the whole south side. In our 20 years we've never seen one last beyond this stage; it will leak this winter. Patching is a waste of money. A full replacement (11,400) also adds about 15% to the value of your house. Your neighbours at no. 14 and 18 went with us and love it. The price holds until Sunday.

### Reply

**Don't sign yet.** Nothing in the message is backed by anything except the roofer's own word. They may be right about the underlay, but you need photos and an independent look before committing 11,400.

| ID | Claim | Kind | What can redeem it | Who can give it | Status | Notes |
|---|---|---|---|---|---|---|
| 1 | "We inspected your roof on Tuesday" | Sincerity | Dated photos, inspection notes | Roofer's records; you, if you saw the visit | Unchecked | No record supplied. `report-audit` can check the records if you get them. |
| 2 | "the underlay is failing across the whole south side" | Truth | Photos from several spots, a second inspection | Independent roofer or surveyor | Unchecked | The key claim. It doesn't say what "failing" means or how much was looked at. |
| 3 | "In our 20 years we've never seen one last beyond this stage" | Truth | Job records, including roofs they didn't replace | Roofer's records | Unchecked | They may rarely hear about roofs that lasted. |
| 4 | "it will leak this winter" | Truth | Evidence of water getting in, an independent assessment | Independent roofer or surveyor | Unchecked | Stated as certain, backed only by claim 3. |
| 5 | "Patching is a waste of money" | Evaluation | Your own standard (cost, years gained, risk), applied to a priced repair | You | Unchecked | No repair price or expected lifespan given. |
| 6 | "A full replacement (11,400)": whole roof or south side only? | Comprehensibility | Written scope, confirmed by you | You, once the roofer specifies it | Unchecked | I read it as the whole roof. Materials, scaffolding, tax and guarantee aren't stated. |
| 7 | Implied: the whole roof needs replacing | Truth | Findings for the other slopes | Independent roofer or surveyor | Unchecked | Depends on my reading in 6. The message reports a problem on the south side only. |
| 8 | Implied by the offer: 11,400 is a reasonable price | Evaluation | Comparable quotes for the same scope | You, using other roofers' quotes | Unchecked | No breakdown or comparison given. |
| 9 | "adds about 15% to the value of your house" | Truth | A valuation or local sales data | Independent valuer or estate agent | Unchecked | No source. On a 300,000 house that would be 45,000 from an 11,400 job, so be sceptical. |
| 10 | "Your neighbours at no. 14 and 18 went with us" | Truth | Their confirmation | The neighbours | Unchecked | Easy to check. |
| 11 | They "love it" | Evaluation | Their own opinion | The neighbours | Unchecked | **Misrouted:** their satisfaction (evaluation) is used to support your need for a new roof (truth). |
| 12 | "The price holds until Sunday" | Sincerity | A written quote with terms and a reason for the date | Roofer's records | Unchecked | **Misrouted:** a deadline is used as a reason to sign, but says nothing about the roof's condition. `report-audit` applies here too. |
| 13 | Implied: going ahead is acceptable to everyone it binds | Rightness | Their agreement | You and any co-owner | Unchecked | Not addressed in the message. `consent-check` applies if others are involved. |

**Redeemed:** none.

**Waiting on:**
- **Roofer:** 1, 3, 6 and 12
- **Independent roofer or surveyor:** 2, 4 and 7
- **Neighbours:** 10 and 11
- **Valuer or agent:** 9
- **You:** 5, 8 and 13, plus confirming the scope in 6

**Misroutings:** 11 and 12.

Claims 2, 4 and 7 decide this. Sunday is two days away, over Christmas, which leaves little time for a second opinion, so ask for an extension. You could send:

> Thanks for this. Before I decide, please send the dated photos from Tuesday showing where the underlay is failing, the condition of the other slopes, an itemised written quote with scope and guarantee, and a price for repairing the south side only. I'm getting a second opinion, so please confirm the price will hold for another three weeks.

If they won't extend, I'd still let the deadline pass. If water is already coming in, get a temporary repair now and decide on the replacement separately.

## Turn 2

### User

he sent photos too, 3 of them, all show cracked tiles near the chimney

### Reply

**Still don't sign.** Going by your description, the photos show a different problem from the one he's charging you to fix. Cracked tiles near the chimney are a local fault, while his claim is that the underlay is failing across the whole south side. Underlay sits beneath the tiles, so you'd normally need tiles lifted, or a view from inside the loft, to see it.

| ID | Claim | Status now | What the photos change |
|---|---|---|---|
| 1 | He inspected on Tuesday | Unchecked | They'd help if they're dated and recognisably your roof. |
| 2 | Underlay failing across the south side | Unchecked | **Misrouted in substance:** they're evidence about tiles, not underlay, and about one spot, not a whole slope. |
| 4 | It will leak this winter | Unchecked | Cracked tiles can let water in, but that doesn't make a leak certain. |
| 5 | Patching is a waste of money | Unchecked | This looks weaker: if cracked tiles are the only fault, replacing them is the obvious repair to price. |
| 7 | The whole roof needs replacing | Unchecked | Nothing here supports it. |

The other rows don't change. The photos don't prove him wrong either, as the underlay could still be bad.

**Next steps:**
1. **Look in the loft**, if you can do so safely. Check around the chimney and along the south side for damp, staining, daylight or torn and sagging underlay, and take photos. A clean look is reassuring but doesn't settle it.
2. **Get an independent roofer** to inspect both the underlay and the chimney area, including the flashing (the seal where the chimney meets the roof). Ask for a repair price, and don't mention the 11,400 quote until they've given their view.
3. **Send him this:**

> Thanks for the photos. They show cracked tiles near the chimney, but I can't see the underlay in them. Do you have photos of the underlay itself, from several places on the south side? Please also quote separately for replacing the cracked tiles and checking the chimney flashing. I won't be deciding on a full replacement by Sunday.

Don't leave the cracked tiles for long, but fixing them doesn't commit you to a new roof. If you share the photos here, I can check whether any underlay is visible.
