% Run the checker over a file of cases. Used by reader.py:
%
%     swipl -q -g "main('cases.pl', 3)" -t halt prolog/run_cases.pl
%
% The file holds case(Id, Turn, Reply) facts. One line per case goes to standard
% output: the id, the clauses checked and the clauses broken, separated by tabs.

:- use_module(checker).

main(File, Limit) :-
    read_cases(File, Cases),
    forall(member(case(Id, T, R), Cases),
           ( check(Limit, all, T, R, Checked, Broken),
             atomic_list_concat(Checked, ',', C),
             atomic_list_concat(Broken, ',', B),
             format("~w\t~w\t~w~n", [Id, C, B]) )).

read_cases(File, Cases) :-
    setup_call_cleanup(open(File, read, In), read_all(In, Cases), close(In)).

read_all(In, Cases) :-
    read_term(In, Term, []),
    (   Term == end_of_file
    ->  Cases = []
    ;   Cases = [Term|Rest],
        read_all(In, Rest)
    ).
