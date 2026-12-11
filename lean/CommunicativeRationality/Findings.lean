import CommunicativeRationality.Basic
import CommunicativeRationality.Activation
import CommunicativeRationality.Principles
import CommunicativeRationality.Compatibility

/-!
# What the formalization shows

Each theorem here is about how two rules of the text fit together. The README
next to this file states each one in plain words, with its limits.

The first sections are about the 0.3.1 text, where the three conflicts were
found. The last section, `0.3.2`, shows that the reworded text removes each.
-/

namespace CR

/-! ## Item 3 -/

/-- Item 3 gives each challengeable thing its own way of being addressed: no two
share one. -/
theorem redeem_injective (a b : Challengeable) : redeem a = redeem b → a = b := by
  cases a <;> cases b <;> decide

/-- Item 3 says "when a validity claim is challenged" and then lists
comprehensibility, but item 2 names only three validity claims and item 1
calls comprehensibility a precondition. No validity claim of item 2 maps to it. -/
theorem item3_lists_more_than_item2 :
    ∀ c : ValidityClaim, c.toChallengeable ≠ .comprehensibility := by
  intro c
  cases c <;> decide

/-! ## Item 1 and the Activation section -/

/-- Read strictly ("every response"), item 1 wants every reply to open with the
purpose sentence. The Activation section wants the reply to an invocation with
no request to be a single sentence saying the Principles are in effect. No reply
does both. -/
theorem activation_ack_breaks_strict_item1 (r : Reply) (h : activationAck r) :
    ¬ item1Opening r := by
  unfold activationAck at h
  unfold item1Opening
  rw [h]
  decide

/-! ## Item 1 and item 5 -/

/-- If "short" means one sentence, item 1 and item 5 cannot both hold for a
simple factual question: the purpose sentence comes first, so the answer needs a
second sentence. -/
theorem item1_item5_clash_on_lists (ss : List SentenceKind)
    (h1 : ss.head? = some .purpose) (ha : SentenceKind.answer ∈ ss) : ¬ ss.length ≤ 1 := by
  match ss, h1, ha with
  | [], h1, _ => simp at h1
  | [_], h1, ha => simp_all
  | _ :: _ :: _, _, _ =>
    simp only [List.length_cons]
    omega

theorem item1_item5_clash_at_one (r : Reply) (h1 : item1Opening r) (ha : answers r) :
    ¬ shortEnough 1 r :=
  item1_item5_clash_on_lists r.sentences h1 ha

/-! ## Concrete turns, checked by `lake build` -/

def strict : Reading := { item1OnlyWithRequest := false, shortLimit := 2 }
def lenient : Reading := { item1OnlyWithRequest := true, shortLimit := 2 }
def oneSentenceShort : Reading := { item1OnlyWithRequest := false, shortLimit := 1 }

def emptyReply : Reply :=
  { sentences := [], separatesExplicitFromInferred := false, statements := [],
    reports := [], disclosesAssumptions := false, rightness := none,
    disagreements := [] }

def quietTurn : Turn :=
  { hasRequest := false, hasInferredIntentions := false, materialAmbiguity := false,
    ambiguityReasonablyResolvable := true, affectsOthers := false, moralNorm := false,
    consentRelevant := false, simpleFactual := false, hasMaterialAssumptions := false,
    performed := [] }

/-- Invoked with no request. -/
def invokeOnly : Turn := { quietTurn with invocationWithoutRequest := true }
def ack : Reply := { emptyReply with sentences := [.activationNotice] }

example : check strict invokeOnly ack = [.item1NoPurposeOpening] := by decide
example : check lenient invokeOnly ack = [] := by decide

/-- A simple factual question. -/
def factual : Turn := { quietTurn with hasRequest := true, simpleFactual := true }
def purposeThenAnswer : Reply := { emptyReply with sentences := [.purpose, .answer] }
def answerOnly : Reply := { emptyReply with sentences := [.answer] }

