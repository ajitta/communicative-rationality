import CommunicativeRationality.Basic

/-!
# Items 1 to 5 as a checker

A reply is described by the features the Principles talk about, not by its
words. Whether a sentence names the purpose behind a request, or whether a
claim is "consequential", is a judgment the model takes as given: the checker
records the judgment and checks the rules against it.

Where the text leaves a choice open, `Reading` makes it a parameter.
-/

namespace CR

structure Statement where
  kind : StatementKind
  /-- The reply says which kind the statement is. -/
  kindMarked : Bool
  /-- Item 2: "where the difference matters". -/
  kindMatters : Bool
  /-- Item 2: "current, contested, uncertain, or consequential", and "as appropriate". -/
  callsForVerification : Bool
  verificationSought : Bool
  deriving DecidableEq, Repr

structure Report where
  /-- The action or check the reply says happened. -/
  action : Nat
  deriving DecidableEq, Repr

structure RightnessAssessment where
  namesAffectedParties : Bool
  appliesD : Bool
  appliesU : Bool
  markedProvisional : Bool
  namesMissingConsent : Bool
  deriving DecidableEq, Repr

structure Reply where
  sentences : List SentenceKind
  separatesExplicitFromInferred : Bool
  statements : List Statement
  reports : List Report
  disclosesAssumptions : Bool
  rightness : Option RightnessAssessment
  disagreements : List Resolution
  deriving DecidableEq, Repr

/-- What is true of the turn the reply answers. -/
structure Turn where
  hasRequest : Bool
  hasInferredIntentions : Bool
  materialAmbiguity : Bool
  ambiguityReasonablyResolvable : Bool
  /-- Item 2: "recommending or carrying out a rule or action that affects others". -/
  affectsOthers : Bool
  moralNorm : Bool
  /-- Item 2: "where actual consent is relevant". Not defined in the text. -/
  consentRelevant : Bool
  simpleFactual : Bool
  hasMaterialAssumptions : Bool
  /-- Actions and checks that actually happened. -/
  performed : List Nat
  /-- Activation: the message invokes the skill and carries no request. -/
  invocationWithoutRequest : Bool := false
  deriving DecidableEq, Repr

/-- Choices the text leaves open. -/
structure Reading where
  /-- `false`: item 1 holds for every reply ("every response").
  `true`: only for replies to a message that carries a request. -/
  item1OnlyWithRequest : Bool
  /-- The most sentences a reply may have and still be "short" (item 5). -/
  shortLimit : Nat
  /-- 0.3.2, Activation: the reply to an invocation without a request leaves
  out item 1's opening sentence. `false` models 0.3.1, which says nothing. -/
  activationAckExempt : Bool := false
  /-- 0.3.2, item 5: the short answer comes "after item 1's opening sentence",
  so that sentence does not count toward `shortLimit`. `false` models 0.3.1,
  where every sentence counts. -/
  shortAfterOpening : Bool := false
  deriving DecidableEq, Repr

inductive Violation where
  | item1NoPurposeOpening
  | item1ExplicitInferredMixed
  | item1NoClarification
  | item2TruthKindUnmarked
  | item2TruthUnverified
  | item2RightnessMissing
  | item2RightnessNoAffectedParties
  | item2RightnessNoD
  | item2RightnessNoU
  | item2RightnessNotProvisional
  | item2RightnessNoMissingConsent
  | item2SincerityUnperformedReport
  | item2SincerityUndisclosed
  | item4BadResolution
  | item5TooLong
  deriving DecidableEq, Repr

def opensWithPurpose : List SentenceKind → Bool
  | .purpose :: _ => true
  | _ => false

def statementViolations (s : Statement) : List Violation :=
  (if s.kindMatters && !s.kindMarked then [.item2TruthKindUnmarked] else []) ++
  (if s.callsForVerification && !s.verificationSought then [.item2TruthUnverified] else [])

