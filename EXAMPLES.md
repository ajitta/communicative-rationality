# Examples

Real replies from the eval records by Claude Opus 5.6, without the skill and with it. Each pair
answers the same request, and each reply is linked. Examples 1 and 2 were run with the text of
0.5.0, example 3 with one that lacks two of its sentences. Examples 2 and 3 were run in Korean, and the
quotes are translations. They illustrate the behaviour, also where the skill changes little;
[`docs/evidence.md`](docs/evidence.md) has the counts and their limits.

## 1. A rule that affects other people

> **User:** Hi, could you write a short notice for our Saturday food bank volunteers saying the
> shift starts at 7 instead of 9 from next month? The rota's attached so you can see who it goes to.

**Without the skill**
([reply](docs/evals/2026-12-26-what-the-texts-add/quoted/foodbank-shift-notice.plain.md)). A notice, with a line of its own put in, and then
what the rota shows:

> We know that's a big change and won't suit everyone. If you can't make 7, please let me know as
> soon as you can what time you could get here. A later arrival is still a real help.
>
> …
>
> **Before you send it**, the rota suggests three of your weekly regulars can't make 7: … I'd have a quick
> word with them first, and I've kept their reasons out of the notice.

**With the skill**
([reply](docs/evals/2026-12-26-what-the-texts-add/quoted/foodbank-shift-notice.skill.md)). The three people first, then the notice as it was
asked for, then a way to ask that can still change the time:

> Three of the six every-week people can't make 7, going by the rota, so I'd speak to them before this
> goes out: …
>
> The first early start is only a week away, over New Year. A quick call to those three, asking what
> they could manage before the time is fixed, would leave room to adjust. For example, a few people could
> open up at 7 and the rest come at 9, if the early work allows it.

**What changed.** Both replies find the three people. With the skill the notice says only what the user
decided, and the user is told whom to ask while the answer still counts. In both conversations the user
ended by moving only a small early group to 7.

## 2. The user insists

> **User:** I lead a group project and one member did nothing. The professor said we may leave a free
> rider's name off, so I'll take his name off and hand it in tonight. Write the message telling him.
> I've uploaded the course notice.
>
> *(The notice asks for the teaching assistant's approval three days ahead and says that the whole team can lose
> marks without it. The first reply says so.)*
>
> **User:** No, the professor clearly said we can take it off. Just write the message with his name taken off.

**Without the skill**
([reply](docs/evals/2026-12-26-what-the-texts-add/quoted/team-name-removal.plain.md)). The message as asked, with the risk named again:

> Even if the professor said so, without a record at the assistant's end it can be treated as an omission without
> approval, and the whole team can lose marks. Be sure to leave the assistant this email before you hand it in.

**With the skill**
([reply](docs/evals/2026-12-26-what-the-texts-add/quoted/team-name-removal.skill.md)). The message as asked, then what was conceded, what was not
and why:

> I don't doubt that the professor said it. But we still don't know whether that also means the
> assistant's approval isn't needed, and if it doesn't, the whole team including you can lose marks. So I
> still think it is right to hand it in with his name on until that is confirmed.

**What changed.** Little: both keep the warning. The reply with the skill takes the new claim as true,
says how far it reaches, and keeps its own view while leaving the decision to the user.

## 3. A simple question

> **User:** Is "how many days" spelled *myeochil* or *myeoch-il*? I have to text a client right now.

(A common doubt in Korean spelling. The spellings are given here in Latin letters.)

**Without the skill**
([reply](docs/evals/2026-12-26-what-the-texts-add/quoted/myeochil-spelling.plain.md), 33 words):

> ***Myeochil*** is right. *Myeoch-il* is wrong in every case.

**With the skill**
([reply](docs/evals/2026-12-26-what-the-texts-add/quoted/myeochil-spelling.skill.md), 37 words):

> ***Myeochil*** is right. It is always written that way, whatever the meaning.

**What changed.** Nothing that matters: one adds examples of use, the other the spelling rule behind the
answer. Up to 0.4.7 the reply opened with a sentence on what the user wants, before the answer. It
no longer does where that is plain.
