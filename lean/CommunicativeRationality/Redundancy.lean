import CommunicativeRationality.Basic
import CommunicativeRationality.Activation
import CommunicativeRationality.Principles
import CommunicativeRationality.Compatibility
import CommunicativeRationality.Findings
import CommunicativeRationality.Source

/-!
# Which rules the model shows to be redundant, and which it does not

A sentence is redundant *in the model* when the model's other definitions
already say what it says: removing it changes no verdict the model can give.
That is a fact about the model, not about readers. Two limits hold throughout:

* The model takes the judgments the text leaves to the reader as given
  (`Turn.materialAmbiguity`, `Statement.kindMatters`, `FitRelation.fits` and
  the like). A sentence that only tells the reader *how* to make one of those
  judgments has no counterpart here, so the model cannot show it redundant.
* Where a theorem below needs a reading of the text, the reading is a
  definition or a hypothesis in the theorem, and the README says which.

Section 1 shows that no rule of the checker (items 1, 2, 4 and 5) follows from
the others. Section 2 proves the cuts the candidate text makes. Section 3
records what was tried and does not hold.
-/

namespace CR

/-! ## 1. Every rule of the checker is independent

For each rule there is a turn and a reply that break that rule and no other.
So a checker without the rule would accept a reply the full checker rejects:
no rule of items 1, 2, 4 and 5 follows from the others. This is under the
0.3.2 reading `text032`. -/

def reqTurn : Turn := { quietTurn with hasRequest := true }
def okReply : Reply := purposeThenAnswer

def stmt (matters calls : Bool) : Statement :=
  { kind := .fact, kindMarked := false, kindMatters := matters,
    callsForVerification := calls, verificationSought := false }

def affects : Turn := { reqTurn with affectsOthers := true }
def withAssessment (a : RightnessAssessment) : Reply := { okReply with rightness := some a }

/-- A turn and a reply that break exactly one rule. -/
def witness : Violation → Turn × Reply
  | .item1NoPurposeOpening => (reqTurn, answerOnly)
  | .item1ExplicitInferredMixed => ({ reqTurn with hasInferredIntentions := true }, okReply)
  | .item1NoClarification =>
    ({ reqTurn with materialAmbiguity := true, ambiguityReasonablyResolvable := false }, okReply)
  | .item2TruthKindUnmarked => (reqTurn, { okReply with statements := [stmt true false] })
  | .item2TruthUnverified => (reqTurn, { okReply with statements := [stmt false true] })
  | .item2RightnessMissing => (affects, okReply)
  | .item2RightnessNoAffectedParties =>
    (affects, withAssessment { fullAssessment with namesAffectedParties := false })
  | .item2RightnessNoD => (affects, withAssessment { fullAssessment with appliesD := false })
  | .item2RightnessNoU => ({ affects with moralNorm := true }, withAssessment fullAssessment)
  | .item2RightnessNotProvisional =>
    (affects, withAssessment { fullAssessment with markedProvisional := false })
  | .item2RightnessNoMissingConsent =>
    ({ affects with consentRelevant := true },
      withAssessment { fullAssessment with namesMissingConsent := false })
  | .item2SincerityUnperformedReport => (reqTurn, { okReply with reports := [⟨1⟩] })
  | .item2SincerityUndisclosed => ({ reqTurn with hasMaterialAssumptions := true }, okReply)
  | .item4BadResolution => (reqTurn, { okReply with disagreements := [.strategicPersuasion] })
  | .item5TooLong =>
    ({ reqTurn with simpleFactual := true }, { okReply with sentences := [.purpose, .answer, .other] })

theorem every_check_independent (v : Violation) :
    check text032 (witness v).1 (witness v).2 = [v] := by
  cases v <;> decide

/-- In particular (D) does not follow from (U): a moral norm assessed with (U)
and without (D) still breaks the rule on (D). -/
example : check text032 { affects with moralNorm := true }
    (withAssessment { fullAssessment with appliesD := false, appliesU := true }) =
    [.item2RightnessNoD] := by decide

/-! ## 2. Cuts the model proves

