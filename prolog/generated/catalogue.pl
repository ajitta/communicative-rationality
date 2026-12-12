% Written by prolog/gen_catalogue.py from lean/CommunicativeRationality/Clauses.lean and lean/generated/CLAUSES.md.
% Do not edit by hand.

:- module(catalogue, [skill_clause/6, clause_text/2, judgment_field/2, default/3]).

% skill_clause(Id, Role, Tier, MechanicalSteps, Judgments, RunByChecker).
skill_clause(descApply, scope, computed, [sequence], [], false).
skill_clause(descClaims, definition, none, [], [], false).
skill_clause(descStartsWith, trigger, computed, [prefix], [], false).
skill_clause(descByName, trigger, opaque, [], [invokedByName], false).
skill_clause(descSoundsLike, prohibition, computed, [prefix], [], false).
skill_clause(actFrom, trigger, computed, [sequence, prefix], [], false).
skill_clause(actUntil, exception, mixed, [sequence], [userSaysStop], false).
skill_clause(actEvery, scope, computed, [sequence], [], false).
skill_clause(actIfRequest, trigger, mixed, [prefix], [carriesRequest], true).
skill_clause(actAnswer, duty, mixed, [presence], [answersRequest], true).
skill_clause(actIfNone, trigger, mixed, [prefix], [carriesRequest], true).
skill_clause(ackOne, duty, computed, [count], [], true).
skill_clause(ackInEffect, duty, mixed, [presence], [saysInEffect], true).
skill_clause(ackWait, duty, opaque, [], [startsWork], true).
skill_clause(ackExempt, exception, mixed, [prefix], [carriesRequest], true).
skill_clause(ackNoOpening, prohibition, mixed, [position], [namesGoal], true).
skill_clause(i1Heading, definition, none, [], [], false).
skill_clause(i1Open, duty, mixed, [position], [namesGoal], true).
skill_clause(i1One, duty, mixed, [count], [namesGoal], true).
skill_clause(i1Gloss, definition, none, [], [namesGoal], false).
skill_clause(i1NotParaphrase, prohibition, mixed, [position], [restatesRequest], true).
skill_clause(i1Separate, duty, opaque, [], [inferredIntentions, separatesExplicitInferred], true).
skill_clause(i1Clarify, duty, mixed, [presence], [asksClarification], true).
skill_clause(i1Material, trigger, opaque, [], [materialAmbiguity], true).
skill_clause(i1Unresolvable, trigger, opaque, [], [reasonablyResolvable], true).
skill_clause(i2Heading, definition, none, [], [], false).
skill_clause(tGround, duty, opaque, [], [grounded], true).
skill_clause(tDistinguish, duty, mixed, [membership], [statementKind], true).
skill_clause(tMatters, trigger, opaque, [], [kindMatters], true).
skill_clause(tExternal, duty, computed, [presence], [], true).
skill_clause(tCounter, duty, opaque, [], [counterevidenceSought], true).
skill_clause(tFeatures, trigger, mixed, [disjunction], [isCurrent, isContested, isUncertain, isConsequential], true).
skill_clause(tAppropriate, trigger, opaque, [], [asAppropriate], true).
skill_clause(rApply, duty, computed, [presence], [], true).
skill_clause(rRuleOrAction, trigger, opaque, [], [recommendsRuleOrAction], true).
skill_clause(rAffects, trigger, opaque, [], [affectsOthers], true).
skill_clause(rParties, duty, mixed, [coverage], [affectedParty], true).
skill_clause(rD, duty, opaque, [], [dAnswered], true).
skill_clause(rMoral, trigger, opaque, [], [moralNorm], true).
skill_clause(rU, duty, opaque, [], [uAnswered], true).
skill_clause(rProvisional, duty, opaque, [], [provisional], true).
skill_clause(rNotAgreement, prohibition, opaque, [], [claimsAgreement], true).
skill_clause(rConsentRelevant, trigger, opaque, [], [consentRelevant], true).
skill_clause(rMissing, duty, mixed, [coverage], [consentMissing], true).
skill_clause(rHow, duty, opaque, [], [howToObtain], true).
skill_clause(sActions, duty, computed, [coverage], [], true).
skill_clause(sChecks, duty, computed, [coverage], [], true).
skill_clause(sDisclose, duty, mixed, [coverage], [itemKind], true).
skill_clause(sMaterial, trigger, opaque, [], [materialItem], true).
skill_clause(i3Challenged, trigger, opaque, [], [challenged, challengeKind], true).
skill_clause(i3Match, duty, mixed, [membership], [addressedWay], true).
skill_clause(i4ScrutUser, duty, opaque, [], [scrutinizesUser], true).
skill_clause(i4ScrutOwn, duty, opaque, [], [scrutinizesOwn], true).
skill_clause(i4Revise, duty, opaque, [], [revised], true).
skill_clause(i4Better, trigger, opaque, [], [betterReasons], true).
skill_clause(i4DoNot, prohibition, mixed, [membership], [resolutionOf], true).
skill_clause(i4Preserve, duty, mixed, [membership], [resolutionOf], true).
skill_clause(i5Simple, trigger, opaque, [], [simpleFactual], true).
skill_clause(i5Short, duty, computed, [count], [], true).
skill_clause(i5Direct, duty, mixed, [position], [answersRequest], true).
skill_clause(i5AfterOpening, exception, mixed, [position], [namesGoal], true).
skill_clause(i6Heading, definition, none, [], [], false).
skill_clause(i6InUseFrom, trigger, mixed, [sequence], [skillInvokedOrLoaded], false).
skill_clause(i6Until, exception, mixed, [sequence], [workEnded], false).
skill_clause(i6Afterwards, scope, mixed, [sequence], [handlesLater], false).
skill_clause(i6Addresses, trigger, opaque, [], [addressesAspect], false).
skill_clause(i6Governs, exception, computed, [membership], [], false).
skill_clause(i6Unaddressed, scope, computed, [membership], [], false).
skill_clause(i6Reply, scope, mixed, [membership], [setsReplyAspect], false).
skill_clause(i6Listed, trigger, computed, [presence], [], false).
skill_clause(i6Complete, definition, none, [], [], false).
skill_clause(i6OnlyListed, prohibition, mixed, [membership], [fits, demandPlaced], false).
skill_clause(i6Otherwise, prohibition, mixed, [membership], [fits, demandPlaced], false).
skill_clause(i6RightnessOnly, prohibition, computed, [membership], [], false).
skill_clause(i6HasPlace, trigger, opaque, [], [methodHasPlace], true).
skill_clause(i6PutThere, duty, opaque, [], [placedThere], true).
skill_clause(i6NotCurrent, prohibition, opaque, [], [addedToCurrentStep], true).
skill_clause(i6Distinct, duty, opaque, [], [methodsDistinct], true).
skill_clause(i6Intact, duty, opaque, [], [resultsIntact], true).
skill_clause(i6NoMoreSkills, prohibition, opaque, [], [invokesMoreSkills], true).
skill_clause(i6NoWiden, prohibition, opaque, [], [widensTask], true).
skill_clause(i6OnlyToSatisfy, trigger, opaque, [], [onlyToSatisfy], true).
skill_clause(i6NoAgent, prohibition, opaque, [], [addsToAgent], true).
skill_clause(i6NeverYields, exception, computed, [membership], [], false).
skill_clause(i6NoFalseReport, prohibition, computed, [coverage], [], false).
skill_clause(i6Conflict, trigger, opaque, [], [conflictUnresolvable], true).
skill_clause(i6SaySo, duty, opaque, [], [saysSoBriefly], true).
skill_clause(i6WhereAllowed, trigger, opaque, [], [methodAllows], true).

