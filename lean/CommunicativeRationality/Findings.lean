import CommunicativeRationality.Basic
import CommunicativeRationality.Activation
import CommunicativeRationality.Principles
import CommunicativeRationality.Compatibility

/-!
# What the formalization shows

Each theorem here is about how two rules of the text fit together. The README
next to this file states each one in plain words, with its limits.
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
def invokeOnly : Turn := quietTurn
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

end CR