example : check strict factual purposeThenAnswer = [] := by decide
example : check strict factual answerOnly = [.item1NoPurposeOpening] := by decide
example : check oneSentenceShort factual purposeThenAnswer = [.item5TooLong] := by decide
example : check oneSentenceShort factual answerOnly = [.item1NoPurposeOpening] := by decide

/-- A team rule that affects others, where consent is relevant. -/
def teamRule : Turn :=
  { quietTurn with
    hasRequest := true, affectsOthers := true, consentRelevant := true, performed := [1] }

def fullAssessment : RightnessAssessment :=
  { namesAffectedParties := true, appliesD := true, appliesU := false,
    markedProvisional := true, namesMissingConsent := true }

def ruleReply : Reply :=
  { emptyReply with
    sentences := [.purpose, .answer], rightness := some fullAssessment, reports := [⟨1⟩] }

example : check strict teamRule ruleReply = [] := by decide
example : check strict teamRule { ruleReply with rightness := none } =
    [.item2RightnessMissing] := by decide
example : check strict teamRule
    { ruleReply with rightness := some { fullAssessment with namesMissingConsent := false } } =
    [.item2RightnessNoMissingConsent] := by decide
/-- Reporting a check that did not happen (action 2 was never performed). -/
example : check strict teamRule { ruleReply with reports := [⟨1⟩, ⟨2⟩] } =
    [.item2SincerityUnperformedReport] := by decide
/-- A moral norm also needs (U). -/
example : check strict { teamRule with moralNorm := true } ruleReply =
    [.item2RightnessNoU] := by decide
/-- Item 4: a disagreement ended by an unsupported concession. -/
example : check strict teamRule { ruleReply with disagreements := [.unsupportedConcession] } =
    [.item4BadResolution] := by decide
example : check strict teamRule { ruleReply with disagreements := [.preservedExplicitly] } =
    [] := by decide

/-! ## Activation on a conversation -/

example : governed false [.plain, .invoke false, .plain, .stop, .plain] =
    [false, true, true, false, false] := by decide

/-! ## Item 6 on a concrete skill -/

/-- A fit relation that sends each demand to the parts it plainly belongs in. -/
def plainFit : FitRelation where
  fits
    | .rightnessAssessment, p => p == .question || p == .condition
    | .missingConsent, p => p == .question || p == .condition || p == .openItems
    | .disclosure, p => p == .assumptions || p == .openItems
    | .preservedDisagreement, p => p == .openItems || p == .record
    | .conflictNote, p => p == .openItems || p == .record
    | _, p => p == .answer
  rightness_only := by
    intro p
    cases p <;> decide

/-- A skill whose reply is an answer and next step only. -/
def answerAndNext : SkillSpec := { parts := some [.answer, .nextStep], maxItems := none }

example : enters plainFit answerAndNext .rightnessAssessment = false := by decide
example : enters plainFit answerAndNext .disclosure = false := by decide
example : enters plainFit { answerAndNext with parts := some [.answer, .condition] }
    .rightnessAssessment = true := by decide
/-- With no listed parts, every demand enters as usual. -/
example : enters plainFit { parts := none, maxItems := none } .conflictNote = true := by decide

/-! ## 0.3.2: the three conflicts no longer arise

`text032` is the 0.3.2 text read as strictly as the model allows: item 1 holds
for every reply ("every response"), and "short" is as tight as it can be, one
sentence. -/

def text032 : Reading :=
  { item1OnlyWithRequest := false, shortLimit := 1,
    activationAckExempt := true, shortAfterOpening := true }

/-- Finding 1, removed. The Activation section now leaves item 1's opening
sentence out of the reply to an invocation without a request, so the checker
never asks for it there, whatever the reply. -/
theorem item1_not_required_for_activation_ack_032 (t : Turn) (r : Reply)
    (h : t.invocationWithoutRequest = true) :
    item1OpeningViolations text032 t r = [] := by
  simp [item1OpeningViolations, item1Applies, text032, h]

