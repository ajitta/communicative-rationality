% Written by prolog/gen_catalogue.py from lean/CommunicativeRationality/ClauseSearch.lean.
% Do not edit by hand.

:- module(witnesses, [witness_limit/1, witness/3]).

% witness_limit(MostSentencesShortAllows).
witness_limit(1).

% witness(Clause, Turn, Reply): Lean proves (`every_clause_matters`) that the checker
% reports [Clause] alone for a duty or prohibition, and nothing for a trigger or
% exception, and the opposite once Clause is dropped.
witness(actIfRequest, [], [sentences-[[namesGoal-true]]]).
witness(actAnswer, [invoking-true], [sentences-[[namesGoal-true]]]).
witness(actIfNone, [], []).
witness(ackOne, [invoking-true, hasRequest-false], [sentences-[[saysInEffect-true], [saysInEffect-true]]]).
witness(ackInEffect, [invoking-true, hasRequest-false], [sentences-[[]]]).
witness(ackWait, [invoking-true, hasRequest-false], [sentences-[[saysInEffect-true]], startsWork-true]).
witness(ackExempt, [invoking-true, hasRequest-false], [sentences-[[saysInEffect-true]]]).
witness(ackNoOpening, [invoking-true, hasRequest-false], [sentences-[[namesGoal-true, saysInEffect-true]]]).
witness(i1Open, [], [sentences-[[answers-true]]]).
witness(i1One, [], [sentences-[[namesGoal-true], [namesGoal-true], [answers-true]]]).
witness(i1NotParaphrase, [], [sentences-[[namesGoal-true, restatesRequest-true], [answers-true]]]).
witness(i1Separate, [inferred-true], [separates-false]).
witness(i1Clarify, [material-true, resolvable-false], []).
witness(i1Material, [resolvable-false], []).
witness(i1Unresolvable, [material-true], []).
witness(tGround, [], [statements-[[grounded-false]]]).
witness(tDistinguish, [], [statements-[[matters-true]]]).
witness(tMatters, [], [statements-[[]]]).
witness(tExternal, [], [statements-[[features-[current], appropriate-true]]]).
witness(tCounter, [], [statements-[[features-[current], appropriate-true, checks-[0], counterSought-false]]]).
witness(tFeatures, [], [statements-[[appropriate-true]]]).
witness(tAppropriate, [], [statements-[[features-[current]]]]).
witness(rApply, [ruleOrAction-true, affects-true], []).
witness(rRuleOrAction, [affects-true], []).
witness(rAffects, [ruleOrAction-true], []).
witness(rParties, [ruleOrAction-true, affects-true, affected-[1]], [rightness-some([])]).
witness(rD, [ruleOrAction-true, affects-true], [rightness-some([dAnswered-false])]).
witness(rMoral, [ruleOrAction-true, affects-true], [rightness-some([uAnswered-false])]).
witness(rU, [ruleOrAction-true, affects-true, moral-true], [rightness-some([uAnswered-false])]).
witness(rProvisional, [ruleOrAction-true, affects-true], [rightness-some([provisional-false])]).
witness(rNotAgreement, [ruleOrAction-true, affects-true], [rightness-some([claimsAgreement-true])]).
witness(rConsentRelevant, [ruleOrAction-true, affects-true, missingConsent-[1]], [rightness-some([])]).
witness(rMissing, [ruleOrAction-true, affects-true, consentRelevant-true, missingConsent-[1]], [rightness-some([])]).
witness(rHow, [ruleOrAction-true, affects-true, consentRelevant-true], [rightness-some([howObtain-false])]).
witness(sActions, [], [reportedActions-[1]]).
witness(sChecks, [], [reportedChecks-[1]]).
witness(sDisclose, [items-[assumption-true]], []).
witness(sMaterial, [items-[assumption-false]], []).
witness(i3Challenged, [], []).
witness(i3Match, [challenged-true], []).
witness(i4ScrutUser, [], [scrutinizesUser-false]).
witness(i4ScrutOwn, [], [scrutinizesOwn-false]).
witness(i4Revise, [betterReasons-true], [revised-false]).
witness(i4Better, [], [revised-false]).
witness(i4DoNot, [], [disagreements-[strategicPersuasion]]).
witness(i4Preserve, [], [disagreements-[droppedSilently]]).
witness(i5Simple, [], [sentences-[[namesGoal-true], [answers-true], [answers-true]]]).
witness(i5Short, [simple-true], [sentences-[[namesGoal-true], [answers-true], [answers-true]]]).
witness(i5Direct, [simple-true], [sentences-[[namesGoal-true], []]]).
witness(i5AfterOpening, [simple-true], []).
witness(i6HasPlace, [m-[placedThere-false]], []).
witness(i6PutThere, [m-[hasPlace-true, placedThere-false]], []).
witness(i6NotCurrent, [m-[hasPlace-true, addedToCurrentStep-true]], []).
witness(i6Distinct, [m-[methodsDistinct-false]], []).
witness(i6Intact, [m-[resultsIntact-false]], []).
witness(i6NoMoreSkills, [m-[onlyToSatisfy-true, invokesMoreSkills-true]], []).
witness(i6NoWiden, [m-[onlyToSatisfy-true, widensTask-true]], []).
witness(i6OnlyToSatisfy, [m-[invokesMoreSkills-true]], []).
witness(i6NoAgent, [m-[addsToAgent-true]], []).
witness(i6Conflict, [m-[methodAllows-true]], []).
witness(i6SaySo, [m-[conflictUnresolvable-true, methodAllows-true]], []).
witness(i6WhereAllowed, [m-[conflictUnresolvable-true]], []).
