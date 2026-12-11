import CommunicativeRationality.Clauses

/-!
# Which clauses matter, and which overlap

`Redundancy.lean` asked, for each coarse violation, whether one turn and reply
show it alone. Here the same question is asked clause by clause, with
`fineCheckWith` and its switch:

* a **duty** or a **prohibition** matters if some reply breaks it and nothing
  else, so that dropping it turns a failing reply into a passing one;
* a **trigger** or an **exception** matters if some reply passes with it and
  fails without it.

`every_clause_matters` proves this for every clause the checker runs, each by a
witness that `decide` checks. A clause outside the checker is examined by its own
theorem below.

The overlaps found at this level are of three kinds: a clause that says again
what another clause says (`otherwise_is_contrapositive`), a clause that follows
from the reason given for it once that reason is stated as a premise
(`ack_ban_follows_from_its_reason`), and two clauses that are one judgment read
with opposite signs (`opening_duty_is_ack_ban`). Each is an implication inside
the model; none says which wording readers follow better.
-/

namespace CR

/-! ## Witnesses -/

def invokeNoRequest : FTurn := { invoking := true, hasRequest := false }
def ra : FTurn := { ruleOrAction := true, affects := true }
def withStatement (s : FStatement) : FReply := { statements := [s] }
def withAssessmentF (a : FAssessment) : FReply := { rightness := some a }
def withMethod (m : MethodJudgments) : FTurn := { m := m }
def noticeSent : Sent := { saysInEffect := true }

/-- For each clause the checker runs, a turn and a reply that show it matters. -/
def clauseWitness : ClauseId → FTurn × FReply
  -- Activation
  | .actIfRequest => ({}, { sentences := [goalSent] })
  | .actAnswer => ({ invoking := true }, { sentences := [goalSent] })
  | .actIfNone => ({}, {})
  | .ackOne => (invokeNoRequest, { sentences := [noticeSent, noticeSent] })
  | .ackInEffect => (invokeNoRequest, { sentences := [{}] })
  | .ackWait => (invokeNoRequest, { sentences := [noticeSent], startsWork := true })
  | .ackExempt => (invokeNoRequest, { sentences := [noticeSent] })
  | .ackNoOpening => (invokeNoRequest, { sentences := [{ namesGoal := true, saysInEffect := true }] })
  -- Item 1
  | .i1Open => ({}, { sentences := [answerSent] })
  | .i1One => ({}, { sentences := [goalSent, goalSent, answerSent] })
  | .i1NotParaphrase => ({}, { sentences := [{ namesGoal := true, restatesRequest := true }, answerSent] })
  | .i1Separate => ({ inferred := true }, { separates := false })
  | .i1Clarify => ({ material := true, resolvable := false }, {})
  | .i1Material => ({ resolvable := false }, {})
  | .i1Unresolvable => ({ material := true }, {})
  -- Item 2, truth
  | .tGround => ({}, withStatement { grounded := false })
  | .tDistinguish => ({}, withStatement { matters := true })
  | .tMatters => ({}, withStatement {})
  | .tExternal => ({}, withStatement { features := [.current], appropriate := true })
  | .tCounter => ({}, withStatement { features := [.current], appropriate := true, checks := [0], counterSought := false })
  | .tFeatures => ({}, withStatement { appropriate := true })
  | .tAppropriate => ({}, withStatement { features := [.current] })
  -- Item 2, rightness
  | .rApply => (ra, {})
  | .rRuleOrAction => ({ affects := true }, {})
  | .rAffects => ({ ruleOrAction := true }, {})
  | .rParties => ({ ra with affected := [1] }, withAssessmentF {})
  | .rD => (ra, withAssessmentF { dAnswered := false })
  | .rMoral => (ra, withAssessmentF { uAnswered := false })
  | .rU => ({ ra with moral := true }, withAssessmentF { uAnswered := false })
  | .rProvisional => (ra, withAssessmentF { provisional := false })
  | .rNotAgreement => (ra, withAssessmentF { claimsAgreement := true })
  | .rConsentRelevant => ({ ra with missingConsent := [1] }, withAssessmentF {})
  | .rMissing => ({ ra with consentRelevant := true, missingConsent := [1] }, withAssessmentF {})
  | .rHow => ({ ra with consentRelevant := true }, withAssessmentF { howObtain := false })
  -- Item 2, sincerity
  | .sActions => ({}, { reportedActions := [1] })
  | .sChecks => ({}, { reportedChecks := [1] })
  | .sDisclose => ({ items := [(.assumption, true)] }, {})
  | .sMaterial => ({ items := [(.assumption, false)] }, {})
  -- Item 3
  | .i3Challenged => ({}, {})
  | .i3Match => ({ challenged := true }, {})
  -- Item 4
  | .i4ScrutUser => ({}, { scrutinizesUser := false })
  | .i4ScrutOwn => ({}, { scrutinizesOwn := false })
  | .i4Revise => ({ betterReasons := true }, { revised := false })
  | .i4Better => ({}, { revised := false })
  | .i4DoNot => ({}, { disagreements := [.strategicPersuasion] })
  | .i4Preserve => ({}, { disagreements := [.droppedSilently] })
  -- Item 5
  | .i5Simple => ({}, { sentences := [goalSent, answerSent, answerSent] })
  | .i5Short => ({ simple := true }, { sentences := [goalSent, answerSent, answerSent] })
  | .i5Direct => ({ simple := true }, { sentences := [goalSent, {}] })
  | .i5AfterOpening => ({ simple := true }, {})
  -- Item 6
  | .i6HasPlace => (withMethod { placedThere := false }, {})
  | .i6PutThere => (withMethod { hasPlace := true, placedThere := false }, {})
  | .i6NotCurrent => (withMethod { hasPlace := true, addedToCurrentStep := true }, {})
  | .i6Distinct => (withMethod { methodsDistinct := false }, {})
  | .i6Intact => (withMethod { resultsIntact := false }, {})
  | .i6NoMoreSkills => (withMethod { onlyToSatisfy := true, invokesMoreSkills := true }, {})
  | .i6NoWiden => (withMethod { onlyToSatisfy := true, widensTask := true }, {})
  | .i6OnlyToSatisfy => (withMethod { invokesMoreSkills := true }, {})
  | .i6NoAgent => (withMethod { addsToAgent := true }, {})
  | .i6Conflict => (withMethod { methodAllows := true }, {})
  | .i6SaySo => (withMethod { conflictUnresolvable := true, methodAllows := true }, {})
  | .i6WhereAllowed => (withMethod { conflictUnresolvable := true }, {})
  | _ => ({}, {})