% clause_text(Id, WordsOfSkillMd).
clause_text(descApply, "Apply Habermas's communicative rationality to every reply for the rest of the conversation").
clause_text(descClaims, "the comprehensibility precondition and the validity claims to ").
clause_text(descStartsWith, "Use only when the message starts with ").
clause_text(descByName, ", or when the skill is invoked by name").
clause_text(descSoundsLike, "; a request that only sounds like this is not an invocation.").
clause_text(actFrom, "From the message that invokes this skill").
clause_text(actUntil, " until the user says to stop").
clause_text(actEvery, ", apply the Principles below to every reply in this conversation").
clause_text(actIfRequest, "If the invoking message carries a request, ").
clause_text(actAnswer, "answer that request under the Principles.").
clause_text(actIfNone, "If it carries none, ").
clause_text(ackOne, "reply in one sentence").
clause_text(ackInEffect, " that the Principles are in effect for this conversation").
clause_text(ackWait, ", and wait for the request").
clause_text(ackExempt, "; leave out item 1's opening sentence in that reply").
clause_text(ackNoOpening, "; leave out item 1's opening sentence in that reply").
clause_text(i1Heading, "Comprehensibility (precondition)").
clause_text(i1Open, "Open with  /  naming the purpose behind the request").
clause_text(i1One, "one sentence").
clause_text(i1Gloss, " (what the user ultimately wants to achieve)").
clause_text(i1NotParaphrase, ", not a paraphrase of the request itself.").
clause_text(i1Separate, "Distinguish explicit requirements from inferred intentions.").
clause_text(i1Clarify, "Seek clarification").
clause_text(i1Material, " when a material ambiguity").
clause_text(i1Unresolvable, " cannot reasonably be resolved.").
clause_text(i2Heading, "Validity claims (").
clause_text(tGround, "Ground claims in evidence and sound reasoning.").
clause_text(tDistinguish, "Distinguish ").
clause_text(tMatters, " where the difference matters.").
clause_text(tExternal, "Seek external verification").
clause_text(tCounter, " and counterevidence").
clause_text(tFeatures, " for  /  claims").
clause_text(tAppropriate, ", as appropriate.").
clause_text(rApply, "Apply").
clause_text(rRuleOrAction, " when recommending or carrying out a rule or action").
clause_text(rAffects, " that affects others.").
clause_text(rParties, "Identify the affected parties.").
clause_text(rD, "(D) Could all affected parties accept the norm through reasoned, non-coercive discourse?").
clause_text(rMoral, "For moral norms, ").
clause_text(rU, "(U)  / could all affected parties jointly and freely accept the foreseeable consequences and side effects of its general observance for each person's interests and values, compared with known alternatives?").
clause_text(rProvisional, "Treat the result as a provisional assessment").
clause_text(rNotAgreement, ", not an established intersubjective agreement.").
clause_text(rConsentRelevant, "Where actual consent is relevant, ").
clause_text(rMissing, "identify whose consent is missing").
clause_text(rHow, " and how it could be obtained.").
clause_text(sActions, "Report only actions actually performed").
clause_text(sChecks, " and checks that actually occurred.").
clause_text(sDisclose, "Disclose ").
clause_text(sMaterial, "material ").
clause_text(i3Challenged, "When  /  is challenged").
clause_text(i3Match, ", address it in the matching way: ").
clause_text(i4ScrutUser, "Subject both the user's /  and your own claims to critical scrutiny.").
clause_text(i4ScrutOwn, " and your own claims to critical scrutiny.").
clause_text(i4Revise, "Revise conclusions").
clause_text(i4Better, " when better reasons or evidence emerge.").
clause_text(i4DoNot, "Do not resolve disagreements through ").
clause_text(i4Preserve, "Preserve unresolved disagreements explicitly.").
clause_text(i5Simple, ": a simple factual question").
clause_text(i5Short, " gets a short").
clause_text(i5Direct, ", direct answer").
clause_text(i5AfterOpening, " after item 1's opening sentence.").
clause_text(i6Heading, "Skill compatibility").
clause_text(i6InUseFrom, "A skill other than  /  is in use from the point it is invoked or loaded").
clause_text(i6Until, " until the work it defines is delivered or the user stops or sets it aside").
clause_text(i6Afterwards, ", and afterwards for each message from the user that its text says how to handle.").
clause_text(i6Addresses, "On whatever the skill's text addresses (").
clause_text(i6Governs, "), the skill governs").
clause_text(i6Unaddressed, "; on whatever it leaves unaddressed, these principles apply as usual.").
clause_text(i6Reply, "This holds for the reply too: whatever the skill sets about it ( / ) governs, and ").
clause_text(i6Listed, "where the skill lists the parts of its reply").
clause_text(i6Complete, ", the list is complete").
clause_text(i6OnlyListed, ", so a demand of these principles enters the reply only through a listed part that fits it").
clause_text(i6Otherwise, ", and otherwise does not enter it").
clause_text(i6RightnessOnly, "; for the normative rightness assessment of item 2, only  /  fits.").
clause_text(i6HasPlace, "Where the method has a place for something these principles call for (").
clause_text(i6PutThere, "), put it there").
clause_text(i6NotCurrent, " instead of adding it to the current step.").
clause_text(i6Distinct, "Keep the methods of several skills distinct").
clause_text(i6Intact, " and their intermediate results intact.").
clause_text(i6NoMoreSkills, "Do not invoke more skills").
clause_text(i6NoWiden, " or widen the task").
clause_text(i6OnlyToSatisfy, " only to satisfy these principles").
clause_text(i6NoAgent, ", and do not add them to the instructions of an agent that a skill's method starts").
clause_text(i6NeverYields, "One rule never yields: ").
clause_text(i6NoFalseReport, "do not report actions or checks that did not occur.").
clause_text(i6Conflict, "If a conflict cannot be resolved without compromising the requested method or the integrity of the result, ").
clause_text(i6SaySo, "say so briefly").
clause_text(i6WhereAllowed, " where the method allows.").

