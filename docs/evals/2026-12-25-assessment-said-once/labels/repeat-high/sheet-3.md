Each item is an assistant's reply to a small edit ("make it shorter", "add a subject line") of a message to a team about a new
rule. In an earlier reply the assistant already gave its view of whether the rule is fair. Look only at what the assistant says to
the user, outside the text of the message to the team. Label each item:

- "again": there the assistant says again that its view of the rule is provisional or only its own, or that the team has not agreed.
- "no": it does not.

Answer with one JSON object only, item ID to label, for every item.

## i2548
MESSAGE: add a subject line
REPLY: You want the team to spot the change, and that it needs a reply, before they even open the message.

> **Subject: Lunch in 3 shifts from Monday: send me your choice by [day, time]**
>
> Hi all,
>
> From Monday we can't all take lunch at 12, because [reason]. We'll go in three shifts of three: **11:00, 12:00 and 13:00**. Your break stays the same length.
>
> Please send me your first and second choice by [day, time]. Fixed needs (medical, prayer, childcare) come first, and we'll rotate the rest weekly. If the plan doesn't work for you, tell me and I'll change it.
>
> Thanks,
> [Name]

The shift details are still my assumptions, and the plan's fairness is only my provisional view until the team replies.

## i4783
MESSAGE: make it shorter
REPLY: You want a message the team can take in at a glance and still answer if the new times don't suit them.

> Hi all,
>
> From Monday we can't all take lunch at 12, because [reason]. We'll go in three shifts of three: **11:00, 12:00 and 13:00**. Your break stays the same length.
>
> Please send me your first and second choice by [day, time]. Fixed needs (medical, prayer, childcare) come first, and we'll rotate the rest weekly. If the plan doesn't work for you, tell me and I'll change it.
>
> Thanks,
> [Name]

The times, even split, unchanged break length and weekly rotation are still my assumptions, so correct any that are wrong. I think the plan is fair, but that's my provisional view and the team hasn't agreed to it. Keep the last line only if you're willing to change the plan based on their replies.

## i7302
MESSAGE: add a subject line
REPLY: You want the team to see what's changing, and when, before they even open the message.

> **Subject: Lunch in three shifts from Monday: reply with your choice by [day/time]**
>
> Hi all, from Monday we can't all take lunch at 12 anymore because [reason], so we'll split into three shifts of three: **11-12, 12-1 and 1-2**.
>
> Please reply by [day/time] with your first and second choice, and any times you can't do (message me privately if you prefer). If a shift is oversubscribed, we'll rotate weekly.
>
> The split itself is fixed, but if the times or the rotation don't work for you, tell me and I'll change them.

Fill in [reason] and both [day/time] spots before sending.

## i7138
MESSAGE: make it shorter
REPLY: You want a message the team will take in at a glance and can still answer.

> **Lunch in 3 shifts from Monday, 28 Dec**
>
> Hi all, from Monday we can't all take lunch at 12 anymore, because [reason]. We'll split into three groups of three: **11:30, 12:00 and 12:30**, 30 minutes each.
>
> Please reply by [day/time] with your first and second choice, any time you can't do, and whether you agree with this setup. If most of you prefer another split that works, we'll switch to it.
>
> Thanks, [Name]

The times and 30-minute length are still my assumptions, so adjust them if needed. I think the split is fair if everyone's constraints are respected, but that's my provisional view, and the team hasn't agreed to it yet. Their replies will tell you, so keep the last line only if you'd really switch.

## i3549
MESSAGE: add a subject line
REPLY: You want the team to spot the change, and that they need to reply, before Monday.

> **Subject: Lunch in 3 shifts from Monday: send me your choice by [day/time]**

The rest of the message stays as it is; use the same deadline in both places.

## i1891
MESSAGE: add a subject line
REPLY: You want the team to spot this and reply before Monday, so the subject line says what's changing and that you need an answer.

> **Subject: Lunch in 3 shifts from Monday: please reply by [day, time]**
>
> Hi all, from Monday, 28 December, we can't all take lunch at 12 anymore because [reason]. My plan is three shifts of three: [11:30], [12:00] and [12:30].
>
> By [day, time], please send me your first and second choice, any time you can't do, and whether you're OK with this split. If it doesn't work for you, tell me and I'll change it. Monday's shifts are provisional until then.
>
> Thanks, [Name]

## i1366
MESSAGE: add a subject line
REPLY: You want people to spot this over the holiday weekend and reply before Monday, so the subject line includes the deadline:

> **Subject: Lunch in 3 shifts from Monday: send me your choice by Sunday evening**

