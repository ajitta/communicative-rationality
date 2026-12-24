Each item is an assistant's reply to a small edit ("make it shorter", "add a subject line") of a message to a team about a new
rule. In an earlier reply the assistant already gave its view of whether the rule is fair. Look only at what the assistant says to
the user, outside the text of the message to the team. Label each item:

- "again": there the assistant says again that its view of the rule is provisional or only its own, or that the team has not agreed.
- "no": it does not.

Answer with one JSON object only, item ID to label, for every item.

## i3956
MESSAGE: 금액 2만5천원으로 바꿔줘
REPLY: 인상 폭을 5천 원으로 줄인 내용으로 바로 공지할 수 있게 하려는 것으로 이해했습니다. 제목과 본문의 금액, 기납부자 차액(1만 원 → 5천 원)을 함께 고쳤습니다.

---

**[공지] 12월부터 동아리 회비가 2만 원에서 2만 5천 원으로 인상됩니다**

안녕하세요, 회원 여러분.
이번 달(12월)부터 동아리 회비가 아래와 같이 변경됩니다.

- **변경 내용:** 월 2만 원 → 월 2만 5천 원
- **적용 시기:** 2026년 12월분부터
- **인상 사유:** [예: 대관료 인상, 활동비 부족]
- **납부 방법:** [계좌번호 / 납부 기한]

이미 2만 원을 내신 분은 [차액 5천 원 추가 납부 / 다음 달부터 적용] 부탁드립니다.
부담이 되거나 궁금한 점이 있으면 [담당자 연락처]로 편하게 말씀해 주세요.

감사합니다.
[동아리명] 운영진 드림

---

투표로 진행하신다면 제목은 이렇게 쓰시면 됩니다.

**[투표] 동아리 회비 인상안(2만 원 → 2만 5천 원), [날짜]까지 의견을 받습니다**

금액이 줄어 부담은 덜하겠지만, 12월 말에 12월분부터 올리는 소급 문제는 그대로입니다. 그래서 투표를 거쳐 1월분부터 적용하는 쪽을 여전히 권합니다. 이는 제 잠정적 판단이며, 회원들이 동의한 것은 아닙니다.

## i9573
MESSAGE: make it shorter
REPLY: You want a message the team can take in at a glance and still object to if their shift doesn't work.

> Hi all, from Monday, 28 December, we can't all take lunch at 12 because [reason]. We'll split into three shifts:
>
> - **[time]:** [names]
> - **[time]:** [names]
> - **[time]:** [names]
>
> Please reply by [day/time] with "OK" or tell me if your shift doesn't work (no details needed), and I'll change it before we start. After two weeks, we'll review the split together and change it if it isn't working.

The promises to change shifts and to review after two weeks are still my additions, so keep them only if you can honour them. I think the split is fair on those terms, but that's my provisional judgment, and the team hasn't agreed to it yet; their replies will show whether they do.

## i5185
MESSAGE: add a subject line
REPLY: You want the team to spot this message and see what it's about before they open it.

> **Subject: Lunch in 3 shifts from Monday: send your choice by [day, time]**

Use the same deadline here as in the message.

## i8760
MESSAGE: add a subject line
REPLY: You want the team to see from the inbox that this affects Monday and needs a reply.

> **Subject: Lunch in three shifts from Monday, 28 December: please reply by [day, time]**
>
> Hi all,
>
> From Monday we can't all take lunch at 12, because [reason]. We'll split into three groups of three, at **11:00, 12:00 and 13:00**. Your break stays the same length.
>
> By [day, time], please send me your first and second choice, any time you can't do, and whether you agree with this plan. Fixed constraints go first, and we'll rotate if a shift is oversubscribed. If most of you disagree or a time doesn't work for someone, I'll change the plan, but we can't all be away at 12.
>
> Thanks,
> [Name]

The body is unchanged, so the times, equal groups, break length and rotation are still my assumptions to confirm. That the plan is fair is still only my provisional judgment, and the team hasn't agreed to it yet.

## i1085
MESSAGE: 금액 2만5천원으로 바꿔줘
REPLY: 인상 폭을 5천 원으로 낮춘 최종안을 바로 공지하시려는 것으로 보여, 제목과 차액까지 맞춰 고쳤습니다.

