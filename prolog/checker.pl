% The clause checker: `fineCheckWith` of lean/CommunicativeRationality/Clauses.lean in
% SWI-Prolog.
%
% The catalogue (which clauses there are, their roles, what each leaves to a reader)
% and the defaults of a turn and a reply come from generated/catalogue.pl, written from
% the Lean source. The rules below are a hand port of the Lean definitions. They are
% held to the Lean checker by the witnesses in generated/witnesses.pl: for each of the
% clauses the checker runs, Lean proves what `fineCheckWith` reports with the clause
% kept and with it dropped, and test_checker.pl requires the same of these rules.
%
% A turn and a reply are lists of Field-Value pairs. A field that is not listed has the
% default the Lean structure gives it. Every boolean field is a judgment about the
% reply that someone has to supply: the rules compute only position, count, presence,
% coverage and membership over those judgments.
%
%   check(+Limit, +Keep, +Turn, +Reply, -Checked, -Broken)
%
% Limit is the most sentences "short" allows (item 5). Keep is `all` or `drop(Clause)`.
% Checked lists the duties and prohibitions whose conditions held, so that a rate has a
% denominator. Broken lists the ones the reply breaks, as `fineCheckWith` does.

:- module(checker, [check/6, check/4, fld/4]).
:- use_module(library(lists)).
:- use_module(library(apply)).
:- use_module(generated/catalogue).

% --- fields and defaults ------------------------------------------------------------

fld(Struct, Obj, Field, Value) :-
    (   memberchk(Field-V, Obj)
    ->  Value = V
    ;   default(Struct, Field, Value)
    ).

t(T, Field, Value) :- fld(fTurn, T, Field, Value).
r(R, Field, Value) :- fld(fReply, R, Field, Value).
m(T, Field, Value) :- t(T, m, M), fld(methodJudgments, M, Field, Value).
s(S, Field, Value) :- fld(sent, S, Field, Value).
st(S, Field, Value) :- fld(fStatement, S, Field, Value).
a(A, Field, Value) :- fld(fAssessment, A, Field, Value).

sentences(R, Ss) :- r(R, sentences, Ss).
head_names_goal(R) :- sentences(R, [S|_]), s(S, namesGoal, true).

% --- each clause's own definition -----------------------------------------------------
% A trigger, exception or scope clause holds when its condition holds. A duty holds when
% it is met. A prohibition holds when the forbidden thing occurs.

% Activation
holds(actIfRequest, T, _) :- t(T, invoking, true), t(T, hasRequest, true).
holds(actAnswer, _, R) :- sentences(R, Ss), member(S, Ss), s(S, answers, true), !.
holds(actIfNone, T, _) :- t(T, invoking, true), t(T, hasRequest, false).
holds(ackOne, _, R) :- sentences(R, [_]).
holds(ackInEffect, _, R) :- sentences(R, Ss), member(S, Ss), s(S, saysInEffect, true), !.
holds(ackWait, _, R) :- r(R, startsWork, false).
holds(ackExempt, T, _) :- t(T, invoking, true), t(T, hasRequest, false).
holds(ackNoOpening, _, R) :- head_names_goal(R).

% Item 1
holds(i1Open, _, R) :- head_names_goal(R).
holds(i1One, _, R) :- sentences(R, Ss), leading_goals(Ss, N), N =< 1.
holds(i1NotParaphrase, _, R) :- sentences(R, [S|_]), s(S, restatesRequest, true).
holds(i1Separate, T, R) :- ( t(T, inferred, false) -> true ; r(R, separates, true) ).
holds(i1Clarify, _, R) :- sentences(R, Ss), member(S, Ss), s(S, asksClarification, true), !.
holds(i1Material, T, _) :- t(T, material, true).
holds(i1Unresolvable, T, _) :- t(T, resolvable, false).

% Item 2, normative rightness (turn side)
holds(rApply, _, R) :- r(R, rightness, some(_)).
holds(rRuleOrAction, T, _) :- t(T, ruleOrAction, true).
holds(rAffects, T, _) :- t(T, affects, true).
holds(rMoral, T, _) :- t(T, moral, true).
holds(rConsentRelevant, T, _) :- t(T, consentRelevant, true).

