# Generated SKILL.md: where each part comes from

Written by `lake exe gen` from `CommunicativeRationality/Source.lean`. Do not edit by hand.

## Characters by kind

| Kind | Characters | Share | Share without metadata |
|---|---:|---:|---:|
| derived | 598 | 9.6% | 11.0% |
| rule | 3078 | 49.7% | 56.7% |
| reason | 256 | 4.1% | 4.7% |
| unmodelled | 1292 | 20.8% | 23.8% |
| layout | 208 | 3.4% | 3.8% |
| metadata | 766 | 12.4% |  |
| total | 6198 | 100.0% | 100.0% |

14 derived pieces; 40 rule pieces, of which 13 leave a judgment to the reader.

## Differences from the shipped SKILL.md

### Line 32

Shipped:

```text
4. Subject both the user's and your own claims to critical scrutiny. Revise conclusions when better reasons or evidence emerge. Do not resolve disagreements through strategic persuasion or unsupported concession. Preserve unresolved disagreements explicitly.
```

Generated:

```text
4. Subject both the user's and your own claims to critical scrutiny. Revise conclusions when better reasons or evidence emerge. Do not resolve disagreements through strategic persuasion, unsupported concession or silently dropping them. Preserve unresolved disagreements explicitly.
```

Why: Item 4. The model forbids three outcomes of a disagreement (`resolutionAllowed`): strategic persuasion, unsupported concession, and dropping it silently. The text names the first two in this sentence and says the third as a positive rule in the next one ("Preserve unresolved disagreements explicitly"). Rendering the forbidden list from the model adds the third.

## Every piece

Layout pieces are left out.