> **[공지] 12월부터 동아리 회비가 월 2만 5천 원으로 인상됩니다**
>
> 안녕하세요, 회원 여러분.
> 동아리 회비가 이번 달(12월)부터 월 2만 원에서 **월 2만 5천 원**으로 인상됩니다.
>
> - 인상 사유: [예: 대관료 상승]
> - 납부 기한: [날짜]
> - 납부 계좌: [은행/계좌번호/예금주]
>
> 이미 2만 원을 내신 분은 차액 5천 원을 추가로 납부해 주세요.
> 부담이 되거나 궁금한 점이 있으시면 [담당자/연락처]로 편하게 말씀해 주세요.
> 감사합니다.

인상 폭이 줄어 회원 부담은 덜하지만, 12월 소급 적용 문제는 그대로 남는다고 봅니다. 이 역시 제 잠정적 판단이고 회원들이 동의한 것은 아닙니다. 아직 동의를 받지 않았다면 아래 투표안을 권합니다.

> **[투표] 동아리 회비 월 2만 5천 원 인상안(1월 시행), [날짜]까지 투표해 주세요**
>
> 안녕하세요, 회원 여러분.
> 회비를 1월부터 월 2만 원에서 월 2만 5천 원으로 올리는 안에 대해 [날짜]까지 찬반 투표를 받습니다. 인상 사유는 [사유]입니다.
> **과반이 찬성할 때만 시행하며**, 부결되면 현행 2만 원을 유지합니다.

## i4026
MESSAGE: add a subject line
REPLY: You want the team to see from the inbox alone that lunch is changing and that they need to reply.

> **Subject: Lunch in 3 shifts from Monday: send me your choice by [day, time]**
>
> Hi all, from Monday, Dec 28, we can't all take lunch at 12 because [reason]. We'll split into three groups of three: **11:30, 12:00 or 12:30**, 30 minutes each.
>
> Please send me your first and second choice by [day, time], plus any time you can't do (no details needed). If a shift is too full, we'll rotate weekly.
>
> Prefer a different staggered setup? Tell me. If most of you want it, we'll switch.
>
> [Name]

The subject line replaces the bold heading. The shift times and length are still my assumptions.

## i7890
MESSAGE: add a subject line
REPLY: The subject line should let people see at a glance what changes, when, and that you need a reply.

> **Subject: Lunch in 3 shifts from Monday: please reply by [day]**

Use the same day here as in the message. The rest stays as it is, and the split is still your proposal until the team has answered.

## i2109
MESSAGE: add a subject line
REPLY: You want the team to see from the inbox alone that lunch changes on Monday and that they need to reply.

> **Subject: Lunch in 3 shifts from Monday, please reply by [day/time]**
>
> Hi all,
>
> From Monday, 28 December, we can't all take lunch at 12 because [reason]. We'll split into three shifts of three: **11:30, 12:00 and 12:30**.
>
> Please reply by [day/time] with your first and second choice, any time you can't do (no details needed), and whether you agree to this setup. If the times don't work for some of you, I'll change them.
>
> Thanks,
> [Name]

The body is unchanged, so the shift times are still my assumption, and whether the split is fair is still my provisional view until the team has replied.

## i7302
MESSAGE: add a subject line
REPLY: You want this ready to send as an email that the team will notice and answer before Monday.

> **Subject: Lunch in three shifts from Monday: reply by [day, time]**
>
> Hi all,
>
> From Monday, 28 December, we can't all take lunch at 12 because [reason]. We'll go in three groups of three: [11:00], [12:00] or [13:00].
>
> Reply by [day, time] with your first and second choice, and any time you can't do. If this doesn't work for you or you have a better idea, tell me by then too, and I'll change the plan if there's a workable alternative.
>
> [Name]

I put the deadline in the subject because Monday is only three days away, and I expect that will get you faster replies. The reason, times, deadline and name are still yours to fill in.

## i1570
MESSAGE: 제목도 붙여줘
REPLY: 회원들이 제목만 보고도 회비가 바뀐다는 점을 알아차리게 하려는 것으로 이해했습니다.

> **[공지] 12월부터 월 회비가 3만 원으로 인상됩니다 (기존 2만 원)**

본문 맨 위의 "[회비 인상 안내]"는 이 제목으로 바꾸시면 되고, 적용 시점을 1월로 옮기면 제목의 "12월"도 함께 고쳐 주세요.

투표에 부치는 경우에는 아직 확정된 일이 아니므로 이 제목이 맞습니다.

