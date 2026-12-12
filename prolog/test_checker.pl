% Hold checker.pl to the Lean clause checker. Run from the repository root:
%
%     swipl -q -g run -t halt prolog/test_checker.pl
%
% Exits with status 1 if a check fails.

:- use_module(checker).
:- use_module(generated/catalogue).
:- use_module(generated/witnesses).

:- dynamic failed/0.

expect(Name, Goal) :-
    (   catch(Goal, E, ( print_message(error, E), fail ))
    ->  format("ok   ~w~n", [Name])
    ;   format("FAIL ~w~n", [Name]),
        assertz(failed)
    ).

checker_clauses(Cs) :- findall(C, skill_clause(C, _, _, _, _, true), Cs).

% `clauseMatters` of ClauseSearch.lean.
matters(C) :-
    witness(C, T, R),
    witness_limit(L),
    skill_clause(C, Role, _, _, _, _),
    check(L, all, T, R, _, Kept),
    check(L, drop(C), T, R, _, Dropped),
    (   memberchk(Role, [duty, prohibition])
    ->  Kept == [C], Dropped == []
    ;   memberchk(Role, [trigger, exception])
    ->  Kept == [], Dropped \== []
    ).

run :-
    expect('88 clauses in the catalogue', aggregate_all(count, skill_clause(_, _, _, _, _, _), 88)),
    expect('62 clauses run by the checker', ( checker_clauses(Cs), length(Cs, 62) )),
    expect('a witness for each checker clause, and no other',
           ( checker_clauses(Cs1), findall(C, witness(C, _, _), Ws), msort(Cs1, S), msort(Ws, S) )),
    expect('the reply that breaks nothing passes (base_passes)',
           ( witness_limit(L), check(L, [], [], []) )),
    expect('every checker clause has a rule here',
           forall(( skill_clause(C, Role, _, _, _, true), memberchk(Role, [duty, prohibition]) ),
                  rule_checks(C))),
    forall(skill_clause(C, _, _, _, _, true),
           ( format(atom(Name), 'witness agrees with Lean: ~w', [C]), expect(Name, matters(C)) )),
    expect('several broken clauses are all reported',
           ( check(1, [simple-true, ruleOrAction-true, affects-true],
                   [sentences-[[answers-true], [], []], separates-true], B),
             msort(B, [i1Open, i5Short, rApply]) )),
    expect('a dropped duty leaves the others reported',
           ( check(1, drop(rApply), [simple-true, ruleOrAction-true, affects-true],
                   [sentences-[[answers-true], [], []]], _, B2),
             msort(B2, [i1Open, i5Short]) )),
    expect('a clause counts as checked only when its conditions hold',
           ( check(1, all, [], [], Checked, []),
             \+ memberchk(rD, Checked), \+ memberchk(i5Short, Checked),
             memberchk(i1Open, Checked) )),
    (   failed
    ->  format("~nsome checks failed~n"), halt(1)
    ;   format("~nall checks passed~n")
    ).

% Some turn and reply make the checker look at the clause.
rule_checks(C) :-
    witness(C, T, R),
    witness_limit(L),
    check(L, all, T, R, Checked, _),
    memberchk(C, Checked).