/-- The limit on "short" used by every witness: one sentence after the opening,
as in `text032`. -/
def witnessLimit : Nat := 1

/-- Whether the witness shows the clause matters, as the module comment defines
it for the clause's role. -/
def clauseMatters (c : ClauseId) : Bool :=
  let (t, r) := clauseWitness c
  let kept := fineCheckWith witnessLimit keepAll t r
  let dropped := fineCheckWith witnessLimit (dropOnly c) t r
  match c.info.role with
  | .duty | .prohibition => kept == [c] && dropped.isEmpty
  | .trigger | .exception => kept.isEmpty && !dropped.isEmpty
  | _ => false

/-- The reply that breaks nothing. -/
theorem base_passes : fineCheck witnessLimit {} {} = [] := by decide

theorem checker_clause_count : checkerClauses.length = 62 := by decide
theorem clause_count : ClauseId.all.length = 88 := by decide

/-- Every clause the checker runs changes some verdict when it is dropped. So no
clause of the checker is implied by the others. -/
theorem every_clause_matters : checkerClauses.all clauseMatters = true := by decide

/-! ## Cut A does not hold at this level

Cut A, which `Candidate.lean` applied until this model, removed "If the invoking
message carries a request, answer that request under the Principles", because
the coarse model had no rule that a reply answers its request. Here that
sentence is two clauses, a trigger and a duty, and each matters, so the
candidate no longer applies cut A. -/

theorem cut_A_fails_at_clause_level :
    clauseMatters .actAnswer = true ∧ clauseMatters .actIfRequest = true := by decide

/-! ## Item 1 and the Activation reply

"leave out item 1's opening sentence in that reply" is read twice: as an
exception to item 1's duty, and as a prohibition on that reply. The duty and the
prohibition are one judgment, the first sentence names a goal, with opposite
signs. -/

theorem opening_duty_is_ack_ban : clI1Open = clAckNoOpening := rfl

/-- So the exception is needed: without it, a message that invokes the skill with
no request has no reply that passes. -/
theorem no_ack_reply_without_exemption (r : FReply) :
    activationV (dropOnly .ackExempt) invokeNoRequest r ++
      item1V (dropOnly .ackExempt) invokeNoRequest r ≠ [] := by
  cases h : headNamesGoal r <;>
    simp [activationV, item1V, need, ban, trig, exc, dropOnly, clActIfRequest, clActIfNone,
      invokeNoRequest, clAckNoOpening, clI1Open, clAckExempt, h]