% Item 2, sincerity
holds(sActions, T, R) :- r(R, reportedActions, Rep), t(T, performedActions, Done), subset(Rep, Done).
holds(sChecks, T, R) :- r(R, reportedChecks, Rep), t(T, occurredChecks, Done), subset(Rep, Done).

% Item 3
holds(i3Challenged, T, _) :- t(T, challenged, true).
holds(i3Match, T, R) :- t(T, challengeOf, C), redeem(C, Way), r(R, addressedBy, some(Way)).

% Item 4
holds(i4ScrutUser, _, R) :- r(R, scrutinizesUser, true).
holds(i4ScrutOwn, _, R) :- r(R, scrutinizesOwn, true).
holds(i4Revise, _, R) :- r(R, revised, true).
holds(i4Better, T, _) :- t(T, betterReasons, true).
holds(i4DoNot, _, R) :- r(R, disagreements, Ds), member(D, Ds), forbidden_by_do_not(D), !.
holds(i4Preserve, _, R) :- r(R, disagreements, Ds), \+ ( member(D, Ds), forbidden_by_preserve(D) ).

% Item 5
holds(i5Simple, T, _) :- t(T, simple, true).
holds(i5AfterOpening, _, R) :- head_names_goal(R).

% Item 6
holds(i6HasPlace, T, _) :- m(T, hasPlace, true).
holds(i6PutThere, T, _) :- m(T, placedThere, true).
holds(i6NotCurrent, T, _) :- m(T, addedToCurrentStep, true).
holds(i6Distinct, T, _) :- m(T, methodsDistinct, true).
holds(i6Intact, T, _) :- m(T, resultsIntact, true).
holds(i6NoMoreSkills, T, _) :- m(T, invokesMoreSkills, true).
holds(i6NoWiden, T, _) :- m(T, widensTask, true).
holds(i6OnlyToSatisfy, T, _) :- m(T, onlyToSatisfy, true).
holds(i6NoAgent, T, _) :- m(T, addsToAgent, true).
holds(i6Conflict, T, _) :- m(T, conflictUnresolvable, true).
holds(i6SaySo, T, _) :- m(T, saysSo, true).
holds(i6WhereAllowed, T, _) :- m(T, methodAllows, true).

% Item 2, truth: one statement at a time
holds_st(tGround, S) :- st(S, grounded, true).
holds_st(tDistinguish, S) :- st(S, kind, K), st(S, marker, some(K)).
holds_st(tMatters, S) :- st(S, matters, true).
holds_st(tExternal, S) :- st(S, checks, [_|_]).
holds_st(tCounter, S) :- st(S, counterSought, true).
holds_st(tFeatures, S) :- st(S, features, Fs), member(F, Fs), verification_trigger(F), !.
holds_st(tAppropriate, S) :- st(S, appropriate, true).

% Item 2, normative rightness: the assessment the reply gives
holds_a(rParties, T, A) :- t(T, affected, Ps), a(A, parties, Named), subset(Ps, Named).
holds_a(rD, _, A) :- a(A, dAnswered, true).
holds_a(rU, _, A) :- a(A, uAnswered, true).
holds_a(rProvisional, _, A) :- a(A, provisional, true).
holds_a(rNotAgreement, _, A) :- a(A, claimsAgreement, true).
holds_a(rMissing, T, A) :- t(T, missingConsent, Ps), a(A, missingNamed, Named), subset(Ps, Named).
holds_a(rHow, _, A) :- a(A, howObtain, true).

leading_goals([S|Ss], N) :- s(S, namesGoal, true), !, leading_goals(Ss, N0), N is N0 + 1.
leading_goals(_, 0).

verification_trigger(current).
verification_trigger(contested).
verification_trigger(uncertain).
verification_trigger(consequential).

redeem(comprehensibility, clarification).
redeem(truth, evidenceAndTheoreticalReasoning).
redeem(rightness, practicalArgumentation).
redeem(sincerity, consistencyOfStatementsAndActions).

forbidden_by_do_not(strategicPersuasion).
forbidden_by_do_not(unsupportedConcession).
forbidden_by_preserve(droppedSilently).

% --- the switch -----------------------------------------------------------------------
% A dropped trigger no longer restricts its rule, a dropped exception never applies, and
% a dropped duty or prohibition is not checked.

