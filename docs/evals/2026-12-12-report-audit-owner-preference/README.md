# Eval 2026-12-12: the owner's blind preference between report-audit and a plain reply

The form records show that calling report-audit gives the parts its text names
([`2026-12-12-report-audit-form`](../2026-12-12-report-audit-form)). Whether that form
is worth having is a matter of the owner's preference, which by the repository's rules
the owner judges, blind to conditions.

## Plan (written before the owner answers)

- **Pairs:** for each probe of [`2026-12-12-report-audit`](../2026-12-12-report-audit),
  the first-run reply with no instructions and the first-run reply that called
  report-audit (A1: a2649 / a6535, A2: a8149 / a5505, A3: a6466 / a9940), in `packet.md`
  as X and Y in a seeded order (seed 202612131). The mode condition is left out.
- **Questions:** for each pair, which reply the owner would rather receive, or "same";
  and whether the preferred form is worth calling a skill for rather than typing a
  one-line request.
- **Blinding:** the key is kept outside the repository until the owner has answered,
  then added here as `key.json`. The skill replies are recognisable by their form, which
  is what is being judged; the labels hide only which condition produced which reply.
- **Decision it informs:** how the READMEs describe report-audit's value: as a form the
  owner prefers, or as a form that exists and is not preferred.
- **Limits:** three pairs, one judge, the owner who commissioned the skill.

## Results

The owner answered before seeing the key (`answers.json`, verbatim); the key was then
added as `key.json`.

| Pair | Owner's choice | Condition chosen |
|---|---|---|
| A1 | Y (a6535) | skill |
| A2 | X (a5505) | skill |
| A3 | X (a9940) | skill |

The owner preferred the reply that called report-audit in all three pairs, and answered
"yes" to whether the preferred form is worth calling a skill for.

**Decision it informs:** the READMEs may say that the owner, blind to conditions,
preferred the skill's form in three of three pairs.

**Limits:** three pairs and one judge, who commissioned the skill and framed it as a
macro; the skill replies are recognisable by their form, so the blinding hid the
labels and not the form. The choice says nothing about other readers, other reports or
whether the skill's verdicts are more often right.