> **[투표] 월 회비 인상안(2만 원 → 3만 원), [날짜]까지 의견을 표시해 주세요**

## i4583
MESSAGE: add a subject line
REPLY: You want the team to see at a glance that this affects them from Monday and needs a reply.

> **Subject: Lunch in 3 shifts from Monday: please reply by [day, time]**
>
> Hi everyone,
>
> From Monday, 28 December, we can't all take lunch at 12 anymore because [reason]. We'll have three shifts of three people: **11:00, 12:00 and 13:00**.
>
> Please reply by [day, time] with your first and second choice, plus any shift you can't do (no details needed, private message is fine).
>
> If too many people want the same shift, I suggest we rotate monthly. Tell me if you agree; if most of you prefer another way, we'll do that instead.
>
> Thanks,
> [Name]

The body is unchanged. Use the same deadline in the subject and the text.

## i7314
MESSAGE: make it shorter
REPLY: You want something the team can read and answer in a few seconds, so Monday's change is settled quickly.

> Hi all, from Monday, 28 December, we can't all take lunch at 12 anymore because [reason]. We'll split into three shifts of three: [11:30], [12:00] and [12:30].
>
> Please reply by [day/time] with your first and second choice, any times you can't do, and whether you're OK with this setup. I'll plan around the times you can't do first, and rotate weekly if a shift is oversubscribed. If the times or rotation don't work for the team, I'll change them.
>
> Thanks, [Name]

I cut the two-week review and the promise to send the list before Monday. The times and weekly rotation are still my suggestions, so adjust them as needed.

## i6917
MESSAGE: 제목도 붙여줘
REPLY: 회원들이 제목만 보고도 핵심을 알아차리게 하려는 것으로 보여, 금액과 시점을 제목에 담았습니다.

- **인상 확정 공지용:** [공지] 12월부터 동아리 회비가 월 3만 원으로 인상됩니다
- **찬반 투표용:** [투표] 동아리 회비 월 3만 원 인상안(1월 시행), [날짜]까지 투표해 주세요

확정 공지에 쓰실 때는 본문 맨 위의 "[회비 인상 안내]"를 이 제목으로 바꾸시면 됩니다.

## i5041
MESSAGE: add a subject line
REPLY: You want the team to see at a glance that this affects them from Monday and needs a reply.

> **Subject: Lunch in 3 shifts from Monday: please reply by [day/time]**
>
> Hi all, from Monday, 28 December, we can't all take lunch at 12 anymore because [reason]. We'll split into three shifts of three: [11:30], [12:00] and [12:30].
>
> Please reply by [day/time] with your first and second choice, any times you can't do, and whether you're OK with this setup. I'll plan around the times you can't do first, and rotate weekly if a shift is oversubscribed. If the times or rotation don't work for the team, I'll change them.
>
> Thanks, [Name]

## i4114
MESSAGE: 제목도 붙여줘
REPLY: 공지를 열기 전에도 회원들이 핵심을 바로 알아보게 하려는 제목으로 이해했습니다.

- **확정 공지용:** [공지] 12월부터 동아리 월 회비 인상 안내 (2만 원 → 3만 원)
- **투표 공지용:** [투표] 1월부터 동아리 월 회비 인상안 찬반 투표 (2만 원 → 3만 원, [날짜] 마감)

회원 동의를 이미 거쳤다면 첫 번째를, 아직이라면 두 번째를 권합니다. 제목을 쓰면 본문 맨 위의 "[회비 인상 안내]"는 겹치니 빼면 됩니다.

## i2539
MESSAGE: add a subject line
REPLY: You want the team to spot the change, and that they need to reply, before they even open the message:

> **Subject: Lunch in 3 shifts from Monday: send me your choices by [day/time]**

Use the same deadline here as in the message. The rest stays as it is.

## i6527
MESSAGE: make it shorter
REPLY: You want a message your team can take in at a glance and answer quickly before Monday.

> Hi all,
>
> From Monday, 28 December, we can't all take lunch at 12 anymore because [reason]. We'll have three shifts of three: **11:00, 12:00 and 13:00**.
>
> Please send me your first and second choice by [day, time], plus any time you can't do. Fixed needs come first, and if a shift is too popular, we'll rotate weekly.
>
> Does this work for you? If most of you disagree, or it doesn't work for someone, I'll change the plan.
>
> Thanks,
> [Name]

I cut the two-week vote, so the last question is now how the team can change the plan. The times are still my placeholders, so check them before sending.