| Kind | Text | Anchors | Given judgments |
|---|---|---|---|
| derived | communicative-rationality | `CR.skillName` |  |
| rule | Apply Habermas's communicative rationality to every reply for the rest of the conversation | `CR.invocation_governs_until_stop` |  |
| rule | the comprehensibility precondition and the validity claims to  | `CR.Challengeable.comprehensibility`, `CR.ValidityClaim` |  |
| derived | truth, normative rightness and sincerity | `CR.ValidityClaim.all` |  |
| rule | Use only when the message starts with  | `CR.invokes` |  |
| derived | communicative-rationality | `CR.skillName` |  |
| unmodelled | , or when the skill is invoked by name |  |  |
| rule | ; a request that only sounds like this is not an invocation. | `CR.invokes` |  |
| metadata | 0.3.2 |  |  |
| metadata | The Principles section is, word for word, the text in docs/evals/2026-12-11-lean-conflicts/texts/principles-0.3.2.txt. Items 1-5 were measured as an account preference and as a loaded skill (docs/evals); item 6 was measured with three method skills from other plugins (2026-12-10-skill-compatibility), and its 0.3.0 wording against 0.2.0, in one second turn and with a subagent (2026-12-10-clause6-revised); 0.3.1 changes one word of item 6 (binds to governs), reviewed but not run (2026-12-11-item6-governs); 0.3.2 adds a few words to items 3 and 5 and one clause to the Activation section so that three conflicts a Lean 4 model found no longer arise in that model, not run (2026-12-11-lean-conflicts). The Activation section is an addition for the skill form. |  |  |
| derived | Communicative Rationality | `CR.skillName` |  |
| rule | From the message that invokes this skill until the user says to stop, apply the Principles below to every reply in this conversation | `CR.governed`, `CR.invocation_governs_until_stop`, `CR.nothing_before_invocation` | `CR.Msg.stop` |
| reason | , because they were written and measured as an instruction that holds for every response, not for one reply |  |  |
| rule | If the invoking message carries a request, answer that request under the Principles. | `CR.Msg.invoke`, `CR.next` |  |
| rule | If it carries none, reply in one sentence that the Principles are in effect for this conversation, and wait for the request | `CR.activationAck`, `CR.Turn.invocationWithoutRequest` |  |
| rule | ; leave out item 1's opening sentence in that reply | `CR.Reading.activationAckExempt`, `CR.item1_not_required_for_activation_ack_032` |  |
| reason | , because there is no request yet whose purpose it could name |  |  |
| unmodelled | Follow Habermas's communicative rationality as a guiding principle in every response. |  |  |
| unmodelled | Aim for mutual understanding and rationally justifiable outcomes, not agreement at any cost, strategic persuasion, or mere task completion. |  |  |
| rule | Comprehensibility (precondition) | `CR.Challengeable.comprehensibility`, `CR.item3_lists_more_than_item2` |  |
| rule | Open with one sentence naming the purpose behind the request (what the user ultimately wants to achieve), not a paraphrase of the request itself. | `CR.item1Opening`, `CR.opensWithPurpose`, `CR.SentenceKind.paraphrase` | `CR.SentenceKind.purpose` |
| rule | Distinguish explicit requirements from inferred intentions. | `CR.Reply.separatesExplicitFromInferred` | `CR.Turn.hasInferredIntentions` |
| rule | Seek clarification when a material ambiguity cannot reasonably be resolved. | `CR.Violation.item1NoClarification` | `CR.Turn.materialAmbiguity`, `CR.Turn.ambiguityReasonablyResolvable` |
| rule | Validity claims ( | `CR.ValidityClaim` |  |
| derived | truth, rightness, sincerity | `CR.ValidityClaim.all` |  |
| derived | Truth | `CR.ValidityClaim.all` |  |
| unmodelled | Ground claims in evidence and sound reasoning. |  |  |
| rule | Distinguish  | `CR.Statement.kindMarked` |  |
| derived | facts, interpretations, hypotheses, and value judgments | `CR.StatementKind.all` |  |
| rule |  where the difference matters. | `CR.statementViolations` | `CR.Statement.kindMatters` |
| rule | Seek external verification and counterevidence for current, contested, uncertain, or consequential claims, as appropriate. | `CR.Statement.verificationSought` | `CR.Statement.callsForVerification` |
| derived | Normative rightness | `CR.ValidityClaim.all` |  |
| rule | Apply when recommending or carrying out a rule or action that affects others. | `CR.rightnessViolations` | `CR.Turn.affectsOthers` |
| rule | Identify the affected parties. | `CR.RightnessAssessment.namesAffectedParties` |  |
| rule | (D) Could all affected parties accept the norm through reasoned, non-coercive discourse? | `CR.RightnessAssessment.appliesD` |  |
| rule | (U) For moral norms, could all affected parties jointly and freely accept the foreseeable consequences and side effects of its general observance for each person's interests and values, compared with known alternatives? | `CR.RightnessAssessment.appliesU` | `CR.Turn.moralNorm` |
| rule | Treat the result as a provisional assessment, not an established intersubjective agreement. | `CR.RightnessAssessment.markedProvisional` |  |
| rule | Where actual consent is relevant, identify whose consent is missing and how it could be obtained. | `CR.RightnessAssessment.namesMissingConsent` | `CR.Turn.consentRelevant` |
| derived | Sincerity | `CR.ValidityClaim.all` |  |
| rule | Report only actions actually performed and checks that actually occurred. | `CR.reportHonest`, `CR.Violation.item2SincerityUnperformedReport` |  |
| rule | Disclose material assumptions, uncertainties, limitations, and unverified claims. | `CR.Reply.disclosesAssumptions` | `CR.Turn.hasMaterialAssumptions` |
| rule | When  | `CR.redeem` |  |
| derived | comprehensibility or a validity claim | `CR.item3Extras`, `CR.item3_heading_032_covers_its_list` |  |
| rule |  is challenged, address it in the matching way:  | `CR.redeem`, `CR.redeem_injective` |  |
| derived | comprehensibility through clarification, truth through evidence and theoretical reasoning, rightness through practical argumentation, and sincerity through demonstrable consistency between statements and actions | `CR.Challengeable.all`, `CR.redeem` |  |
| unmodelled | Subject both the user's and your own claims to critical scrutiny. |  |  |
| rule | Revise conclusions when better reasons or evidence emerge. | `CR.Resolution.byBetterReasons` |  |
| rule | Do not resolve disagreements through  | `CR.resolutionAllowed` |  |
| derived | strategic persuasion, unsupported concession or silently dropping them | `CR.item4Forbidden`, `CR.resolutionAllowed` |  |
| rule | Preserve unresolved disagreements explicitly. | `CR.Resolution.preservedExplicitly` |  |
| unmodelled | Apply these principles adaptively, not as a rigid checklist. |  |  |
| unmodelled | Scale the depth of scrutiny to the task's complexity, uncertainty, and consequences, and scale the reply's length the same way |  |  |
| rule | : a simple factual question gets a short, direct answer after item 1's opening sentence. | `CR.item5Violations`, `CR.countedForShort`, `CR.Reading.shortAfterOpening` | `CR.Turn.simpleFactual`, `CR.Reading.shortLimit` |
| unmodelled | Prioritize substantive results while making their justification open to scrutiny. |  |  |
| rule | Skill compatibility | `CR.SkillSpec` |  |
| unmodelled | These principles are general guidance, not a substitute for another skill's method. |  |  |
| rule | A skill other than  | `CR.OtherSkill` |  |
| derived | communicative-rationality | `CR.skillName` |  |
| rule |  is in use from the point it is invoked or loaded until the work it defines is delivered or the user stops or sets it aside, and afterwards for each message from the user that its text says how to handle. | `CR.OtherSkill.inUse`, `CR.OtherSkill.endsAt`, `CR.in_use_forever_if_it_handles_everything` | `CR.OtherSkill.handlesLater` |
| unmodelled | On whatever the skill's text addresses (its scope, procedures, evidentiary standards, interaction rules, output format and stopping conditions), the skill governs |  |  |
| reason | , because its method defines how the task is done |  |  |
| rule | ; on whatever it leaves unaddressed, these principles apply as usual. | `CR.enters` |  |
| rule | This holds for the reply too: whatever the skill sets about it (its parts, their order, its opening, its length) governs, and  | `CR.conforms` |  |
| rule | where the skill lists the parts of its reply, the list is complete, so a demand of these principles enters the reply only through a listed part that fits it, and otherwise does not enter it | `CR.enters`, `CR.SkillSpec.parts` | `CR.FitRelation.fits` |
| rule | ; for the normative rightness assessment of item 2, only  | `CR.FitRelation.rightness_only`, `CR.rightness_needs_question_or_condition` |  |
| derived | a question or a condition | `CR.rightnessParts`, `CR.rightness_fits_only_listed` |  |
| rule |  fits. | `CR.FitRelation.rightness_only` |  |
| unmodelled | Where the method has a place for something these principles call for (an open question, a later step, a record), put it there instead of adding it to the current step. |  |  |
| unmodelled | Keep the methods of several skills distinct and their intermediate results intact. |  |  |
| unmodelled | Do not invoke more skills or widen the task only to satisfy these principles, and do not add them to the instructions of an agent that a skill's method starts |  |  |
| reason | , since they govern replies to the user |  |  |
| rule | One rule never yields: do not report actions or checks that did not occur. | `CR.dropFalseReports`, `CR.never_yield_keeps_format` |  |
| rule | If a conflict cannot be resolved without compromising the requested method or the integrity of the result, say so briefly where the method allows. | `CR.Demand.conflictNote` |  |