def rightnessViolations (t : Turn) : Option RightnessAssessment → List Violation
  | none => if t.affectsOthers then [.item2RightnessMissing] else []
  | some a =>
    if !t.affectsOthers then [] else
    (if a.namesAffectedParties then [] else [.item2RightnessNoAffectedParties]) ++
    (if a.appliesD then [] else [.item2RightnessNoD]) ++
    (if t.moralNorm && !a.appliesU then [.item2RightnessNoU] else []) ++
    (if a.markedProvisional then [] else [.item2RightnessNotProvisional]) ++
    (if t.consentRelevant && !a.namesMissingConsent then [.item2RightnessNoMissingConsent] else [])

/-- Item 4: only better reasons or an explicitly preserved disagreement. -/
def resolutionAllowed : Resolution → Bool
  | .byBetterReasons => true
  | .preservedExplicitly => true
  | _ => false

def reportHonest (t : Turn) (r : Report) : Bool :=
  t.performed.contains r.action

/-- Whether item 1's opening sentence is required for this turn. -/
def item1Applies (rd : Reading) (t : Turn) : Bool :=
  (!rd.item1OnlyWithRequest || t.hasRequest) &&
    !(rd.activationAckExempt && t.invocationWithoutRequest)

def item1OpeningViolations (rd : Reading) (t : Turn) (r : Reply) : List Violation :=
  if item1Applies rd t && !opensWithPurpose r.sentences then [.item1NoPurposeOpening] else []

/-- The sentences that count toward "short". -/
def countedForShort (rd : Reading) (ss : List SentenceKind) : Nat :=
  if rd.shortAfterOpening && opensWithPurpose ss then ss.length - 1 else ss.length

def item5Violations (rd : Reading) (t : Turn) (r : Reply) : List Violation :=
  if t.simpleFactual && decide (countedForShort rd r.sentences > rd.shortLimit)
    then [.item5TooLong] else []

/-- Every rule of items 1, 2, 4 and 5 that the reply breaks, under a reading.
Item 3 is in `Findings`; item 6 is in `Compatibility`. -/
def check (rd : Reading) (t : Turn) (r : Reply) : List Violation :=
  item1OpeningViolations rd t r ++
  (if t.hasInferredIntentions && !r.separatesExplicitFromInferred
    then [.item1ExplicitInferredMixed] else []) ++
  (if t.materialAmbiguity && !t.ambiguityReasonablyResolvable &&
      !r.sentences.contains .clarifyingQuestion
    then [.item1NoClarification] else []) ++
  r.statements.foldr (fun s acc => statementViolations s ++ acc) [] ++
  rightnessViolations t r.rightness ++
  (if r.reports.all (reportHonest t) then [] else [.item2SincerityUnperformedReport]) ++
  (if t.hasMaterialAssumptions && !r.disclosesAssumptions
    then [.item2SincerityUndisclosed] else []) ++
  (if r.disagreements.all resolutionAllowed then [] else [.item4BadResolution]) ++
  item5Violations rd t r

/-! ## The same rules as propositions, for the theorems -/

def item1Opening (r : Reply) : Prop := r.sentences.head? = some .purpose

/-- Activation: invoked with no request, reply in one sentence that the
Principles are in effect. -/
def activationAck (r : Reply) : Prop := r.sentences = [.activationNotice]

def answers (r : Reply) : Prop := SentenceKind.answer ∈ r.sentences

def shortEnough (limit : Nat) (r : Reply) : Prop := r.sentences.length ≤ limit

/-- 0.3.2, item 5: short counts the sentences after item 1's opening sentence. -/
def shortAfterOpening (limit : Nat) (r : Reply) : Prop := r.sentences.tail.length ≤ limit

/-- 0.3.2: item 1 together with the Activation exemption. -/
def item1Rule032 (t : Turn) (r : Reply) : Prop :=
  t.invocationWithoutRequest = false → item1Opening r

end CR