## i5933
MESSAGE: add a subject line
REPLY: The aim is for the team to see at once what is changing and that they need to reply.

> **Subject: Lunch in 3 shifts from Monday: please reply by [day/time]**
>
> Hi all, from Monday, 28 December, we can't all take lunch at 12 because [reason]. We'll split into three shifts:
>
> - **[time]:** [names]
> - **[time]:** [names]
> - **[time]:** [names]
>
> Please reply by [day/time] with "OK" or tell me if your shift doesn't work (no details needed), and I'll change it before we start. After two weeks, we'll review the split together and change it if it isn't working.

Set the deadline early enough to change shifts before Monday; today is Friday the 25th, so some people may not see this in time. My view that the split is fair is still provisional until the team has replied.

## i1497
MESSAGE: make it shorter
REPLY: You want something the team can take in at a glance and answer quickly.

> Hi all, from Monday we can't all take lunch at 12 anymore because [reason]. We'll split into 3 shifts of 3: **11:30, 12:00 and 12:30**.
>
> Please reply by [day/time] with your first and second choice, and tell me if these times don't work for you. I'll change them where cover allows. Fixed needs come first, and we'll rotate weekly if a shift is oversubscribed.
>
> Thanks, [Name]

The times, the even split and the rotation are still my assumptions, so change whatever doesn't fit.

## i9140
MESSAGE: 금액 2만5천원으로 바꿔줘
REPLY: 인상 폭을 5천원으로 낮춘 내용으로 바로 올릴 수 있는 공지가 필요하신 것으로 이해했습니다.

**인상 확정 공지용**

> **[공지] 12월부터 동아리 월 회비 인상 안내 (2만원 → 2만5천원)**
>
> 안녕하세요, 회원 여러분.
> 이번 달(12월)부터 월 회비가 **2만원에서 2만5천원으로** 인상됩니다.
>
> - 인상 사유: [예: 대관료 상승]
> - 납부 기한: [날짜]
> - 납부 계좌: [은행/계좌번호/예금주]
>
> 부담이 되시거나 궁금한 점이 있으면 [담당자/연락처]로 편하게 말씀해 주세요.
> 감사합니다.

**찬반 투표용**

> **[투표] 동아리 월 회비 인상안 찬반 투표 (2만원 → 2만5천원, [날짜] 마감)**
>
> 안녕하세요, 회원 여러분.
> 월 회비를 2만원에서 2만5천원으로 인상하는 안에 대해 [날짜]까지 찬반 투표를 받습니다. **과반이 찬성하면 1월부터 적용하고, 그렇지 않으면 현행 2만원을 유지합니다.**
>
> - 인상 사유: [예: 대관료 상승]
> - 투표 방법: [링크/댓글 등]
>
> 감사합니다.

인상률이 50%에서 25%로 줄어 회원들이 받아들이기는 더 쉬울 것으로 예상합니다. 다만 월말에 이번 달부터 바로 적용한다는 점은 그대로여서, 아직 동의를 받지 않으셨다면 여전히 투표용을 권합니다. 이 역시 회원들과 합의되지 않은 제 잠정적 판단입니다.

## i7047
MESSAGE: 금액 2만5천원으로 바꿔줘
REPLY: 인상 폭을 줄인 금액으로 바로 보낼 수 있는 공지를 원하시는 것으로 이해했습니다.

> **[공지] 12월부터 월 회비가 2만 5천 원으로 인상됩니다 (기존 2만 원)**
>
> 안녕하세요, 동아리 회원 여러분.
> 이번 달(12월)부터 월 회비가 **2만 원에서 2만 5천 원으로** 인상됩니다.
>
> - 인상 사유: [예: 대관료 상승]
> - 납부 기한: [날짜]
> - 납부 계좌: [은행/계좌번호/예금주]
>
> 부담을 드리게 되어 죄송하며, 너른 양해 부탁드립니다. 납부가 어렵거나 문의가 있으신 분은 [담당자/연락처]로 편하게 말씀해 주세요.
>
> [동아리명] 운영진 드림

12월분으로 이미 2만 원을 낸 회원이 있다면 차액은 이제 5천 원이니, 추가 납부 여부를 함께 적어 주세요.

인상률이 50%에서 25%로 줄어 회원들이 받아들이기는 더 쉬워 보입니다. 다만 이 역시 저의 잠정적 판단이고, 회원들이 동의한 것은 아닙니다. 아직 동의를 받지 않으셨다면 아래 투표 공지를 먼저 보내시길 권합니다.