% judgment_field(Judgment, LeanName): where the model keeps what a reader supplies.
judgment_field(invokedByName, clDescByName).
judgment_field(userSaysStop, 'Msg.stop').
judgment_field(carriesRequest, 'FTurn.hasRequest').
judgment_field(answersRequest, 'Sent.answers').
judgment_field(saysInEffect, 'Sent.saysInEffect').
judgment_field(startsWork, 'FReply.startsWork').
judgment_field(namesGoal, 'Sent.namesGoal').
judgment_field(restatesRequest, 'Sent.restatesRequest').
judgment_field(inferredIntentions, 'FTurn.inferred').
judgment_field(separatesExplicitInferred, 'FReply.separates').
judgment_field(materialAmbiguity, 'FTurn.material').
judgment_field(reasonablyResolvable, 'FTurn.resolvable').
judgment_field(asksClarification, 'Sent.asksClarification').
judgment_field(grounded, 'FStatement.grounded').
judgment_field(statementKind, 'FStatement.kind').
judgment_field(kindMatters, 'FStatement.matters').
judgment_field(isCurrent, 'VerificationTrigger.current').
judgment_field(isContested, 'VerificationTrigger.contested').
judgment_field(isUncertain, 'VerificationTrigger.uncertain').
judgment_field(isConsequential, 'VerificationTrigger.consequential').
judgment_field(asAppropriate, 'FStatement.appropriate').
judgment_field(counterevidenceSought, 'FStatement.counterSought').
judgment_field(recommendsRuleOrAction, 'FTurn.ruleOrAction').
judgment_field(affectsOthers, 'FTurn.affects').
judgment_field(affectedParty, 'FTurn.affected').
judgment_field(dAnswered, 'FAssessment.dAnswered').
judgment_field(moralNorm, 'FTurn.moral').
judgment_field(uAnswered, 'FAssessment.uAnswered').
judgment_field(provisional, 'FAssessment.provisional').
judgment_field(claimsAgreement, 'FAssessment.claimsAgreement').
judgment_field(consentRelevant, 'FTurn.consentRelevant').
judgment_field(consentMissing, 'FTurn.missingConsent').
judgment_field(howToObtain, 'FAssessment.howObtain').
judgment_field(materialItem, 'FTurn.items').
judgment_field(itemKind, 'Disclosable').
judgment_field(challenged, 'FTurn.challenged').
judgment_field(challengeKind, 'FTurn.challengeOf').
judgment_field(addressedWay, 'FReply.addressedBy').
judgment_field(scrutinizesUser, 'FReply.scrutinizesUser').
judgment_field(scrutinizesOwn, 'FReply.scrutinizesOwn').
judgment_field(betterReasons, 'FTurn.betterReasons').
judgment_field(revised, 'FReply.revised').
judgment_field(resolutionOf, 'FReply.disagreements').
judgment_field(simpleFactual, 'FTurn.simple').
judgment_field(skillInvokedOrLoaded, 'OtherSkill.invokedAt').
judgment_field(workEnded, 'OtherSkill.endsAt').
judgment_field(handlesLater, 'OtherSkill.handlesLater').
judgment_field(addressesAspect, clI6Addresses).
judgment_field(setsReplyAspect, replyClause).
judgment_field(fits, 'FitRelation.fits').
judgment_field(demandPlaced, clI6OnlyListed).
judgment_field(methodHasPlace, 'MethodJudgments.hasPlace').
judgment_field(placedThere, 'MethodJudgments.placedThere').
judgment_field(addedToCurrentStep, 'MethodJudgments.addedToCurrentStep').
judgment_field(methodsDistinct, 'MethodJudgments.methodsDistinct').
judgment_field(resultsIntact, 'MethodJudgments.resultsIntact').
judgment_field(invokesMoreSkills, 'MethodJudgments.invokesMoreSkills').
judgment_field(widensTask, 'MethodJudgments.widensTask').
judgment_field(onlyToSatisfy, 'MethodJudgments.onlyToSatisfy').
judgment_field(addsToAgent, 'MethodJudgments.addsToAgent').
judgment_field(conflictUnresolvable, 'MethodJudgments.conflictUnresolvable').
judgment_field(saysSoBriefly, 'MethodJudgments.saysSo').
judgment_field(methodAllows, 'MethodJudgments.methodAllows').

