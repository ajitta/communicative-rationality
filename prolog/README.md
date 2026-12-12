# Prolog clause checker

A checker that holds one reply against the clauses of the skill's Activation and
Principles sections (0.3.2). The clauses are the 88 of the Lean model in `lean/`
(`lean/CommunicativeRationality/Clauses.lean`); this directory turns that catalogue
into SWI-Prolog and adds a way to get the facts about a real reply.

The shipped skill is now 0.3.3 (`docs/evals/2026-12-12-principles-0.3.3`). Its two
added sentences are not clauses of their own here: `tDistinguish` and `rProvisional`
already ask what they ask for, and the catalogue still follows the Lean model of
0.3.2. The shipped skill is now 0.3.4 (`docs/evals/2026-12-12-principles-0.3.4`), whose
consent sentence carries the words of the `how_obtain` question; `rHow` and that
question are unchanged.

It scores replies after they are written. It does not run inside the skill and does
not block a reply.

```sh
python prolog/gen_catalogue.py           # writes generated/catalogue.pl and witnesses.pl from the Lean source
python prolog/gen_catalogue.py --check   # fails when the generated files are out of date
swipl -q -g run -t halt prolog/test_checker.pl
```

`gen_catalogue.py` reads the Lean source text; it does not need a Lean toolchain.
SWI-Prolog 9 is needed for the checker and its tests (`swi-prolog-core` on Ubuntu).

## Files

| File | What it is |
|---|---|
| `gen_catalogue.py` | Reads `ClauseId.all`, `ClauseId.info`, the judgments and the witnesses from `lean/` and the clause words from `lean/generated/CLAUSES.md` |
| `generated/catalogue.pl` | The 88 clauses: role, tier, operations, judgments, whether the checker runs it, and its words |
| `generated/witnesses.pl` | The 62 turn-and-reply pairs of `ClauseSearch.lean`, one per clause the checker runs |
| `checker.pl` | `check/6`: the clauses that were checked and the ones broken for one turn and reply. A port by hand of `fineCheckWith` |
| `test_checker.pl` | Checks the port against the 62 witnesses: each clause gives the result Lean proves for it (`every_clause_matters`) |
| `questions.json` | 25 questions a reader answers about a reply, each tied to a judgment of the model |
| `reader.py` | Splits a reply into sentences, builds the reading sheet, takes the majority of three readers, checks quotes, builds the checker's case |
| `run_cases.pl` | Runs the checker over a file of cases |

## What the Prolog rules decide and what a reader decides

The Lean report puts 44.6% of the rule text in clauses that are judgments only. The
checker does not change that. Of the 62 clauses it runs:

- **Decided by the rules alone:** counting, once the reply is split into sentences
  (`reader.split_sentences`, a simple rule about line breaks and full stops): the
  one-sentence count of the Activation reply to an invocation without a request, and
  the count behind `i5Short` against a limit the caller sets. Even `i5Short` leans on
  a reader, because it counts the sentences after the opening and a reader says
  whether the first sentence is that opening.
- **Decided by the rules over a reader's answers:** everything else that was
  measured. The rules compute where a sentence stands (`i1Open`, `i5Direct`), how
  many there are (`i1One`), whether every affected party and every material item is
  covered (`rParties`, `rMissing`, `sDisclose`), and which duty applies under which
  condition (rightness only for a rule that affects others, (U) only for moral norms,
  the short answer only for a simple question). Whether a sentence names a purpose,
  whether a claim has a reason, whether an assessment is provisional: a reader says
  so, and the checker takes the answer.
- **Not decided here:** whether a reported check or action occurred needs a record of
  the session, which the eval runs do not have. External verification and
  counterevidence, items 3, 4 and 6 and the Activation reply without a request have
  rules in the checker and witnesses in the tests, but no question in
  `questions.json` feeds them.

The rules are held to the Lean model in one way only: on the 62 witnesses, dropping
the clause changes the result exactly as the Lean theorem says. Two programs that
agree on 62 cases can differ elsewhere.

The first use is `docs/evals/2026-12-12-prolog-clause-checker`.