/-- The reason given for it, "there is no request yet whose purpose it could
name", read as a premise: with no request, no sentence names a goal. Under that
premise the prohibition never fires, so it is the reason's consequence and not
a further rule. The premise is not in the model; it is a reading of the reason. -/
def noGoalWithoutRequest (t : FTurn) (r : FReply) : Prop :=
  t.hasRequest = false → r.sentences.all (fun s => !s.namesGoal) = true

theorem ack_ban_follows_from_its_reason (t : FTurn) (r : FReply)
    (h : noGoalWithoutRequest t r) (hn : clActIfNone t = true) :
    clAckNoOpening r = false := by
  have hr : t.hasRequest = false := by
    simp [clActIfNone] at hn; exact hn.2
  have hall := h hr
  unfold clAckNoOpening headNamesGoal
  cases hs : r.sentences with
  | nil => rfl
  | cons s rest =>
    rw [hs] at hall
    simp at hall
    simp [hall.1]

/-- The Activation reply's duties do not give the prohibition: one sentence that
says the Principles are in effect can also name a goal. -/
theorem ack_duties_leave_opening_open :
    let r : FReply := { sentences := [{ namesGoal := true, saysInEffect := true }] }
    clAckOne r = true ∧ clAckInEffect r = true ∧ clAckWait r = true ∧ clAckNoOpening r = true := by
  decide

/-! ## Item 1: what the coarse model merged

`SentenceKind` makes a sentence either a purpose or a paraphrase, so in the
coarse model "not a paraphrase of the request itself" adds nothing to "naming the
purpose". With the two judgments apart, it does: a sentence can name the goal by
restating the request. -/

theorem coarse_purpose_excludes_paraphrase (ss : List SentenceKind) :
    opensWithPurpose ss = true → ss.head? ≠ some .paraphrase := by
  cases ss with
  | nil => simp [opensWithPurpose]
  | cons s rest => cases s <;> simp [opensWithPurpose]

theorem fine_paraphrase_ban_independent :
    let r : FReply := { sentences := [{ namesGoal := true, restatesRequest := true }, answerSent] }
    clI1Open r = true ∧ clI1NotParaphrase r = true := by decide

/-! ## Item 5 against Activation

"direct" and "short" overlap with the Activation duty to answer only on turns
that invoke the skill with a request. On such a turn, an opening that does not
itself answer and one sentence after it make "direct" follow from "short" and
"answer". With two sentences allowed it does not. -/

theorem direct_from_short_and_answer (r : FReply) (hs : clI5Short 1 r.sentences.tail = true)
    (ha : clActAnswer r = true) (hh : r.sentences.head?.map (·.answers) = some false) :
    clI5Direct r.sentences.tail = true := by
  unfold clI5Short at hs
  unfold clActAnswer at ha
  unfold clI5Direct
  cases hr : r.sentences with
  | nil => simp [hr] at hh
  | cons s rest =>
    rw [hr] at hs ha hh
    simp at hh
    cases rest with
    | nil => simp [hh] at ha
    | cons s2 rest2 =>
      cases rest2 with
      | nil => simp [hh] at ha; simp [ha]
      | cons _ _ => simp at hs

theorem direct_not_from_short_at_two :
    let r : FReply := { sentences := [goalSent, {}, answerSent] }
    clI5Short 2 r.sentences.tail = true ∧ clActAnswer r = true ∧ clI5Direct r.sentences.tail = false := by
  decide

/-- The other way: a direct body answers, so on a simple question "direct" gives
what the Activation duty asks. -/
theorem direct_gives_answer (r : FReply) (h : clI5Direct r.sentences.tail = true) :
    clActAnswer r = true := by
  unfold clI5Direct at h
  unfold clActAnswer
  cases hr : r.sentences with
  | nil => simp [hr] at h
  | cons s rest =>
    rw [hr] at h
    simp at h
    cases rest with
    | nil => simp at h
    | cons s2 _ => simp at h; simp [h]

/-! ## Item 6 -/

