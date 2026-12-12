# SKILL.md built from the clause structure

Written by `lake exe gen` from `CommunicativeRationality/Patterned.lean`. Do not edit by hand.

`generated/SKILL.patterned.md` renders each clause of `Clauses.lean` from fields (a form with subject, verb and object, or an imperative, a question or a phrase) through fixed patterns. Conditions are said once, by the pattern, from the triggers a group lists; negation, "only" and exception words are placed by the patterns from the clause's role. The text has not been run, so nothing here says it works as well as the shipped text.

## Words per sentence

| Text | Sentences | Words | Average | Longest | Over 20 words |
|---|---:|---:|---:|---:|---:|
| generated/SKILL.md (shipped wording, item 4 from the model) | 39 | 786 | 20.2 | 73 | 14 |
| generated/SKILL.candidate.md (cuts applied) | 39 | 731 | 18.7 | 46 | 14 |
| generated/SKILL.readable.md (short sentences) | 89 | 847 | 9.5 | 20 | 0 |
| generated/SKILL.patterned.md (patterns over fields) | 76 | 908 | 11.9 | 30 | 5 |

Sentences over 20 words in the patterned text:

- 22 words: Apply the Principles to every reply in the conversation, from the message that invokes the skill until the user says to stop.
- 30 words: (U) Could all affected parties jointly and freely accept the foreseeable consequences and side effects of the norm's general observance for each person's interests and values, compared with known alternatives?
- 25 words: The other skill stays in use until the work the other skill defines is delivered or the user stops or sets aside the other skill.
- 23 words: The other skill is also in use for each later message from the user that the other skill's text says how to handle.
- 21 words: If the other skill's text addresses an aspect of the task, the other skill governs the aspect instead of the Principles.

The patterned text is longer than the short-sentence text because no word may refer outside its sentence: "it", "its", "they" and "them" become the noun again ("the other skill", "the Principles").

## Where the words come from

Words of the rendered text, headings included and the frontmatter's other keys excluded:

| Origin | Words | Share |
|---|---:|---:|
| patterns (keywords, "does", "is", "can", question labels) | 163 | 16% |
| lists computed from the model | 94 | 9% |
| hand-written leaves of clauses | 594 | 59% |
| reasons | 48 | 5% |
| sentences the model leaves unmodelled | 89 | 9% |
| words around a computed list, and new headings | 26 | 3% |
| total | 1014 | 100% |

Of the 88 clauses with leaves, 15 have a row in `CHECK.md`; the others use their clause's shipped content words.

## What the kernel checks

- `patterned_states_each_clause_once`: each of the 88 clauses is placed exactly once: in a sentence, a lead, a heading, or a slot of another clause's form.
- `patterned_modality_matches_role`: for every clause, the keywords it owns match the role `Clauses.lean` gives it. A prohibition owns one negation ("do not", "not", "cannot"), or one "only" if its shipped words restrict; a duty owns none; a trigger owns one condition word ("if", "when", "where", "and", "from") unless it is said as an attribute; an exception owns one exception word ("except when", "after", "until", "instead of", "never"); no other clause owns these words. `i6NoFalseReport` owns a second negation, which its definition computes (`noFalseReport_inner_negation`).
- `patterned_no_unowned_modality`: no lead, heading or computed sentence carries a modality word of its own.
- `grouping_matches_checker`: for each of the 41 duties and prohibitions the checker runs, and each of its 19 triggers, the trigger is among the conditions the text says the clause under exactly when switching the trigger off at the clause's witness changes the checker's verdict on the clause. So every list says its clauses under exactly the conditions that guard them, and no condition reaches a clause it does not guard.
- `exceptions_match_checker`: the same for the two exceptions the checker runs, `ackExempt` and `i5AfterOpening`.
- `patterned_slotted_conditions_at_home`: a condition said inside another clause's words is said inside a clause of the group it guards.
- `scoped_outside_checker`: 5 clauses are placed under a condition without the checker to test it: `i6Governs`, `i6Complete`, `i6OnlyListed`, `i6Otherwise`, `i6RightnessOnly`. They are rows in `CHECK.md`.
- `patterned_reasons_placed`, `patterned_keeps_each_unmodelled_once`: as for the short-sentence text.

`lake exe tests` adds the string checks: no leaf of a clause contains a modality word ("not", "never", "only", "except", "unless", "must", "cannot", "nor", "otherwise"), and no sentence contains a word that refers outside it ("it", "they", "this", "these", "otherwise", "then", "so", "such", "same" and others, and "that" as a demonstrative).

## What is not checked

That a leaf means its clause: the hand-written subjects, verbs and objects. `CHECK.md` lists where they depart from the shipped words. The two-way test of grouping covers the clauses the checker runs; five clauses outside it are placed by reading. The model's own limits hold as before: it takes the reply already divided into sentences, statements and reports.