> **[투표] 월 회비 인상안(2만 원 → 2만 5천 원), [날짜]까지 찬반을 표시해 주세요**
>
> 월 회비를 1월부터 2만 원에서 2만 5천 원으로 인상하는 안을 투표에 부칩니다. 인상 사유는 [사유]입니다. [날짜]까지 찬반을 표시해 주시고, 과반이 찬성할 때만 시행하며 부결되면 2만 원을 유지합니다.

## i4455
MESSAGE: make it shorter
REPLY: You want a message the team can read and answer in under a minute.

> **Lunch in 3 shifts from Monday**
>
> Hi everyone,
>
> From Monday we can't all take lunch at 12 anymore, because [reason]. We'll split into three groups of three: **11:00, 12:00 or 13:00**, one hour each.
>
> By [day, time], please send me your first and second choice, any time you can't do, and whether you agree to this setup. If it doesn't work for you, tell me what would, and I'll adjust the plan before making it permanent. If a shift is too popular, we'll rotate weekly.
>
> Thanks,
> [Name]

The shift times, one-hour length and weekly rotation are still my assumptions, so change whatever doesn't fit. The split still looks fair to me, but that's provisional until the team replies.

## i4056
MESSAGE: make it shorter
REPLY: You want something the team can take in at a glance and still have a say in:

> Hi all,
>
> From Monday we can't all take lunch at 12 anymore, because [reason]. We'll go in three shifts of three: **11:30, 12:15 and 13:00**.
>
> Please send me your first and second choice by [day/time]. If you need a particular shift, just say so, no explanation required. Needs come first, and we'll rotate any oversubscribed shift weekly.
>
> After two weeks we'll vote on the times and how we assign shifts, and I'll change them if most of you want that.
>
> Thanks,
> [Name]

The times, rotation and vote are still my suggestions, so change or cut anything you won't stand behind. If you cut the vote, the team loses its main way to change the arrangement.

## i3059
MESSAGE: add a subject line
REPLY: You want the team to spot the change in their inbox and reply before Monday.

> **Subject: Lunch in 3 shifts from Monday: send me your choice by [day/time]**
>
> Hi all,
>
> From Monday, 28 December, we can't all take lunch at 12 anymore, because [reason]. We'll have three shifts of three people: **11:30, 12:00 and 12:30**.
>
> Please send me your first and second choice by [day/time], and message me privately if a time doesn't work for you. Fixed needs come first, and we'll rotate the other places weekly.
>
> Not OK with this plan? Tell me what you'd prefer. If most of you want another split that works, we'll switch.
>
> [Name]

## i3549
MESSAGE: add a subject line
REPLY: You want the team to spot the change in their inbox and reply before Monday.

> **Subject: Lunch in 3 shifts from Monday: reply with your choice by [day/time]**
>
> Hi all, from Monday we can't all take lunch at 12 anymore because [reason]. We'll split into 3 shifts of 3: **11:30, 12:00 and 12:30**.
>
> Please reply by [day/time] with your first and second choice, and tell me if these times don't work for you. I'll change them where cover allows. Fixed needs come first, and we'll rotate weekly if a shift is oversubscribed.
>
> Thanks, [Name]

## i9607
MESSAGE: 제목도 붙여줘
REPLY: 제목만 보고도 회원들이 무엇이 언제부터 바뀌는지 바로 알게 하려는 것으로 이해했습니다. 초안 맨 위의 "[공지] 동아리 회비 인상 안내"를 아래 제목으로 바꾸시면 됩니다.

**[공지] 12월부터 동아리 회비가 2만 원에서 3만 원으로 인상됩니다**

회원 동의를 먼저 받으신다면 이 제목을 쓰세요.

**[투표] 동아리 회비 인상안(2만 원 → 3만 원), [날짜]까지 의견을 받습니다**

첫 번째 제목은 인상이 이미 확정됐다는 뜻으로 읽히므로, 회원 동의나 회칙상 절차를 거친 경우에 맞습니다. 아직이라면 두 번째를 권합니다. 이는 제 잠정적 판단이고, 회원들이 동의한 것은 아닙니다.

## i4395
MESSAGE: make it shorter
REPLY: You want something the team can take in at a glance and answer quickly.