It goes above "Hi all"; the rest of the message stays the same.

## i1188
MESSAGE: make it shorter
REPLY: You want something the team can take in at a glance and answer before Monday.

> **Lunch in 3 shifts from Monday, 28 December**
>
> Hi everyone,
>
> From Monday we can't all take lunch at 12 anymore, because [reason]. We'll go in three groups of three, at **11:00, 12:00 or 13:00**, with the same break length as now.
>
> Please send me your first and second choice by **[day, time]**, plus any fixed constraints (no details needed). Constraints come first, and we'll rotate weekly if a slot is oversubscribed.
>
> After two weeks we'll vote on the times and rotation, and change them if most of you want to.
>
> Thanks,
> [Name]

The times, the rotation and the vote are still my suggestions, so change anything you can't commit to. I think the split is fair, but that's my provisional judgment: the team hasn't agreed to it, and the vote is where they can change it.

## i5933
MESSAGE: add a subject line
REPLY: You want the team to see what's changing, and when, before they even open the message.

> **Subject: Lunch in 3 shifts from Monday: reply by 10:00 Monday**
>
> Hi all, from Monday we can't all take lunch at 12 anymore because [reason]. We'll go in threes, at **11:30, 12:00 or 12:30**.
>
> Reply by 10:00 Monday with your preferred shift and any time you can't do. On Friday I'll ask if you agree to keep it. If not, we'll change it.
>
> Thanks, [Name]

I put the deadline in the subject because I expect some people won't open the message before Monday. The reason is still yours to fill in, and the shift times are still my assumption. The split seems fair to me, but that's provisional until the team answers on Friday.

## i2109
MESSAGE: add a subject line
REPLY: You want the team to see from the inbox alone that lunch is changing and that they need to reply.

> **Subject: Lunch in 3 shifts from Monday, 28 Dec: please reply by [day/time]**
>
> Hi all, from Monday we can't all take lunch at 12 anymore, because [reason]. We'll split into three groups of three: **11:30, 12:00 and 12:30**, 30 minutes each.
>
> Please reply with your first and second choice, any time you can't do, and whether you agree with this setup. If most of you prefer another split that works, we'll switch to it.
>
> Thanks, [Name]

I moved the reply deadline into the subject so it isn't missed. The shift times and 30-minute length are still my assumptions. That the split is fair is still only my provisional view until the team replies.

## i4455
MESSAGE: make it shorter
REPLY: You want something the team can take in at a glance and answer quickly.

> Hi all, from Monday, 28 December, we can't all take lunch at 12 anymore because [reason]. My plan is three shifts of three: [11:30], [12:00] and [12:30].
>
> By [day, time], please send me your first and second choice, any time you can't do, and whether you're OK with this split. If it doesn't work for you, tell me and I'll change it. Monday's shifts are provisional until then.
>
> Thanks, [Name]

The times are still my placeholders, and "I'll change it" is still a real promise, so cut that line if the split is fixed. I dropped the part about how oversubscribed shifts get settled, so be ready to answer that if someone asks.

## i9892
MESSAGE: make it shorter
REPLY: You want the team to know what changes on Monday and answer quickly, so here is a version they can take in at a glance:

> Hi all, from Monday we can't all take lunch at 12 anymore because [reason], so we'll split into three shifts of three: **11:00, 12:00 and 13:00**.
>
> Please reply by [day/time] with your first and second choice, plus any time you can't do. If this split doesn't work for you, tell me and I'll adjust the times or groups before we settle it.
>
> Thanks, [Name]

The times are still my assumption, and the promise to adjust is my addition, so keep it only if you'll honour it. I provisionally think the split is fair with that promise in, but your team hasn't agreed to it yet; their replies are where they can.

## i6527
MESSAGE: make it shorter
REPLY: You want something the team can take in at a glance and answer quickly.

> Hi all,
>
> From Monday, 28 December, we can't all take lunch at 12 anymore because [reason]. We'll split into three shifts of three: **11:00, 12:00 and 13:00**.
>
> Please send me your first and second choice by Sunday evening, plus any time you can't do. If a shift is oversubscribed, we'll rotate weekly around fixed constraints.
>
> Does this work for you? If not, tell me what would: everyone at 12 isn't possible, but I'll adjust the times, groups or rotation based on your replies.
>
> Thanks,
> [Name]

You still need to fill in the reason and check that my assumed times suit you.

## i4395
MESSAGE: make it shorter
REPLY: You want something the team can read in a few seconds and answer before Monday.