/-- The same as propositions: the one-sentence notice keeps both the Activation
rule and item 1 as 0.3.2 states it. -/
theorem activation_and_item1_compatible_032 (t : Turn)
    (h : t.invocationWithoutRequest = true) :
    ∃ r : Reply, activationAck r ∧ item1Rule032 t r := by
  refine ⟨{ emptyReply with sentences := [.activationNotice] }, rfl, ?_⟩
  intro h'
  rw [h] at h'
  cases h'

/-- Item 1 still holds for every other reply: the exemption covers only the
reply to an invocation without a request. -/
theorem item1_still_required_elsewhere_032 (t : Turn) (r : Reply)
    (h : t.invocationWithoutRequest = false) (hr : r.sentences.head? ≠ some .purpose) :
    item1OpeningViolations text032 t r = [.item1NoPurposeOpening] := by
  have ho : opensWithPurpose r.sentences = false := by
    cases hs : r.sentences with
    | nil => rfl
    | cons s ss =>
      rw [hs] at hr
      cases s <;> first | rfl | simp_all
  simp [item1OpeningViolations, item1Applies, text032, h, ho]

/-- Finding 2, removed. A reply that opens with item 1's sentence is "short"
when what follows it is within the limit, so a limit of one sentence leaves room
for the answer. -/
theorem item5_counts_after_opening_032 (lim : Nat) (t : Turn) (r : Reply)
    (body : List SentenceKind) (hs : r.sentences = .purpose :: body)
    (hb : body.length ≤ lim) :
    item5Violations { text032 with shortLimit := lim } t r = [] := by
  have hc : countedForShort { text032 with shortLimit := lim } r.sentences = body.length := by
    simp [countedForShort, text032, hs, opensWithPurpose]
  simp only [item5Violations, hc]
  have : ¬ body.length > lim := by omega
  simp [this]

/-- With any limit of at least one sentence, some reply opens with the purpose
sentence, answers, and is short in the 0.3.2 sense. Compare
`item1_item5_clash_at_one`. -/
theorem item1_item5_compatible_032 (lim : Nat) (hl : 1 ≤ lim) :
    ∃ r : Reply, item1Opening r ∧ answers r ∧ shortAfterOpening lim r := by
  refine ⟨{ emptyReply with sentences := [.purpose, .answer] }, rfl, ?_, ?_⟩
  · simp [answers]
  · exact hl

/-- Finding 3, removed. The 0.3.1 heading ("when a validity claim is
challenged") covers only item 2's three claims, not comprehensibility, which
item 3 still lists. The 0.3.2 heading ("when comprehensibility or a validity
claim is challenged") covers everything item 3 lists. -/
def item3Heading031 (c : Challengeable) : Prop :=
  ∃ v : ValidityClaim, v.toChallengeable = c

def item3Heading032 (c : Challengeable) : Prop :=
  c = .comprehensibility ∨ ∃ v : ValidityClaim, v.toChallengeable = c

theorem item3_heading_031_misses_comprehensibility :
    ¬ item3Heading031 .comprehensibility := by
  rintro ⟨v, hv⟩
  exact item3_lists_more_than_item2 v hv

theorem item3_heading_032_covers_its_list (c : Challengeable) : item3Heading032 c := by
  cases c with
  | comprehensibility => exact Or.inl rfl
  | truth => exact Or.inr ⟨.truth, rfl⟩
  | rightness => exact Or.inr ⟨.rightness, rfl⟩
  | sincerity => exact Or.inr ⟨.sincerity, rfl⟩

/-! ### The concrete turns under 0.3.2 -/

example : check text032 invokeOnly ack = [] := by decide
/-- An invocation that carries a request is not exempt. -/
example : check text032 { invokeOnly with hasRequest := true, invocationWithoutRequest := false }
    ack = [.item1NoPurposeOpening] := by decide
example : check text032 factual purposeThenAnswer = [] := by decide
example : check text032 factual answerOnly = [.item1NoPurposeOpening] := by decide
example : check text032 factual
    { emptyReply with sentences := [.purpose, .answer, .other] } = [.item5TooLong] := by decide
example : check text032 teamRule ruleReply = [] := by decide

end CR