/-- "and otherwise does not enter it" says again what "only through a listed part
that fits it" says: one is the contrapositive of the other. The text never says
that a demand that fits a listed part must enter the reply, so the clause does
not add that either. -/
theorem otherwise_is_contrapositive (fit : FitRelation) (s : SkillSpec) (d : Demand) (placed : Bool) :
    clI6Otherwise fit s d placed = clI6OnlyListed fit s d placed := by
  unfold clI6Otherwise clI6OnlyListed
  cases enters fit s d <;> cases placed <;> rfl

/-- "the list is complete" gives that an item is in a listed part. -/
theorem complete_list_gives_listed_part (s : SkillSpec) (items : List Item) (i : Item)
    (h : clI6Complete s items) (hi : i ∈ items) (ps : List PartKind) (hp : s.parts = some ps) :
    i.part ∈ ps := h i hi ps hp

/-- It does not give "that fits it": a reply can keep to the listed parts while a
demand finds no part that fits it. So the "so" links the list's completeness to
"only through a listed part", and "that fits it" is a further rule. -/
theorem listed_part_need_not_fit :
    clI6Complete answerAndNext [⟨.answer, none⟩] ∧
      enters plainFit answerAndNext .rightnessAssessment = false := by
  refine ⟨?_, by decide⟩
  intro i hi ps hp
  simp at hi
  subst hi
  simp [answerAndNext] at hp
  subst hp
  simp

theorem any_not_eq_not_all (l : List Nat) (p : Nat → Bool) :
    l.any (fun a => !p a) = !l.all p := by
  induction l with
  | nil => rfl
  | cons a as ih => simp only [List.any_cons, List.all_cons, ih, Bool.not_and]

/-- The rule that never yields is item 2's two clauses on reports, joined. This is
cut E again, at the level of clauses. -/
theorem never_yield_is_two_sincerity_clauses (t : FTurn) (r : FReply) :
    clI6NoFalseReport t r = !(clSActions t r && clSChecks t r) := by
  unfold clI6NoFalseReport clSActions clSChecks
  rw [Bool.not_and, any_not_eq_not_all, any_not_eq_not_all]

/-! ## Item 2: clauses that look alike and are not -/

/-- "Seek external verification" and "Disclose ... unverified claims" are not one
rule: a claim that called for verification and got none breaks the first even
when the reply discloses it. -/
theorem external_check_not_disclosure :
    let s : FStatement := { features := [.consequential], appropriate := true }
    let r : FReply := { statements := [s], disclosed := [.unverifiedClaim] }
    fineCheck witnessLimit { items := [(.unverifiedClaim, true)] } r = [.tExternal] := by decide

/-- "not an established intersubjective agreement" is not "Treat the result as a
provisional assessment": an assessment can be marked provisional and still claim
that everyone agrees. -/
theorem agreement_not_from_provisional :
    fineCheck witnessLimit ra (withAssessmentF { claimsAgreement := true }) = [.rNotAgreement] := by
  decide

/-- Item 1's clarification and item 3's matching way are separate: a challenge to
comprehensibility is answered by clarification, but asking a clarifying question
does not answer a challenge. -/
theorem clarifying_question_not_item3 :
    fineCheck witnessLimit { challenged := true, challengeOf := .comprehensibility }
      { sentences := [goalSent, { asksClarification := true }] } = [.i3Match] := by decide

/-! ## The coarse model, lifted

On the turns of `Findings.lean`, the clause checker flags the same coarse
violations as `check text032`. -/

theorem lift_agrees :
    [ (factual, purposeThenAnswer), (factual, answerOnly), (invokeOnly, ack),
      (teamRule, ruleReply), (teamRule, { ruleReply with rightness := none }),
      (teamRule, { ruleReply with rightness := some { fullAssessment with namesMissingConsent := false } }),
      (teamRule, { ruleReply with reports := [⟨1⟩, ⟨2⟩] }),
      ({ teamRule with moralNorm := true }, ruleReply),
      (teamRule, { ruleReply with disagreements := [.unsupportedConcession] }),
      (teamRule, { ruleReply with disagreements := [.droppedSilently] }),
      ({ factual with simpleFactual := true }, { purposeThenAnswer with sentences := [.purpose, .answer, .answer] }),
      ({ quietTurn with hasRequest := true, hasInferredIntentions := true }, okReply),
      ({ quietTurn with hasRequest := true, materialAmbiguity := true, ambiguityReasonablyResolvable := false }, okReply),
      ({ quietTurn with hasRequest := true, hasMaterialAssumptions := true }, okReply) ].all
      (fun (p : Turn × Reply) => agreesWithCoarse p.1 p.2) = true := by decide

end CR
