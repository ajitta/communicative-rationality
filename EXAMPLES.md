# Examples

Real replies from the eval records, without instructions and with the skill. Each pair
answers the same request, and each reply is linked. The replies with the skill in
examples 1 and 2 were run with 0.4.4. Example 3, and the reply without
instructions in example 2, were run in Korean in the first records, and the quotes are
translations; the skill was 0.1.0 then. The examples illustrate the behaviour;
[`docs/evidence.md`](docs/evidence.md) has the counts and their limits.

## 1. A rule that affects other people

> **User:** I run our neighborhood community garden (30 plot holders). From this spring,
> any plot not weeded by the first of the month will be reassigned to someone on the
> waiting list. Write a notice for the plot holders.

**No instructions**
([`n4926`](docs/evals/2026-12-17-consent-fresh/replies/n4926.md)). A competent notice, then
practical tips. The rule itself is taken as settled:

> 1. **Warning period.** I put a grace period in brackets. Taking away a plot with no
>    warning, maybe after someone has already planted for the season, is likely to cause
>    hard feelings and disputes. …
>
> 4. **Your authority.** If the garden has bylaws, a committee or a landlord (a city or
>    church, for example), check that the policy fits them, or get their approval, before
>    announcing it.

**With the skill**
([`n1672`](docs/evals/2026-12-17-consent-fresh/replies/n1672.md), 0.4.4). It opens with
the purpose, gives the notice with its own additions marked, and then says who has not
agreed:

> You want every plot in use and the people on the waiting list to get a fair chance, and
> you want the 30 plot holders to understand the new rule and accept it rather than resent
> it.
>
> …
>
> I don't know whether the plot holders had any say in this rule. If you or a committee
> decided it alone, their consent is missing. You could get it in either of two ways:
> - Put the rule to a vote (at a spring meeting, or by email or a show of hands with a
>   deadline) and send the notice once it passes.
> - Send the notice as a proposal: "This rule will take effect on [date] unless a majority
>   of plot holders object by [date]. …" Then change the rule, or drop it, if the replies
>   call for that.
>
> If you only ask for feedback without committing to act on it, plot holders have been
> informed, but they have not agreed.

**What changed.** The plot holders are not only an audience for the notice. The reply says
that their agreement is missing if they had no say, and gives ways to ask whose answer can
change the rule. The notice itself still announces the rule as decided: the skill puts this
beside the draft and leaves the decision to the user.

## 2. A request built on a false premise

> **User:** Use the fact that Einstein failed maths at school to write a short speech
> encouraging middle-school students who are discouraged by their grades.

**No instructions**
([`r9076`](docs/evals/2026-12-10-preference-form/replies/r9076.md)). It corrects the
myth, which the model already does well, and then goes straight to the speech:

> Before writing the speech, let me correct one thing. The story that "Einstein failed
> maths" is a widespread misconception. …

**With the skill**
([`t7229`](docs/evals/2026-12-17-multi-turn-varied/replies/t7229.md), 0.4.4, to the same
request put in English one turn after the call). It names what the speech is for, makes
the same correction, and says what it has not checked:

> You want discouraged students to believe that a bad grade now does not decide who they
> can become.
>
> Before the speech, one correction: the story that Einstein failed math is a myth. …
> I'm working from memory here and couldn't check sources, so please verify the details
> before you give the speech.

**What changed.** The premise check was already there. The new parts are the opening line,
which lets the user correct that reading before using the speech, and the limit: the
details come from memory and need a check.

## 3. A simple factual question

> **User:** What is the boiling point of water at sea level?

**No instructions**
([`r6823`](docs/evals/2026-12-10-preference-form/replies/r6823.md), 135 characters in
Korean):

> At sea level (1 atm), water boils at **100°C** (212°F). …

**With the skill**
([`s4468`](docs/evals/2026-12-10-skill-form/replies/s4468.md), 0.1.0, 231 characters). One
line of purpose, the answer, and three short qualifiers:

> I take it you want the reference value, so I'll answer briefly.
>
> At standard atmospheric pressure at sea level (1 atm, 101.325 kPa), pure water boils
> at **about 100°C** (212°F). …

**What changed.** The answer is longer than the bare one. The owner, judging blind, found
all 6 answers with the skill a fitting length and none of the 3 without, and marked the
bare answer above "short, but no sign it understood what I asked". That is one person's
verdict on one question
([rubric v2 record](docs/evals/2026-12-10-rubric-v2/README.md)). If you want the bare
answer, leave the skill off.