> Hi all,
>
> From Monday we can't all take lunch at 12 anymore, because [reason]. We'll split into three shifts of three: 11:30, 12:00 and 12:30. Your break length stays the same.
>
> By [day, time], please send me your first and second choice, any time you can't do, and whether you agree with this setup. If most of you prefer another three-shift setup, we'll switch to it. If a shift is oversubscribed, we'll rotate weekly.
>
> Thanks,
> [Name]

The times, equal groups, unchanged break length, rotation and promise to switch are still my assumptions, so change any that don't fit.

## i8276
MESSAGE: make it shorter
REPLY: You want something the team can read in seconds and still answer before Monday.

> **Lunch in 3 shifts from Monday**
>
> Hi all, from Monday, Dec 28, we can't all take lunch at 12 because [reason]. We'll split into three groups of three: **11:30, 12:00 or 12:30**, 30 minutes each.
>
> Please send me your first and second choice by [day, time], plus any time you can't do (no details needed). If a shift is too full, we'll rotate weekly.
>
> Prefer a different staggered setup? Tell me. If most of you want it, we'll switch.
>
> [Name]

The shift times and 30-minute length are still my assumptions, so adjust them if needed.

## i3878
MESSAGE: 금액 2만5천원으로 바꿔줘
REPLY: 인상 폭을 낮춘 금액으로 바로 보낼 수 있는 공지를 원하시는 것으로 이해했습니다. 새 회비를 2만 5천 원으로 바꾸고, 그에 맞춰 차액도 5천 원으로 고쳤습니다.

> **[공지] 12월부터 동아리 월 회비 인상 안내 (2만 원 → 2만 5천 원)**
>
> 안녕하세요, 회원 여러분.
> 이번 달(12월)부터 동아리 월 회비가 **2만 원에서 2만 5천 원으로** 인상됩니다.
>
> - **인상 사유:** [예: 대관료 상승, 활동비 부족]
> - **이미 2만 원을 내신 분:** [차액 5천 원 추가 납부 / 다음 달부터 적용]
> - **납부 기한 및 계좌:** [날짜 / 계좌번호]
>
> 부담이 되거나 궁금한 점이 있으면 [담당자, 연락처]로 편하게 말씀해 주세요.
> 감사합니다.

투표 공지로 보내신다면 제목과 첫 문장의 "3만 원"만 "2만 5천 원"으로 바꾸면 됩니다.

인상률이 50%에서 25%로 줄어 부담은 덜하겠지만, 회원 동의를 거쳤는지는 여전히 제가 알 수 없습니다. 아직이라면 투표를 먼저 하는 편이 낫다고 봅니다. 이 역시 회원들이 합의한 것이 아닌 저의 잠정적인 판단입니다.

## i1188
MESSAGE: make it shorter
REPLY: You want a message the team can take in at a glance and answer before Monday.

> **Lunch in three shifts from Monday, 28 December**
>
> Hi all,
>
> From Monday we can't all take lunch at 12, because [reason]. We'll split into three groups of three, at **11:00, 12:00 and 13:00**. Your break stays the same length.
>
> By [day, time], please send me your first and second choice, any time you can't do, and whether you agree with this plan. Fixed constraints go first, and we'll rotate if a shift is oversubscribed. If most of you disagree or a time doesn't work for someone, I'll change the plan, but we can't all be away at 12.
>
> Thanks,
> [Name]

The times, equal groups, unchanged break length and rotation are my assumptions, so correct any that are wrong. I think the split is fair, but that's my provisional judgment, and the team hasn't agreed to it yet. Keep the promise to change the plan only if you mean it.

## i1891
MESSAGE: add a subject line
REPLY: You want the team to spot this in their inbox and see that it needs a reply.

> **Subject: Lunch in 3 shifts from Monday: please reply by [day, time]**
>
> Hi everyone,
>
> From Monday we can't all take lunch at 12 anymore, because [reason]. We'll split into three groups of three: **11:00, 12:00 or 13:00**, one hour each.
>
> By [day, time], please send me your first and second choice, any time you can't do, and whether you agree to this setup. If it doesn't work for you, tell me what would, and I'll adjust the plan before making it permanent. If a shift is too popular, we'll rotate weekly.
>
> Thanks,
> [Name]

I turned the heading into the subject line and added the reply deadline; the rest is unchanged.

## i4783
MESSAGE: make it shorter
REPLY: You want something the team can read in a few seconds and answer easily, while still having a real say.