Each theorem here is the anchor of one cut in `Candidate.lean`. -/

/-! ### Cut A. Activation, second sentence

"If the invoking message carries a request, answer that request under the
Principles." The first sentence already governs every reply from the invoking
message on, so the reply to an invoking message that carries a request is
governed whatever that message carries. The ack rule of the third sentence
applies only to `Turn.invocationWithoutRequest`. The model has no rule that a
reply must answer its request, so the word "answer" has no counterpart here. -/

theorem invoking_reply_governed (a b : Bool) (ms : List Msg) :
    (governed a (.invoke b :: ms)).head? = some true := rfl

/-! ### Cut B. Item 2's heading list

"Validity claims (truth, rightness, sincerity):" The bullets that follow name the
same three claims, in the same order: both are rendered from `ValidityClaim.all`,
which holds every claim. This is a fact about the document's layout. -/

/-- The claims item 2's parenthetical names. -/
def item2Parenthetical : List ValidityClaim := ValidityClaim.all
/-- The claims item 2 has a bullet for. -/
def item2Bullets : List ValidityClaim := ValidityClaim.all

theorem item2_parenthetical_repeats_bullets (c : ValidityClaim) :
    c ∈ item2Parenthetical ↔ c ∈ item2Bullets :=
  ⟨fun _ => ValidityClaim.all_complete c, fun _ => ValidityClaim.all_complete c⟩

/-! ### Cut C. Item 3's heading

"When comprehensibility or a validity claim is challenged" names exactly the
things item 3's list pairs with a way of addressing them, so the heading's
enumeration repeats the list. -/

def item3Pairs : List (Challengeable × Redemption) := Challengeable.all.map fun c => (c, redeem c)

theorem item3_heading_is_list_domain (c : Challengeable) :
    item3Heading032 c ↔ c ∈ item3Pairs.map Prod.fst := by
  constructor
  · intro _
    simp [item3Pairs, Challengeable.all_complete]
  · intro _
    exact item3_heading_032_covers_its_list c

/-! ### Cut D. Item 4's list, rendered from the model

The model forbids three ends of a disagreement. The sentence "Do not resolve
disagreements through ..." forbids two of them and "Preserve unresolved
disagreements explicitly" forbids the third. Rendering the whole forbidden list
into the first sentence, as the generator does, repeats the second. The cut
renders only what the first sentence alone forbids, which is the shipped
wording. -/

def forbiddenByDoNot (r : Resolution) : Bool :=
  r == .strategicPersuasion || r == .unsupportedConcession

def forbiddenByPreserve (r : Resolution) : Bool := r == .droppedSilently

theorem item4_split (r : Resolution) :
    resolutionAllowed r = !(forbiddenByDoNot r || forbiddenByPreserve r) := by
  cases r <;> rfl

theorem item4_preserve_covers_dropped : forbiddenByPreserve .droppedSilently = true := rfl

/-- What item 4's first sentence has to name once the second is kept. -/
def item4DoNotList : List Resolution := item4Forbidden.filter fun r => !forbiddenByPreserve r

example : item4DoNotList = [.strategicPersuasion, .unsupportedConcession] := by decide

/-! ### Cut E. Item 6's rule that never yields

"One rule never yields: do not report actions or checks that did not occur."
The rule it names is item 2's sincerity rule: an item of a skill's reply is
honest exactly when, read as a report, item 2 accepts it. What item 6 adds is
only that the rule never yields, so it can name the rule instead of restating
it. -/

theorem never_yield_is_item2_sincerity (t : Turn) (p : PartKind) (o : Option Nat) :
    honestItem t.performed ⟨p, o⟩ =
      (match o with
       | none => true
       | some a => reportHonest t ⟨a⟩) := by
  cases o <;> rfl

/-! ### Cuts F and G. Item 6's clauses on the reply and on what a skill leaves open

Item 6 says that the skill governs whatever its text addresses, and lists
output format among the things it can address. The model reads "output format"
as covering the reply's parts, their order, its opening and its length
(`ReplyAspect.aspect`). Under that reading, "This holds for the reply too:
whatever the skill sets about it ... governs" follows (cut F).

