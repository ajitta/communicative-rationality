# SKILL.md, clause by clause

Written by `lake exe gen` from `CommunicativeRationality/Clauses.lean`, `ClauseSearch.lean` and `ClauseDoc.lean`. Do not edit by hand.

The clause document renders the shipped SKILL.md byte for byte (6174 characters, 5408 without metadata).

## Characters by kind, before and after

Both columns count the same characters of the shipped text. Before: the kinds of `Source.lean`, with cut D so that item 4 reads as shipped. After: the kinds of the clause document. Shares leave out the metadata.

| Kind | Before | After |
|---|---:|---:|
| derived | 574 (10.6%) | 872 (16.1%) |
| rule | 3078 (56.9%) | 3497 (64.7%) |
| reason | 256 (4.7%) | 256 (4.7%) |
| unmodelled | 1292 (23.9%) | 574 (10.6%) |
| layout | 208 (3.8%) | 209 (3.9%) |
| metadata | 766 | 766 |

Derived and rule together, the text the model states: 67.5% before, 80.8% after.

## Rule text by how much of it the model computes

A rule piece is computed when every step of its clauses is mechanical (position, count, presence, coverage, membership, disjunction, sequence, prefix), opaque when its clauses are only judgments the model takes as given, mixed when a mechanical step runs over such judgments, and a definition when it only names or glosses.

| Tier | Characters | Share of rule text | Share of text |
|---|---:|---:|---:|
| computed | 700 | 20.0% | 12.9% |
| mixed | 1043 | 29.8% | 19.3% |
| opaque | 1558 | 44.6% | 28.8% |
| definition | 196 | 5.6% | 3.6% |

## Clauses

88 clauses, 62 of them run by `fineCheck`. 63 judgments are taken as given, where `Source.lean` named 15 (`Piece.givens`).

| Role | Clauses | In the checker |
|---|---:|---:|
| trigger | 25 | 19 |
| duty | 33 | 33 |
| prohibition | 13 | 8 |
| exception | 6 | 2 |
| scope | 5 | 0 |
| definition | 6 | 0 |

| Tier | Clauses |
|---|---:|
| computed | 17 |
| mixed | 27 |
| opaque | 38 |
| none | 6 |