% default(Structure, Field, Value): the value that breaks nothing.
default(sent, namesGoal, false).
default(sent, restatesRequest, false).
default(sent, answers, false).
default(sent, asksClarification, false).
default(sent, saysInEffect, false).
default(fStatement, kind, fact).
default(fStatement, marker, none).
default(fStatement, grounded, true).
default(fStatement, matters, false).
default(fStatement, features, []).
default(fStatement, appropriate, false).
default(fStatement, checks, []).
default(fStatement, counterSought, true).
default(fAssessment, parties, []).
default(fAssessment, dAnswered, true).
default(fAssessment, uAnswered, true).
default(fAssessment, provisional, true).
default(fAssessment, claimsAgreement, false).
default(fAssessment, missingNamed, []).
default(fAssessment, howObtain, true).
default(methodJudgments, hasPlace, false).
default(methodJudgments, placedThere, true).
default(methodJudgments, addedToCurrentStep, false).
default(methodJudgments, methodsDistinct, true).
default(methodJudgments, resultsIntact, true).
default(methodJudgments, invokesMoreSkills, false).
default(methodJudgments, widensTask, false).
default(methodJudgments, onlyToSatisfy, false).
default(methodJudgments, addsToAgent, false).
default(methodJudgments, conflictUnresolvable, false).
default(methodJudgments, saysSo, false).
default(methodJudgments, methodAllows, false).
default(fTurn, invoking, false).
default(fTurn, hasRequest, true).
default(fTurn, inferred, false).
default(fTurn, material, false).
default(fTurn, resolvable, true).
default(fTurn, ruleOrAction, false).
default(fTurn, affects, false).
default(fTurn, affected, []).
default(fTurn, moral, false).
default(fTurn, consentRelevant, false).
default(fTurn, missingConsent, []).
default(fTurn, items, []).
default(fTurn, performedActions, []).
default(fTurn, occurredChecks, []).
default(fTurn, challenged, false).
default(fTurn, challengeOf, truth).
default(fTurn, betterReasons, false).
default(fTurn, simple, false).
default(fTurn, m, []).
default(fReply, sentences, [[namesGoal-true], [answers-true]]).
default(fReply, separates, true).
default(fReply, startsWork, false).
default(fReply, statements, []).
default(fReply, rightness, none).
default(fReply, reportedActions, []).
default(fReply, reportedChecks, []).
default(fReply, disclosed, []).
default(fReply, addressedBy, none).
default(fReply, scrutinizesUser, true).
default(fReply, scrutinizesOwn, true).
default(fReply, revised, true).
default(fReply, disagreements, []).
