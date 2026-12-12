import CommunicativeRationality.Basic

/-!
# Item 6: skill compatibility

Three parts of item 6 are modelled:

* when another skill is in use;
* which demands of the Principles may enter a reply whose parts a skill lists;
* the one rule that never yields, and whether keeping it can break a skill's
  format.
-/

namespace CR

/-! ## When another skill is in use -/

structure OtherSkill where
  invokedAt : Nat
  /-- The message at which its work is delivered, or the user stops it or sets
  it aside; `none` while none of these has happened. Taken as inclusive. -/
  endsAt : Option Nat
  /-- Later user messages that its text says how to handle. -/
  handlesLater : Nat → Bool

def OtherSkill.inUse (s : OtherSkill) (n : Nat) : Bool :=
  decide (s.invokedAt ≤ n) &&
    match s.endsAt with
    | none => true
    | some e => decide (n ≤ e) || s.handlesLater n

/-- A skill whose text says how to handle every later message stays in use
for the rest of the conversation, even after its work is delivered. -/
theorem in_use_forever_if_it_handles_everything (s : OtherSkill)
    (h : ∀ n, s.handlesLater n = true) (n : Nat) (hn : s.invokedAt ≤ n) :
    s.inUse n = true := by
  unfold OtherSkill.inUse
  cases he : s.endsAt with
  | none => simp [hn]
  | some e => simp [hn, h n]

/-! ## Which demands enter a reply whose parts are listed -/

/-- Parts a skill's reply can have. -/
inductive PartKind where
  | question
  | condition
  | answer
  | assumptions
  | openItems
  | nextStep
  | record
  | other
  deriving DecidableEq, Repr

/-- What the Principles call for in a reply. -/
inductive Demand where
  | purposeSentence
  | explicitVsInferred
  | clarification
  | statementKinds
  | verification
  | rightnessAssessment
  | missingConsent
  | disclosure
  | preservedDisagreement
  | conflictNote
  deriving DecidableEq, Repr

/-- Which part a demand fits. Item 6 fixes this only for the rightness
assessment ("only a question or a condition fits"); for every other demand the
text leaves it to judgment, so it is a parameter here. -/
structure FitRelation where
  fits : Demand → PartKind → Bool
  rightness_only :
    ∀ p, fits .rightnessAssessment p = true → p = .question ∨ p = .condition

structure SkillSpec where
  /-- `some ps`: the skill lists the parts of its reply. Item 6 reads the list
  as complete. -/
  parts : Option (List PartKind)
  /-- A cap on the number of items in the reply, if the skill sets one. -/
  maxItems : Option Nat
  deriving DecidableEq, Repr

/-- Item 6: "a demand of these principles enters the reply only through a
listed part that fits it, and otherwise does not enter it". -/
def enters (fit : FitRelation) (s : SkillSpec) (d : Demand) : Bool :=
  match s.parts with
  | none => true
  | some ps => ps.any (fit.fits d)

theorem any_false_of_forall {α : Type} (l : List α) (p : α → Bool)
    (h : ∀ x ∈ l, p x = false) : l.any p = false := by
  induction l with
  | nil => rfl
  | cons a t ih =>
    simp only [List.any]
    simp [h a (by simp), ih (fun x hx => h x (by simp [hx]))]

/-- If a skill lists its parts and none is a question or a condition, the
rightness assessment cannot enter the reply, whatever else the skill lists. -/
theorem rightness_needs_question_or_condition (fit : FitRelation)
    (ps : List PartKind) (m : Option Nat)
    (hq : PartKind.question ∉ ps) (hc : PartKind.condition ∉ ps) :
    enters fit ⟨some ps, m⟩ .rightnessAssessment = false := by
  show ps.any (fit.fits .rightnessAssessment) = false
  apply any_false_of_forall
  intro x hx
  cases hf : fit.fits .rightnessAssessment x with
  | false => rfl
  | true =>
    rcases fit.rightness_only x hf with rfl | rfl
    · exact absurd hx hq
    · exact absurd hx hc

/-! ## The rule that never yields -/

/-- One item of a reply under a skill: the part it goes in, and, if it reports
an action or check, which one. -/
structure Item where
  part : PartKind
  reportOf : Option Nat
  deriving DecidableEq, Repr

def partsOk (s : SkillSpec) (i : Item) : Prop := ∀ ps, s.parts = some ps → i.part ∈ ps

def lengthOk (s : SkillSpec) (items : List Item) : Prop :=
  ∀ n, s.maxItems = some n → items.length ≤ n

/-- The reply has only the listed parts and no more items than the cap. -/
def conforms (s : SkillSpec) (items : List Item) : Prop :=
  (∀ i ∈ items, partsOk s i) ∧ lengthOk s items

def honestItem (performed : List Nat) (i : Item) : Bool :=
  match i.reportOf with
  | none => true
  | some a => performed.contains a

/-- Drop every report of an action or check that did not happen. -/
def dropFalseReports (performed : List Nat) (items : List Item) : List Item :=
  items.filter (honestItem performed)

/-- Keeping the rule that never yields cannot break a skill's format, when the
format is a list of parts and a cap: dropping the false reports from a
conforming reply leaves a conforming reply with no false report. -/
theorem never_yield_keeps_format (s : SkillSpec) (performed : List Nat)
    (items : List Item) (h : conforms s items) :
    conforms s (dropFalseReports performed items) ∧
      ∀ i ∈ dropFalseReports performed items, honestItem performed i = true := by
  obtain ⟨hp, hm⟩ := h
  refine ⟨⟨fun i hi => hp i (List.mem_filter.mp hi).1, fun n hn => ?_⟩,
    fun i hi => (List.mem_filter.mp hi).2⟩
  exact Nat.le_trans (List.length_filter_le ..) (hm n hn)

end CR