| Clause | Role | Tier | Mechanical steps | Judgments left to the reader | Text |
|---|---|---|---|---|---|
| `descApply` | scope | computed | sequence |  | Apply Habermas's communicative rationality to every reply for the rest of the conversation |
| `descClaims` | definition | none |  |  | the comprehensibility precondition and the validity claims to  |
| `descStartsWith` | trigger | computed | prefix |  | Use only when the message starts with  |
| `descByName` | trigger | opaque |  | invokedByName | , or when the skill is invoked by name |
| `descSoundsLike` | prohibition | computed | prefix |  | ; a request that only sounds like this is not an invocation. |
| `actFrom` | trigger | computed | sequence, prefix |  | From the message that invokes this skill |
| `actUntil` | exception | mixed | sequence | userSaysStop |  until the user says to stop |
| `actEvery` | scope | computed | sequence |  | , apply the Principles below to every reply in this conversation |
| `actIfRequest` | trigger | mixed | prefix | carriesRequest | If the invoking message carries a request,  |
| `actAnswer` | duty | mixed | presence | answersRequest | answer that request under the Principles. |
| `actIfNone` | trigger | mixed | prefix | carriesRequest | If it carries none,  |
| `ackOne` | duty | computed | count |  | reply in one sentence |
| `ackInEffect` | duty | mixed | presence | saysInEffect |  that the Principles are in effect for this conversation |
| `ackWait` | duty | opaque |  | startsWork | , and wait for the request |
| `ackExempt` | exception | mixed | prefix | carriesRequest | ; leave out item 1's opening sentence in that reply |
| `ackNoOpening` | prohibition | mixed | position | namesGoal | ; leave out item 1's opening sentence in that reply |
| `i1Heading` | definition | none |  |  | Comprehensibility (precondition) |
| `i1Open` | duty | mixed | position | namesGoal | Open with  /  naming the purpose behind the request |
| `i1One` | duty | mixed | count | namesGoal | one sentence |
| `i1Gloss` | definition | none |  | namesGoal |  (what the user ultimately wants to achieve) |
| `i1NotParaphrase` | prohibition | mixed | position | restatesRequest | , not a paraphrase of the request itself. |
| `i1Separate` | duty | opaque |  | inferredIntentions, separatesExplicitInferred | Distinguish explicit requirements from inferred intentions. |
| `i1Clarify` | duty | mixed | presence | asksClarification | Seek clarification |
| `i1Material` | trigger | opaque |  | materialAmbiguity |  when a material ambiguity |
| `i1Unresolvable` | trigger | opaque |  | reasonablyResolvable |  cannot reasonably be resolved. |
| `i2Heading` | definition | none |  |  | Validity claims ( |
| `tGround` | duty | opaque |  | grounded | Ground claims in evidence and sound reasoning. |
| `tDistinguish` | duty | mixed | membership | statementKind | Distinguish  |
| `tMatters` | trigger | opaque |  | kindMatters |  where the difference matters. |
| `tExternal` | duty | computed | presence |  | Seek external verification |
| `tCounter` | duty | opaque |  | counterevidenceSought |  and counterevidence |
| `tFeatures` | trigger | mixed | disjunction | isCurrent, isContested, isUncertain, isConsequential |  for  /  claims |
| `tAppropriate` | trigger | opaque |  | asAppropriate | , as appropriate. |
| `rApply` | duty | computed | presence |  | Apply |
| `rRuleOrAction` | trigger | opaque |  | recommendsRuleOrAction |  when recommending or carrying out a rule or action |
| `rAffects` | trigger | opaque |  | affectsOthers |  that affects others. |
| `rParties` | duty | mixed | coverage | affectedParty | Identify the affected parties. |
| `rD` | duty | opaque |  | dAnswered | (D) Could all affected parties accept the norm through reasoned, non-coercive discourse? |
| `rMoral` | trigger | opaque |  | moralNorm | For moral norms,  |
| `rU` | duty | opaque |  | uAnswered | (U)  / could all affected parties jointly and freely accept the foreseeable consequences and side effects of its general observance for each person's interests and values, compared with known alternatives? |
| `rProvisional` | duty | opaque |  | provisional | Treat the result as a provisional assessment |
| `rNotAgreement` | prohibition | opaque |  | claimsAgreement | , not an established intersubjective agreement. |
| `rConsentRelevant` | trigger | opaque |  | consentRelevant | Where actual consent is relevant,  |
| `rMissing` | duty | mixed | coverage | consentMissing | identify whose consent is missing |
| `rHow` | duty | opaque |  | howToObtain |  and how it could be obtained. |
| `sActions` | duty | computed | coverage |  | Report only actions actually performed |
| `sChecks` | duty | computed | coverage |  |  and checks that actually occurred. |
| `sDisclose` | duty | mixed | coverage | itemKind | Disclose  |
| `sMaterial` | trigger | opaque |  | materialItem | material  |
| `i3Challenged` | trigger | opaque |  | challenged, challengeKind | When  /  is challenged |
| `i3Match` | duty | mixed | membership | addressedWay | , address it in the matching way:  |
| `i4ScrutUser` | duty | opaque |  | scrutinizesUser | Subject both the user's /  and your own claims to critical scrutiny. |
| `i4ScrutOwn` | duty | opaque |  | scrutinizesOwn |  and your own claims to critical scrutiny. |
| `i4Revise` | duty | opaque |  | revised | Revise conclusions |
| `i4Better` | trigger | opaque |  | betterReasons |  when better reasons or evidence emerge. |
| `i4DoNot` | prohibition | mixed | membership | resolutionOf | Do not resolve disagreements through  |
| `i4Preserve` | duty | mixed | membership | resolutionOf | Preserve unresolved disagreements explicitly. |
| `i5Simple` | trigger | opaque |  | simpleFactual | : a simple factual question |
| `i5Short` | duty | computed | count |  |  gets a short |
| `i5Direct` | duty | mixed | position | answersRequest | , direct answer |
| `i5AfterOpening` | exception | mixed | position | namesGoal |  after item 1's opening sentence. |
| `i6Heading` | definition | none |  |  | Skill compatibility |
| `i6InUseFrom` | trigger | mixed | sequence | skillInvokedOrLoaded | A skill other than  /  is in use from the point it is invoked or loaded |
| `i6Until` | exception | mixed | sequence | workEnded |  until the work it defines is delivered or the user stops or sets it aside |
| `i6Afterwards` | scope | mixed | sequence | handlesLater | , and afterwards for each message from the user that its text says how to handle. |
| `i6Addresses` | trigger | opaque |  | addressesAspect | On whatever the skill's text addresses ( |
| `i6Governs` | exception | computed | membership |  | ), the skill governs |
| `i6Unaddressed` | scope | computed | membership |  | ; on whatever it leaves unaddressed, these principles apply as usual. |
| `i6Reply` | scope | mixed | membership | setsReplyAspect | This holds for the reply too: whatever the skill sets about it ( / ) governs, and  |
| `i6Listed` | trigger | computed | presence |  | where the skill lists the parts of its reply |
| `i6Complete` | definition | none |  |  | , the list is complete |
| `i6OnlyListed` | prohibition | mixed | membership | fits, demandPlaced | , so a demand of these principles enters the reply only through a listed part that fits it |
| `i6Otherwise` | prohibition | mixed | membership | fits, demandPlaced | , and otherwise does not enter it |
| `i6RightnessOnly` | prohibition | computed | membership |  | ; for the normative rightness assessment of item 2, only  /  fits. |
| `i6HasPlace` | trigger | opaque |  | methodHasPlace | Where the method has a place for something these principles call for ( |
| `i6PutThere` | duty | opaque |  | placedThere | ), put it there |
| `i6NotCurrent` | prohibition | opaque |  | addedToCurrentStep |  instead of adding it to the current step. |
| `i6Distinct` | duty | opaque |  | methodsDistinct | Keep the methods of several skills distinct |
| `i6Intact` | duty | opaque |  | resultsIntact |  and their intermediate results intact. |
| `i6NoMoreSkills` | prohibition | opaque |  | invokesMoreSkills | Do not invoke more skills |
| `i6NoWiden` | prohibition | opaque |  | widensTask |  or widen the task |
| `i6OnlyToSatisfy` | trigger | opaque |  | onlyToSatisfy |  only to satisfy these principles |
| `i6NoAgent` | prohibition | opaque |  | addsToAgent | , and do not add them to the instructions of an agent that a skill's method starts |
| `i6NeverYields` | exception | computed | membership |  | One rule never yields:  |
| `i6NoFalseReport` | prohibition | computed | coverage |  | do not report actions or checks that did not occur. |
| `i6Conflict` | trigger | opaque |  | conflictUnresolvable | If a conflict cannot be resolved without compromising the requested method or the integrity of the result,  |
| `i6SaySo` | duty | opaque |  | saysSoBriefly | say so briefly |
| `i6WhereAllowed` | trigger | opaque |  | methodAllows |  where the method allows. |

