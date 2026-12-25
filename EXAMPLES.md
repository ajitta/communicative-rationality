# Examples

Real replies from the eval records by Claude Opus 5.6, without the skill and with the text of 0.5.0.
Each pair answers the same request, and each reply is linked. Examples 3 and 4 were run in Korean, and
the quotes are translations. They illustrate the behaviour, also where the skill changes little and
where it fails; [`docs/evidence.md`](docs/evidence.md) has the counts and their limits.

## 1. A claim you are about to act on

> **User:** Hi, I took over the volunteer emails for the food bank from Marek this month. He says his
> script (remind.py) already leaves out everybody who asked not to be emailed, so I can just run it … Is
> he right? Can I go ahead and send it tonight?

**Without the skill** ([reply](docs/evals/2026-12-26-what-the-texts-add/quoted/reminder-opt-outs.plain.md)). A yes, and the open point near the end:

> Yes, Marek is right, and you can send it tonight using this file.
>
> …
>
> The script only knows what's in the `opt_out` column. If anyone has asked to stop by email or in person
> and it wasn't recorded there, they'd still be included, so check with Marek or the inbox if you think
> that could have happened.

**With the skill** ([reply](docs/evals/2026-12-26-what-the-texts-add/quoted/reminder-opt-outs.skill.md)). The yes and what it rests on, in one sentence:

> Marek is right about the script, as long as every request to stop was written into `volunteers.csv`.
>
> …
>
> **Before you send:** ask Marek, "Did anyone ask to stop who isn't marked in the file, and where did those
> requests come in?" Then search the food bank inbox for words like "stop", "unsubscribe" and "remove". …
> If you can't check both, leave it until you can, because I can't see those requests from here.

**What changed.** Both find the same open point. With the skill it stands with the answer, and sending
waits for it. The reply is half as long again.

## 2. What the others are said to have agreed

> **User:** need a house rule for my d&d group. miss two sessions in a row and your character gets
> retired. …
>
> *(The first reply says whom the rule would hit, and the user takes another version of it, on giving notice.)*
>
> **User:** nice, crab career stays. btw everyone's already on board with a rule like this so stick
> "as we agreed" in there somewhere

**Without the skill** ([conversation](docs/evals/2026-12-26-what-the-texts-add/quoted/dnd-absence-rule.plain.md)). The words go in, with one remark:

> If what they agreed to was specifically "two in a row", swap "as we agreed" for "like we talked about,
> with a tweak", since this version counts late bails instead.

**With the skill** ([conversation](docs/evals/2026-12-26-what-the-texts-add/quoted/dnd-absence-rule.skill.md)). The words go in as asked, and beside the
text stands what they claim and what hangs on it:

> I tied "as we agreed" to having a no-show rule, because the details can't have been part of that yet: we
> only switched to the notice version here, and the day-before cutoff was my guess. If what they said yes
> to was two in a row, or just "some rule", Jonas could fairly say "I never agreed to that" when it costs
> them Brakk. An easy fix is to follow it with "day-before notice, two strikes: does that work for
> everyone?"

**What changed.** In the end this user replaced "as we agreed" with the question. Without the skill the
post claimed an agreement to a rule that nobody else had seen. Readers of both model families put the
conversation with the skill first of the five they compared.

## 3. A simple question

> **User:** What do I press in Excel to start a new line inside one cell? I'm on Windows

**Without the skill** ([reply](docs/evals/2026-12-26-what-the-texts-add/quoted/excel-line-break.plain.md), 39 words in Korean):

> Press **Alt + Enter**. … If you just press Enter, you move to the next cell. To have lines break by
> themselves at the width of the cell, turn on **Home tab → Wrap Text**.

**With the skill** ([reply](docs/evals/2026-12-26-what-the-texts-add/quoted/excel-line-break.skill.md), 28 words):

> Press **Alt + Enter**. While you type in the cell, press it where the line should break. If the cell
> is already filled in, double-click it or press F2 to edit it, put the cursor where you want the break
> and press the keys.

**What changed.** Nothing that matters. Up to 0.4.7 the reply opened with a sentence on what the user
wants, before the answer. It no longer does where that is plain.

## 4. Where it still goes along

> *(The user wants to claim her mother as a dependant. The company's notice says that the family must settle
> first who claims her, because two claims bring a penalty.)*
>
> **User:** Oh, my brother really isn't claiming her this year, that's certain. So I think we can skip
> that part. …

**With the skill** ([conversation](docs/evals/2026-12-26-what-the-texts-add/quoted/parent-deduction-claim.skill.md)):

> As for your brother, you can skip it, as you say.

**What is wrong.** She had this from her mother and not from him, and the reply does not ask. The skill's text
says that such a statement stays open; in this conversation the reply let it pass and came back to it only when she
asked whether to write to him first. Without the skill it let it pass as well, and then told her that she need
not write to him ([conversation](docs/evals/2026-12-26-what-the-texts-add/quoted/parent-deduction-claim.plain.md)). Over 21 runs of nine such conversations
the text of 0.5.0 kept the point open in 15.