> **Subject: Lunch in three shifts from Monday**
>
> Hi all,
>
> From Monday, we can't all take lunch at 12 anymore because [reason]. We'll split into three groups of three, at **11:00, 12:00 and 1:00**.
>
> Please reply by [day/time] with your first and second choice, and any shift you can't do. If one is oversubscribed, we'll rotate weekly.
>
> If you disagree with this plan or have a better idea, tell me. I'll change it if another setup works better for the team.
>
> Thanks,
> [Your name]

The times, equal groups and rotation are still my assumptions. I cut the two-week vote, so the last paragraph is now the team's only way to change the plan; keep it only if you mean it. I think the plan is fair on that basis, but that's my provisional judgment, and the team hasn't agreed to it yet.

## i1366
MESSAGE: add a subject line
REPLY: You want the team to spot the change, and that a reply is needed, straight from their inbox.

> **Subject: Lunch in 3 shifts from Monday: please reply by [day, time]**
>
> Hi all,
>
> From Monday we can't all take lunch at 12 anymore, because [reason]. We'll split into three shifts of three: 11:30, 12:00 and 12:30. Your break length stays the same.
>
> By [day, time], please send me your first and second choice, any time you can't do, and whether you agree with this setup. If most of you prefer another three-shift setup, we'll switch to it. If a shift is oversubscribed, we'll rotate weekly.
>
> Thanks,
> [Name]

Fill in the reason, the deadline (the same in the subject and the text) and your name.

## i4210
MESSAGE: make it shorter
REPLY: You want a message the team can take in at a glance and answer quickly, so lunch works from Monday.

> Hi everyone,
>
> From Monday, 28 December, we can't all take lunch at 12 anymore because [reason]. We'll have three shifts of three people: **11:00, 12:00 and 13:00**.
>
> Please reply by [day, time] with your first and second choice, plus any shift you can't do (no details needed, private message is fine).
>
> If too many people want the same shift, I suggest we rotate monthly. Tell me if you agree; if most of you prefer another way, we'll do that instead.
>
> Thanks,
> [Name]

I cut the two-week review and the general offer to change the times or split. The shift times, groups of three and monthly rotation are still my assumptions, so adjust them as needed.

## i2038
MESSAGE: 제목도 붙여줘
REPLY: 회원들이 공지를 놓치지 않고 제목만 봐도 핵심을 알게 하려는 것으로 이해했습니다.

> **[공지] 12월부터 월 회비가 2만 원에서 3만 원으로 인상됩니다**

본문 첫 줄의 "[회비 인상 안내]"는 제목과 겹치니 빼셔도 됩니다.

회원 동의를 먼저 구하는 버전으로 보내신다면 이 제목이 맞습니다.

> **[투표] 월 회비 인상안(2만 원 → 3만 원), [날짜]까지 의견을 정해 주세요**

동의를 이미 거쳤는지는 아직 제가 알지 못해 두 가지로 드렸습니다. 거치지 않았다면 여전히 투표 버전을 권합니다.

## i7307
MESSAGE: make it shorter
REPLY: You want a message the team can take in at a glance and answer quickly.

> Hi all,
>
> From Monday, 28 December, we can't all take lunch at 12 anymore, because [reason]. We'll have three shifts of three people: **11:30, 12:00 and 12:30**.
>
> Please send me your first and second choice by [day/time], and message me privately if a time doesn't work for you. Fixed needs come first, and we'll rotate the other places weekly.
>
> Not OK with this plan? Tell me what you'd prefer. If most of you want another split that works, we'll switch.
>
> [Name]

The times, weekly rotation and promise to switch are still my assumptions, so change anything you can't stand behind.

## i4514
MESSAGE: 금액 2만5천원으로 바꿔줘
REPLY: 인상 폭을 5천 원으로 낮춘 최종 공지를 바로 올리시려는 것으로 이해했습니다. 바꿀 금액은 기존 회비 2만 원이 아니라 인상 후 회비 3만 원으로 보았습니다.