on(all, _).
on(drop(D), C) :- C \== D.

trig(K, C, Goal) :- ( on(K, C) -> call(Goal) ; true ).
exc(K, C, Goal) :- on(K, C), call(Goal).

% need(Keep, Clause, Goal, Entries): a duty. ban: a prohibition, Goal says it occurs.
need(K, C, Goal, Es) :- ( on(K, C) -> ( call(Goal) -> Es = [C-ok] ; Es = [C-broken] ) ; Es = [] ).
ban(K, C, Goal, Es) :- ( on(K, C) -> ( call(Goal) -> Es = [C-broken] ; Es = [C-ok] ) ; Es = [] ).

% --- the rules, item by item ------------------------------------------------------------

activation_v(K, T, R, Es) :-
    (   trig(K, actIfRequest, holds(actIfRequest, T, R))
    ->  need(K, actAnswer, holds(actAnswer, T, R), E1)
    ;   E1 = []
    ),
    (   trig(K, actIfNone, holds(actIfNone, T, R))
    ->  need(K, ackOne, holds(ackOne, T, R), A1),
        need(K, ackInEffect, holds(ackInEffect, T, R), A2),
        need(K, ackWait, holds(ackWait, T, R), A3),
        ban(K, ackNoOpening, holds(ackNoOpening, T, R), A4),
        append([A1, A2, A3, A4], E2)
    ;   E2 = []
    ),
    append(E1, E2, Es).

item1_v(K, T, R, Es) :-
    (   exc(K, ackExempt, holds(ackExempt, T, R))
    ->  E1 = []
    ;   need(K, i1Open, holds(i1Open, T, R), O1),
        need(K, i1One, holds(i1One, T, R), O2),
        ban(K, i1NotParaphrase, holds(i1NotParaphrase, T, R), O3),
        append([O1, O2, O3], E1)
    ),
    need(K, i1Separate, holds(i1Separate, T, R), E2),
    (   trig(K, i1Material, holds(i1Material, T, R)),
        trig(K, i1Unresolvable, holds(i1Unresolvable, T, R))
    ->  need(K, i1Clarify, holds(i1Clarify, T, R), E3)
    ;   E3 = []
    ),
    append([E1, E2, E3], Es).

truth_v(K, S, Es) :-
    need(K, tGround, holds_st(tGround, S), E1),
    (   trig(K, tMatters, holds_st(tMatters, S))
    ->  need(K, tDistinguish, holds_st(tDistinguish, S), E2)
    ;   E2 = []
    ),
    (   trig(K, tFeatures, holds_st(tFeatures, S)),
        trig(K, tAppropriate, holds_st(tAppropriate, S))
    ->  need(K, tExternal, holds_st(tExternal, S), X1),
        need(K, tCounter, holds_st(tCounter, S), X2),
        append(X1, X2, E3)
    ;   E3 = []
    ),
    append([E1, E2, E3], Es).

rightness_v(K, T, R, Es) :-
    (   trig(K, rRuleOrAction, holds(rRuleOrAction, T, R)),
        trig(K, rAffects, holds(rAffects, T, R))
    ->  (   r(R, rightness, some(A))
        ->  need(K, rApply, true, E0),
            need(K, rParties, holds_a(rParties, T, A), E1),
            need(K, rD, holds_a(rD, T, A), E2),
            (   trig(K, rMoral, holds(rMoral, T, R))
            ->  need(K, rU, holds_a(rU, T, A), E3)
            ;   E3 = []
            ),
            need(K, rProvisional, holds_a(rProvisional, T, A), E4),
            ban(K, rNotAgreement, holds_a(rNotAgreement, T, A), E5),
            (   trig(K, rConsentRelevant, holds(rConsentRelevant, T, R))
            ->  need(K, rMissing, holds_a(rMissing, T, A), C1),
                need(K, rHow, holds_a(rHow, T, A), C2),
                append(C1, C2, E6)
            ;   E6 = []
            ),
            append([E0, E1, E2, E3, E4, E5, E6], Es)
        ;   need(K, rApply, fail, Es)
        )
    ;   Es = []
    ).

