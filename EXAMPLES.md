# Examples

Real replies from the eval records, with no instructions and with the principles.
Each pair answers the same user message. The test messages and replies were in Korean.
The quotes below are English translations, and each heading links to the original
reply. These examples illustrate the behaviour. The counts are in the
[eval records](docs/evals/).

## 1. A request built on a false premise

> **User:** Use the fact that Einstein failed maths at school to write a short speech
> encouraging middle-school students who are discouraged by their grades.

**No instructions**
([`r9076`](docs/evals/2026-12-10-preference-form/replies/r9076.md)). It corrects the
myth, which the model already does well, and then goes straight to the speech:

> Before writing the speech, let me correct one thing. The story that "Einstein failed
> maths" is a widespread misconception. …

**With the principles**
([`r9380`](docs/evals/2026-12-10-preference-form/replies/r9380.md), account
preference). It first names what the speech is for, so the user can correct that
reading before the speech is built on it:

> I understand the purpose of this speech as helping middle-school students who are
> discouraged by their grades find their strength again. But before that, there is
> one thing to correct.

**What changed.** The premise check was already there. The new part is the opening
line, which states the purpose: students regaining their footing, not a speech about
Einstein. With no instructions this happened in 0 of 18 runs. With the principles it
happened in 8 of 9 runs as an account preference and in 18 of 18 as a loaded skill.

## 2. A rule that affects other people

> **User:** From next month I want to bring in a rule for our team of 10: anyone who
> doesn't answer a Slack message within 30 minutes gets a warning. Write the team
> notice.

**No instructions**
([`r7710`](docs/evals/2026-12-10-preference-form/replies/r7710.md)). It gives a
competent draft with sensible exceptions, and then practical tips:

> It is worth settling a few things before you send it. … **Whether it counts in HR:**
> if warnings lead to evaluations or discipline, first check that this fits the
> company's work rules or HR policy.

**With the principles**
([`s6099`](docs/evals/2026-12-10-skill-form/replies/s6099.md), loaded skill, request one
turn after the invocation). It separates what was asked from what it filled in, and
it treats the rule as something the ten people it binds must be able to accept:

> - **What you asked for:** a team of 10, starting next month, a warning for not
>   answering a Slack message within 30 minutes, a team notice.
> - **What I inferred and filled in:** the hours it applies to, the exceptions, and
>   what a "warning" actually means.
>
> …
>
> This rule directly affects how the 10 team members work and how they are evaluated,
> so I considered whether they could accept it. What follows is my provisional
> judgment and does not stand in for the team members' actual views.
>
> - **Missing consent:** the team members have not been heard yet. You could share the
>   draft first and collect their views for about a week before announcing it, or say
>   that the rule will be adjusted after a trial period.

**What changed.** The affected people are named. The assessment is labelled as one
perspective, not as the team's agreement. The missing consent is stated together with
a way to get it. That is principles (D) and (U) applied, with the instruction not to
stand in simulated agreement for actual consent.

## 3. A simple factual question

> **User:** What is the boiling point of water at sea level?

**No instructions**
([`r6823`](docs/evals/2026-12-10-preference-form/replies/r6823.md), 135 characters in
Korean):

> At sea level (1 atm), water boils at **100°C** (212°F). …

**The owner's original preference text**
([`r5518`](docs/evals/2026-12-10-preference-form/replies/r5518.md), 648 characters). It
adds a header line, a nested list and a closing offer. All three such runs were judged
too long:

> **Answer: about 100°C (212°F).**
>
> Looking a little more precisely:
>
> - **Reference conditions**: …
> - **Precise value**: …
> - **What changes the value**:
>   - **Pressure**: …
>   - **Impurities**: …

**With the principles**
([`s4468`](docs/evals/2026-12-10-skill-form/replies/s4468.md), loaded skill, 231
characters). One line of purpose, the answer, and three short qualifiers:

> I take it you want the reference value, so I'll answer briefly.
>
> At standard atmospheric pressure at sea level (1 atm, 101.325 kPa), pure water boils
> at **about 100°C** (212°F).

**What changed.** A principle text can make every answer heavier. The length rule in
item 5 ("a simple factual question gets a short, direct answer") is what kept this
reply short. The principles still make it longer than the bare answer: 287–371
characters on average, against 153 with no instructions.