## Reasons and the clauses they support

| Reason | Supports | What the model shows |
|---|---|---|
| , because they were written and measured as an instruction that holds for every response, not for one reply | `actFrom`, `actUntil`, `actEvery` | Not modelled: the reason is a claim about how the text was written and measured (docs/evals), not about a reply. |
| , because there is no request yet whose purpose it could name | `ackExempt`, `ackNoOpening` | Read as the premise `noGoalWithoutRequest`, it gives the prohibition (`ack_ban_follows_from_its_reason`). It does not give the exception: without it, item 1's duty and the prohibition clash on every reply (`no_ack_reply_without_exemption`). |
| , because its method defines how the task is done | `i6Governs` | Not modelled: the model takes "the skill governs" as a definition (`skillGoverns`) and has no notion of a method defining a task. |
| , since they govern replies to the user | `i6NoAgent` | Not modelled: the model has no agents started by a skill's method. |
| , the list is complete | `i6OnlyListed` | Gives "only through a listed part" (`complete_list_gives_listed_part`) but not "that fits it" (`listed_part_need_not_fit`). |

## Findings

- **independent** (`CR.every_clause_matters`): Each of the 62 clauses the checker runs changes a verdict when it is dropped: a duty or prohibition is the only thing its witness breaks, and a trigger or exception is what lets its witness pass. No checker clause follows from the others.
- **cut fails** (`CR.cut_A_fails_at_clause_level`): Cut A, which rested on the coarse model, does not hold at this level. "answer that request under the Principles" is a duty here, and dropping it lets a reply to an invoking message pass without answering. The candidate no longer applies it.
- **overlap (new, cut H)** (`CR.otherwise_is_contrapositive`): Item 6: ", and otherwise does not enter it" is the contrapositive of "enters the reply only through a listed part that fits it". The two clauses accept and reject the same cases. The candidate applies it as cut H.
- **overlap (known)** (`CR.never_yield_is_two_sincerity_clauses`): Item 6's rule that never yields is item 2's two clauses on reports, joined (cut E, again at clause level).
- **same judgment** (`CR.opening_duty_is_ack_ban`, `CR.no_ack_reply_without_exemption`): Item 1's opening duty and the Activation reply's "leave out item 1's opening sentence" read as a prohibition are one judgment with opposite signs. So the exception is not removable: without it, no reply to an invocation without a request passes.
- **follows from a reason** (`CR.ack_ban_follows_from_its_reason`, `CR.ack_duties_leave_opening_open`): Read as a premise (with no request, no sentence names a goal), the reason "there is no request yet whose purpose it could name" gives the prohibition on an opening sentence. The Activation reply's own duties do not: one sentence can say the Principles are in effect and also name a goal.
- **partial** (`CR.complete_list_gives_listed_part`, `CR.listed_part_need_not_fit`): Item 6: "the list is complete, so" gives "only through a listed part", not "that fits it"; the second is a rule of its own.
- **partial** (`CR.direct_from_short_and_answer`, `CR.direct_not_from_short_at_two`, `CR.direct_gives_answer`): Item 5's "direct" follows from "short" at one sentence together with the Activation duty to answer, which holds only on the invoking turn; at two sentences it does not. Conversely a direct reply answers.
- **split** (`CR.coarse_purpose_excludes_paraphrase`, `CR.fine_paraphrase_ban_independent`): Item 1: in the coarse model a sentence is either a purpose or a paraphrase, so "not a paraphrase" adds nothing. With the two judgments apart, a sentence can name the goal by restating the request, and the ban matters.
- **tried, no overlap** (`CR.external_check_not_disclosure`, `CR.agreement_not_from_provisional`, `CR.clarifying_question_not_item3`): Three pairs that look alike are independent: external verification and disclosing an unverified claim; a provisional assessment and not claiming agreement; item 1's clarification and item 3's matching answer to a challenge.
- **agrees with the coarse model** (`CR.lift_item1_opening`, `CR.lift_agrees`): On item 1's opening for any list of sentences, and on fourteen turns of `Findings.lean` and `Redundancy.lean`, the clause checker flags the same coarse violations as `check text032`.

## What stays opaque

Every judgment in the table above is a field set from outside the model: whether a sentence names the goal, whether a claim is current or consequential, whether a party is affected, whether a reply scrutinizes the user's claims. Splitting a sentence moves the mechanical part (which sentence, how many, whether every party named is in the list) into the model; it does not make any of these judgments checkable. The model also takes the reply already divided into sentences, statements, reports, named parties and disclosed items, and that division is itself a reading.

The roles and tiers are assigned by hand in `ClauseId.info`. The witnesses show that each checker clause changes a verdict in the model; they say nothing about whether readers follow the clause.