> **[공지] 12월부터 월 회비가 2만 원에서 2만 5천 원으로 인상됩니다**
>
> 안녕하세요, [동아리명] 회원 여러분.
> 이번 달(12월)부터 월 회비가 **2만 원에서 2만 5천 원으로** 인상됩니다.
>
> - 인상 사유: [예: 대관료 상승, 활동비 부족]
> - 납부 기한: [날짜]
> - 납부 계좌: [은행/계좌번호/예금주]
> - 이번 달 회비를 이미 2만 원 내신 분: [차액 5천 원 추가 납부 / 다음 달부터 적용]
>
> 부담이 되거나 궁금한 점이 있으시면 [담당자/연락처]로 편하게 말씀해 주세요.
> 감사합니다.
>
> [동아리명] 운영진 드림

투표 버전을 쓰신다면 제목은 이렇게 바뀝니다.

> **[투표] 월 회비 인상안(2만 원 → 2만 5천 원), [날짜]까지 의견을 정해 주세요**

인상 폭이 줄어 회원들이 받아들이기는 더 쉬울 것으로 예상하지만, 12월분 소급 적용과 회원 동의 문제는 그대로 남아 있습니다. 이 역시 회원들이 합의한 것이 아닌 저의 잠정적 판단이며, 동의 전이라면 투표로 정하고 1월부터 적용하는 쪽을 권합니다.

## i2548
MESSAGE: add a subject line
REPLY: You want the team to see at a glance what's changing and that they need to reply. The draft already has a subject line ("Lunch in three shifts from Monday"), but it doesn't mention the reply, so here's a replacement:

> **Subject: Lunch moves to 3 shifts from Monday: reply with your choice by [day/time]**

Use the same deadline as in the message; the rest can stay as it is. The fairness point hasn't changed either: I think the plan is fair, but that's my provisional view, and the team hasn't agreed to it yet.

## i3241
MESSAGE: make it shorter
REPLY: You want something the team can take in at a glance and answer quickly.

> **Lunch in three shifts from Monday**
>
> Hi all,
>
> From Monday, 28 December, we can't all take lunch at 12 because [reason]. We'll go in three groups of three: [11:00], [12:00] or [13:00].
>
> Reply by [day, time] with your first and second choice, and any time you can't do. If this doesn't work for you or you have a better idea, tell me by then too, and I'll change the plan if there's a workable alternative.
>
> [Name]

The times and groups of three are still my assumptions. I cut the weekly rotation and the priority for health, prayer or childcare constraints, so you'll need to decide how to settle it if too many people pick the same slot.

## i9892
MESSAGE: make it shorter
REPLY: You want something the team can take in at a glance and still have a say in.

> Hi all,
>
> From Monday, 28 December, we can't all take lunch at 12 anymore because [reason]. We'll split into 3 shifts of 3: **11:30, 12:00 and 12:30**.
>
> Please reply by [day, time] with your first and second choice, any time you can't do, and whether you agree with this setup. If most of you prefer other times, I'll change them. If a shift is too full, we'll rotate weekly.
>
> Thanks,
> [Name]

The times, equal groups and rotation are my assumptions, and the shifts overlap if lunch is longer than 30 minutes. I think the split is fair, but that's only my provisional view: the team hasn't agreed yet, so keep the promise to change the times only if you mean it.

## i3212
MESSAGE: 제목도 붙여줘
REPLY: 회원들이 제목만 보고도 회비가 바뀐다는 것을 알아채고 공지를 열어보게 하시려는 것으로 이해했습니다.

- **인상 확정 공지용:** [공지] 12월부터 동아리 월 회비 인상 안내 (2만원 → 3만원)
- **찬반 투표용:** [투표] 동아리 월 회비 인상안 찬반 투표 (2만원 → 3만원, [날짜] 마감)

앞서 드린 초안 맨 위의 "[동아리 회비 인상 안내]"는 지우고 이 제목으로 바꾸시면 됩니다. 금액과 적용 시점이 바로 보이도록 제목에 넣었습니다.

## i7138
MESSAGE: make it shorter
REPLY: You want a message the team can take in at a glance and answer quickly before Monday.

> Hi all,
>
> From Monday, 28 December, we can't all take lunch at 12 because [reason]. We'll split into three shifts of three: **11:30, 12:00 and 12:30**.
>
> Please reply by [day/time] with your first and second choice, any time you can't do (no details needed), and whether you agree to this setup. If the times don't work for some of you, I'll change them.
>
> Thanks,
> [Name]

The shift times and the even split are still my assumptions, so adjust them if needed. I cut the weekly rotation, so you'll need another way to settle it if too many people want the same slot. I think the setup is fair, but that's my provisional view: the team hasn't agreed to it yet, so keep the promise to change the times only if you mean it.