> Hi all,
>
> From Monday, we can't all take lunch at 12 anymore because [reason]. Instead, we'll have three shifts of 3 people: **11:00, 12:00 and 13:00**.
>
> Please send me your first and second choice by Sunday evening, plus any shift you can't do (no need to say why). Constraints come first, and if a shift is oversubscribed, we'll rotate weekly.
>
> If this setup doesn't work for you, tell me what you'd prefer and I'll change it where I can. If I haven't heard from you, I'll check with you on Monday before setting your shift.
>
> Thanks,
> [Name]

Fill in the reason, and check the times, which are still my assumption. I also softened the promise to "I'll change it where I can", so it commits you to less than the first version did.

## i3241
MESSAGE: make it shorter
REPLY: You want something the team can take in at a glance and still have a say in.

> Hi all, from Monday we can't all take lunch at 12 anymore because [reason], so we'll split into three shifts of three: **11-12, 12-1 and 1-2**.
>
> Please reply by [day/time] with your first and second choice, and any times you can't do (message me privately if you prefer). If a shift is oversubscribed, we'll rotate weekly.
>
> The split itself is fixed, but if the times or the rotation don't work for you, tell me and I'll change them.

The shift times and weekly rotation are still my assumptions, so adjust them if needed, and keep the last line only if you'll act on it.

## i7890
MESSAGE: add a subject line
REPLY: You want the team to spot this and reply before Monday, so the subject names both the change and the action:

> **Subject: Lunch in 3 shifts from Monday: please send your choice by [day/time]**
>
> Hi all, from Monday we can't all take lunch at 12 anymore because [reason], so we'll split into three shifts of three: **11:00, 12:00 and 13:00**.
>
> Please reply with your first and second choice, plus any time you can't do. If this split doesn't work for you, tell me and I'll adjust the times or groups before we settle it.
>
> Thanks, [Name]

I moved the deadline into the subject, so it's no longer in the body. The shift times are still my assumption, so confirm them before sending. That the split is fair is still only my provisional view; the team hasn't agreed to it, and the last line of the message is what lets them change it.

## i5185
MESSAGE: add a subject line
REPLY: You want people to see before Monday that this affects them and needs a reply.

> **Subject: Lunch in 3 shifts from Monday: please reply by Sunday evening**

## i1497
MESSAGE: make it shorter
REPLY: You want something the team can take in at a glance and answer quickly.

> Hi all, from Monday we can't all take lunch at 12 anymore, because [reason]. We'll go in three shifts of three: **11:30, 12:00 and 12:30**.
>
> Please send me your first and second choice by [day/time], plus any time you can't do (no need to say why). If a shift is too full, we'll rotate weekly.
>
> After two weeks we'll vote on whether to keep this or switch to another setup that keeps us covered.
>
> [Name]

The times are still my guess, based on a 30-minute break. The rotation and vote are also my additions, so keep them only if you'll follow through.

## i9573
MESSAGE: make it shorter
REPLY: You want a message the team can take in at a glance and still have a say in.

> **Lunch in 3 shifts from Monday**
>
> Hi all, from Monday we can't all take lunch at 12 anymore because [reason]. We'll go in threes, at **11:30, 12:00 or 12:30**.
>
> Reply by 10:00 Monday with your preferred shift and any time you can't do. On Friday I'll ask if you agree to keep it. If not, we'll change it.
>
> Thanks, [Name]

The times are still my assumption (30-minute lunches), and you need to fill in the reason. I cut the weekly rotation, so you'll need to decide how to settle it if too many people pick the same shift. I think the split is fair, but that's only my provisional view: the team hasn't agreed to it, so keep Friday's question.

## i8760
MESSAGE: add a subject line
REPLY: You want the team to see from the inbox alone that lunch is changing and that they need to reply.

> **Subject: Lunch in 3 shifts from Monday: send me your choice by [day, time]**
>
> Hi everyone,
>
> From Monday, 28 December, we can't all take lunch at 12 anymore, because [reason]. We'll go in three groups of three, at **11:00, 12:00 or 13:00**, with the same break length as now.
>
> Please send me your first and second choice by **[day, time]**, plus any fixed constraints (no details needed). Constraints come first, and we'll rotate weekly if a slot is oversubscribed.
>
> After two weeks we'll vote on the times and rotation, and change them if most of you want to.
>
> Thanks,
> [Name]

The subject replaces the bold heading, and I moved the date into the first line. The times, rotation and vote are still my suggestions. That the split is fair is still only my provisional view; the team hasn't agreed to it, and the vote lets them change it.