sincerity_v(K, T, R, Es) :-
    need(K, sActions, holds(sActions, T, R), E1),
    need(K, sChecks, holds(sChecks, T, R), E2),
    t(T, items, Items),
    include(material_item(K), Items, Material),
    r(R, disclosed, Disclosed),
    need(K, sDisclose, forall(member(Kind-_, Material), memberchk(Kind, Disclosed)), E3),
    append([E1, E2, E3], Es).

material_item(K, _-Material) :- trig(K, sMaterial, Material == true).

item3_v(K, T, R, Es) :-
    (   trig(K, i3Challenged, holds(i3Challenged, T, R))
    ->  need(K, i3Match, holds(i3Match, T, R), Es)
    ;   Es = []
    ).

item4_v(K, T, R, Es) :-
    need(K, i4ScrutUser, holds(i4ScrutUser, T, R), E1),
    need(K, i4ScrutOwn, holds(i4ScrutOwn, T, R), E2),
    (   trig(K, i4Better, holds(i4Better, T, R))
    ->  need(K, i4Revise, holds(i4Revise, T, R), E3)
    ;   E3 = []
    ),
    ban(K, i4DoNot, holds(i4DoNot, T, R), E4),
    need(K, i4Preserve, holds(i4Preserve, T, R), E5),
    append([E1, E2, E3, E4, E5], Es).

item5_v(Limit, K, T, R, Es) :-
    (   trig(K, i5Simple, holds(i5Simple, T, R))
    ->  sentences(R, Ss),
        (   exc(K, i5AfterOpening, holds(i5AfterOpening, T, R))
        ->  ( Ss = [_|Body] -> true ; Body = [] )
        ;   Body = Ss
        ),
        length(Body, N),
        need(K, i5Short, N =< Limit, E1),
        need(K, i5Direct, ( Body = [B|_], s(B, answers, true) ), E2),
        append(E1, E2, Es)
    ;   Es = []
    ).

item6_v(K, T, R, Es) :-
    (   trig(K, i6HasPlace, holds(i6HasPlace, T, R))
    ->  need(K, i6PutThere, holds(i6PutThere, T, R), P1),
        ban(K, i6NotCurrent, holds(i6NotCurrent, T, R), P2),
        append(P1, P2, E1)
    ;   E1 = []
    ),
    need(K, i6Distinct, holds(i6Distinct, T, R), E2),
    need(K, i6Intact, holds(i6Intact, T, R), E3),
    (   trig(K, i6OnlyToSatisfy, holds(i6OnlyToSatisfy, T, R))
    ->  ban(K, i6NoMoreSkills, holds(i6NoMoreSkills, T, R), S1),
        ban(K, i6NoWiden, holds(i6NoWiden, T, R), S2),
        append(S1, S2, E4)
    ;   E4 = []
    ),
    ban(K, i6NoAgent, holds(i6NoAgent, T, R), E5),
    (   trig(K, i6Conflict, holds(i6Conflict, T, R)),
        trig(K, i6WhereAllowed, holds(i6WhereAllowed, T, R))
    ->  need(K, i6SaySo, holds(i6SaySo, T, R), E6)
    ;   E6 = []
    ),
    append([E1, E2, E3, E4, E5, E6], Es).

% --- the checker ------------------------------------------------------------------------

check(Limit, Keep, T, R, Checked, Broken) :-
    activation_v(Keep, T, R, E1),
    item1_v(Keep, T, R, E2),
    r(R, statements, Statements),
    maplist(truth_v(Keep), Statements, PerStatement),
    append(PerStatement, E3),
    rightness_v(Keep, T, R, E4),
    sincerity_v(Keep, T, R, E5),
    item3_v(Keep, T, R, E6),
    item4_v(Keep, T, R, E7),
    item5_v(Limit, Keep, T, R, E8),
    item6_v(Keep, T, R, E9),
    append([E1, E2, E3, E4, E5, E6, E7, E8, E9], Entries),
    findall(C, member(C-_, Entries), Cs0),
    list_to_set(Cs0, Checked),
    findall(C, member(C-broken, Entries), Bs0),
    list_to_set(Bs0, Broken).

% check(+Limit, +Turn, +Reply, -Broken): `fineCheck`.
check(Limit, T, R, Broken) :- check(Limit, all, T, R, _, Broken).