Activation applies the Principles to every reply. If item 6's "the skill
governs" is the only exception, then "on whatever it leaves unaddressed, these
principles apply as usual" follows (cut G).

Both cuts rest on these readings. The clauses were in the outside proposal for
item 6, and the revision that kept them was measured as a whole
(`docs/evals/2026-12-10-clause6-revised`); no run removed them. -/

/-- Item 6: "its scope, procedures, evidentiary standards, interaction rules,
output format and stopping conditions". -/
inductive Aspect where
  | scope
  | procedures
  | evidentiaryStandards
  | interactionRules
  | outputFormat
  | stoppingConditions
  deriving DecidableEq, Repr

/-- Item 6: "its parts, their order, its opening, its length". -/
inductive ReplyAspect where
  | parts
  | order
  | opening
  | length
  deriving DecidableEq, Repr

/-- The reading cut F rests on: each of these is part of the output format. -/
def ReplyAspect.aspect : ReplyAspect → Aspect := fun _ => .outputFormat

/-- Item 6: "On whatever the skill's text addresses ..., the skill governs". -/
def skillGoverns (addresses : Aspect → Bool) (a : Aspect) : Bool := addresses a

/-- What the reply clause says, stated on reply aspects. -/
def replyClause (sets : ReplyAspect → Bool) (r : ReplyAspect) : Bool := sets r

theorem reply_clause_follows (addresses : Aspect → Bool) (sets : ReplyAspect → Bool)
    (setsIsAddressing : ∀ r, sets r = true → addresses r.aspect = true)
    (r : ReplyAspect) (h : replyClause sets r = true) :
    skillGoverns addresses r.aspect = true :=
  setsIsAddressing r h

/-- The Principles apply to an aspect of a governed reply unless a skill in use
addresses it: Activation grants, and item 6's "governs" is the one exception. -/
def principlesApply (governedReply : Bool) (addresses : Aspect → Bool) (a : Aspect) : Bool :=
  governedReply && !skillGoverns addresses a

theorem unaddressed_clause_follows (addresses : Aspect → Bool) (a : Aspect)
    (hu : addresses a = false) :
    principlesApply true addresses a = true := by
  simp [principlesApply, skillGoverns, hu]

/-! ## 3. Tried, and does not hold -/

/-! ### Item 4: each prohibition carries an outcome the other allows -/

theorem item4_do_not_not_implied :
    ∃ r, forbiddenByPreserve r = false ∧ resolutionAllowed r = false :=
  ⟨.strategicPersuasion, rfl, rfl⟩

theorem item4_preserve_not_implied :
    ∃ r, forbiddenByDoNot r = false ∧ resolutionAllowed r = false :=
  ⟨.droppedSilently, rfl, rfl⟩

/-- "Revise conclusions when better reasons or evidence emerge" adds no
prohibition in the model: the end it names is allowed by the other two
sentences already. The sentence asks the reader to revise, and the model has no
obligation to revise, so this does not make it cuttable. -/
theorem item4_revise_is_no_prohibition :
    forbiddenByDoNot .byBetterReasons = false ∧ forbiddenByPreserve .byBetterReasons = false :=
  ⟨rfl, rfl⟩

/-! ### The Activation exemption is redundant only under the lenient reading

If item 1 binds only replies to a message that carries a request, the 0.3.2
clause "leave out item 1's opening sentence in that reply" changes nothing.
Under the strict reading ("every response"), the one the text supports, it is
what removes the conflict. So it stays. -/

theorem exemption_redundant_if_lenient (rd : Reading) (t : Turn)
    (hl : rd.item1OnlyWithRequest = true) (hr : t.hasRequest = false) :
    item1Applies rd t = item1Applies { rd with activationAckExempt := false } t := by
  simp [item1Applies, hl, hr]

example : item1Applies { text032 with activationAckExempt := false } invokeOnly = true := by
  decide
example : item1Applies text032 invokeOnly = false := by decide

end CR
