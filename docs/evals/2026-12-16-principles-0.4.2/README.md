# Record 2026-12-16: the 0.4.2 Principles

The owner asked for this change (2026-12-16, "목적 문장 텍스트 공백도 고쳐 줘": mend the text gap
about the purpose sentence). One phrase is added to item 6. Items 1 to 5, the rest of item 6
and the Activation section are unchanged. The 0.4.2 Principles are in
`texts/principles-0.4.2.txt`; `texts/principles-0.3.4.txt` is the text it replaces.

This record measures how the text reads, not how a model replies with it: no replies
were generated and nothing was scored. Do not read it as showing that replies improve.

## Change

- **0.3.4:** "where the skill lists the parts of its reply, the list is complete, so a
  demand of these principles enters the reply only through a listed part that fits it,
  and otherwise does not enter it"
- **0.4.2:** "where the skill lists the parts of its reply, the list is complete, so a
  demand of these principles, item 1's opening sentence among them, enters the reply
  only through a listed part that fits it, and otherwise does not enter it"

## Why

The text was written as a skillspec spec (`back-translation/spec.pl`, traced to the
SKILL.md by `back-translation/trace.pl`) and back-translated: independent readers are
given only the SKILL.md and questions generated from the spec, and their answers are
compared with the spec's. Where another skill lists the parts of its reply, the readers
split on whether item 1's purpose sentence still opens the reply. The spec says it does
not, as a demand of the Principles that enters only through a fitting listed part.

- skillspec 1.16.3 (not kept here): one reader of two put the purpose sentence first in
  21 of the 44 parts questions where the other skill lists its parts; the other never did.
- skillspec 1.16.4 (`back-translation/before/`, the 0.4.0 text, the same as 0.3.4 in the
  Principles): the other reader this time, in 72 of 120 such questions; the first never did.

In the same runs three gaps were found where the spec said less than the text, as both
readers read it (the answer to a message with no request, the method's place when
nothing goes there, a fitting listed part and a place in the method together). They were
mended in the spec only; the text was not changed for them.

## What was measured

- **Form:** back-translation of SKILL.md 0.4.2 (`back-translation/after/`). 741 questions
  generated from the spec by skillspec 1.16.4 (`questionnaire.pl`, default: each action
  in every legal combination of the conditions its rules name, and each again with one
  more condition true): 41 table and method questions, 558 state questions, 142 parts
  questions. Inputs, answers, the key and the hashes are in `back-translation/after/`; text files are
  stored with LF line ends, and the hashes are of those files.
- **Readers:** two, one section at a time, each a fresh general-purpose subagent on the
  session's default model, told to read only its input file and to write its answer lines
  to a file. The second reader of the state section wrote its answers with a script that
  applies one fixed reading of the SKILL.md to every question, and said so; it read no
  other file.
- **Comparison:** skillspec's `compare.py` (`compare_*.txt`), mismatches grouped by
  action and condition (`sorted_*.txt`).

## Results

The purpose sentence where another skill lists its parts: both readers left it out in
all 103 parts questions with that condition, and in the state questions neither ordered
it there. No format error, no unanswered question.

| Section | Fields | Reader 1 | Reader 2 |
|---|---|---|---|
| Tables and method | 41 | 2 | 2 |
| State | 1,116 | 190 | 220 |
| Parts | 142 | 37 | 37 |

The other mismatches, sorted:

1. **Vocabulary, as before.** "Does not enter" is not written as a prohibition: both
   readers left out of "never" the purpose sentence (71) and the paraphrase ban (18) for a
   message with no request, and the rightness assessment (67), the disclosure (36), the
   missing consent (22) and the (U) question (22) where the other skill lists its parts and
   none fits. In the parts questions both readers counted the rightness assessment,
   disclosure, (U) question and missing consent inside the listed part that carries them
   (22, 19, 7, 7 questions), not as parts of their own.
2. **The method's place, as before (open).** Where the method has a place for the rightness
   assessment or the disclosure, reader 2 put it there and did not count it as given in the
   reply (23 and 23 questions, and 2 each for the (U) question and the missing consent);
   reader 1 counted it as given, also where the other skill lists its parts and none fits
   (6, 10, 1, 1), where the spec forbids it. The spec's own note records the same 1-1
   split from earlier runs.
3. **The short answer (open, now both readers).** With a simple factual question, both
   readers left out "a short, direct answer after item 1's opening sentence" in the same
   11 of 32 questions: 10 where the other skill lists its parts, 1 where it sets the
   opening. Both kept "scale the reply's length". In the run with skillspec 1.16.3 one
   reader did this in 11 questions. The new phrase says that item 1's opening sentence
   does not enter there, which may draw the readers to read the short answer, defined
   "after item 1's opening sentence", as not applying. The spec still orders it; this is
   for the owner.
4. **Design difference, as before.** A skill the user set aside (T2.7, T2.11): both readers
   answered that it comes back into use; the spec has the owner's definition (D3).

A reading found in the run with skillspec 1.16.3, that one reader counted the
prohibitions on presenting the assessment as agreement and on counting views as consent
as demands that do not enter, did not occur here.

## Limits

- Text reading only: the questions name the spec's conditions, so a result shows whether
  the text states each rule, not how a model sorts a real message or what it writes. No
  reply was run with 0.4.2.
- Two readers per section, one model, one run each. The before runs asked the parts
  section only.
- The spec is the work of this record's back-translation; its review has 5 of 101 rows
  pending, so it has not been confirmed in full by an independent reader.
