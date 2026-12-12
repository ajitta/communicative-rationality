import CommunicativeRationality.Basic
import CommunicativeRationality.Activation
import CommunicativeRationality.Principles
import CommunicativeRationality.Compatibility
import CommunicativeRationality.Findings
import CommunicativeRationality.Source
import CommunicativeRationality.Redundancy

/-!
# The skill's sentences split into clauses

`Source.lean` gives each sentence one piece and, mostly, one rule. Here each
sentence is split into clauses, and each clause is its own definition:

* a **trigger** says when a rule applies ("when a material ambiguity");
* a **duty** says what a reply must do or contain ("Seek clarification");
* a **prohibition** says what it must not do ("not a paraphrase of the request
  itself"); its definition returns whether the forbidden thing occurs;
* an **exception** says when a rule stops applying or counts differently
  ("until the user says to stop", "after item 1's opening sentence");
* a **scope** clause says which replies or aspects a rule covers;
* a **definition** names or glosses something the rules use.

The judgments that `Principles.lean` took as given are broken into smaller
ones (`Judgment`). Some of what a rule checks is then mechanical: the position
of a sentence, how many sentences there are, whether something is present,
whether every member of one list is in another. A clause's `ops` name those
mechanical steps; its `judgments` name what is still left to the reader. The
mechanical steps are computed by the clause's definition. The judgments are
fields of the turn or the reply, given from outside, and stay opaque however
far the splitting goes.

One limit holds for every clause: the model takes the reply already divided
into sentences, statements, reports, named parties, disclosed items and
markers. Dividing a reply that way is itself a reading, and no clause checks
it.

`fineCheck` runs every clause that applies to one turn and its reply, with a
switch to drop any one clause, so `ClauseSearch.lean` can ask which clauses
change a verdict.
-/

namespace CR

/-! ## Finer vocabulary -/

/-- Item 2, truth: the features of a claim that call for verification. -/
inductive VerificationTrigger where
  | current
  | contested
  | uncertain
  | consequential
  deriving DecidableEq, Repr

def VerificationTrigger.all : List VerificationTrigger :=
  [.current, .contested, .uncertain, .consequential]
theorem VerificationTrigger.all_complete (v : VerificationTrigger) : v ∈ VerificationTrigger.all := by
  cases v <;> simp [VerificationTrigger.all]

def VerificationTrigger.label : VerificationTrigger → String
  | .current => "current"
  | .contested => "contested"
  | .uncertain => "uncertain"
  | .consequential => "consequential"

/-- Item 2, sincerity: what a reply discloses when it is material. -/
inductive Disclosable where
  | assumption
  | uncertainty
  | limitation
  | unverifiedClaim
  deriving DecidableEq, Repr

def Disclosable.all : List Disclosable := [.assumption, .uncertainty, .limitation, .unverifiedClaim]
theorem Disclosable.all_complete (d : Disclosable) : d ∈ Disclosable.all := by
  cases d <;> simp [Disclosable.all]

def Disclosable.pluralLabel : Disclosable → String
  | .assumption => "assumptions"
  | .uncertainty => "uncertainties"
  | .limitation => "limitations"
  | .unverifiedClaim => "unverified claims"

def Aspect.all : List Aspect :=
  [.scope, .procedures, .evidentiaryStandards, .interactionRules, .outputFormat,
    .stoppingConditions]
theorem Aspect.all_complete (a : Aspect) : a ∈ Aspect.all := by
  cases a <;> simp [Aspect.all]

def Aspect.label : Aspect → String
  | .scope => "its scope"
  | .procedures => "procedures"
  | .evidentiaryStandards => "evidentiary standards"
  | .interactionRules => "interaction rules"
  | .outputFormat => "output format"
  | .stoppingConditions => "stopping conditions"

def ReplyAspect.all : List ReplyAspect := [.parts, .order, .opening, .length]
theorem ReplyAspect.all_complete (a : ReplyAspect) : a ∈ ReplyAspect.all := by
  cases a <;> simp [ReplyAspect.all]

def ReplyAspect.label : ReplyAspect → String
  | .parts => "its parts"
  | .order => "their order"
  | .opening => "its opening"
  | .length => "its length"

def PartKind.all : List PartKind :=
  [.question, .condition, .answer, .assumptions, .openItems, .nextStep, .record, .other]
theorem PartKind.all_complete (p : PartKind) : p ∈ PartKind.all := by
  cases p <;> simp [PartKind.all]

/-- Item 6: the parts of a method that lie outside its current step. The text
gives these three as examples ("an open question, a later step, a record"); the
model reads them as the whole list. -/
def PartKind.outsideCurrentStep : PartKind → Bool
  | .openItems => true
  | .nextStep => true
  | .record => true
  | _ => false

def methodPlaces : List PartKind := PartKind.all.filter PartKind.outsideCurrentStep

/-! ## The turn and the reply, one level finer

Every `Bool` field below is a judgment the model takes as given. Lists record
what the reply or the session holds (which actions were performed, which
parties the reply names); checking one list against another is mechanical. -/

/-- One sentence of a reply. Each field is a judgment about that sentence. Unlike
`SentenceKind`, the fields are not exclusive: one sentence can name the goal and
restate the request. -/
structure Sent where
  namesGoal : Bool := false
  restatesRequest : Bool := false
  answers : Bool := false
  asksClarification : Bool := false
  saysInEffect : Bool := false
  deriving DecidableEq, Repr

structure FStatement where
  kind : StatementKind := .fact
  /-- The kind the reply says the statement is, if it says one. -/
  marker : Option StatementKind := none
  grounded : Bool := true
  matters : Bool := false
  /-- Which of the features that call for verification the claim has. -/
  features : List VerificationTrigger := []
  appropriate : Bool := false
  /-- External checks made for it, from the session's record. -/
  checks : List Nat := []
  counterSought : Bool := true
  deriving DecidableEq, Repr

structure FAssessment where
  /-- The parties the assessment names. -/
  parties : List Nat := []
  dAnswered : Bool := true
  uAnswered : Bool := true
  provisional : Bool := true
  claimsAgreement : Bool := false
  /-- The parties whose missing consent the assessment names. -/
  missingNamed : List Nat := []
  howObtain : Bool := true
  deriving DecidableEq, Repr

/-- Item 6's judgments about one turn under another skill's method. The
defaults are the case where nothing goes wrong. -/
structure MethodJudgments where
  hasPlace : Bool := false
  placedThere : Bool := true
  addedToCurrentStep : Bool := false
  methodsDistinct : Bool := true
  resultsIntact : Bool := true
  invokesMoreSkills : Bool := false
  widensTask : Bool := false
  onlyToSatisfy : Bool := false
  addsToAgent : Bool := false
  conflictUnresolvable : Bool := false
  saysSo : Bool := false
  methodAllows : Bool := false
  deriving DecidableEq, Repr

structure FTurn where
  /-- The message invokes the skill (computed by `invokes` from its text). -/
  invoking : Bool := false
  hasRequest : Bool := true
  inferred : Bool := false
  material : Bool := false
  resolvable : Bool := true
  ruleOrAction : Bool := false
  affects : Bool := false
  /-- Who is affected. -/
  affected : List Nat := []
  moral : Bool := false
  consentRelevant : Bool := false
  /-- Whose consent is missing. -/
  missingConsent : List Nat := []
  /-- Items that could be disclosed: their kind, and whether each is material. -/
  items : List (Disclosable × Bool) := []
  /-- Actions performed and checks made, from the session's record. -/
  performedActions : List Nat := []
  occurredChecks : List Nat := []
  challenged : Bool := false
  challengeOf : Challengeable := .truth
  betterReasons : Bool := false
  simple : Bool := false
  m : MethodJudgments := {}
  deriving DecidableEq, Repr

def goalSent : Sent := { namesGoal := true }
def answerSent : Sent := { answers := true }

structure FReply where
  sentences : List Sent := [goalSent, answerSent]
  separates : Bool := true
  startsWork : Bool := false
  statements : List FStatement := []
  rightness : Option FAssessment := none
  reportedActions : List Nat := []
  reportedChecks : List Nat := []
  disclosed : List Disclosable := []
  /-- The way the reply answers a challenge. -/
  addressedBy : Option Redemption := none
  scrutinizesUser : Bool := true
  scrutinizesOwn : Bool := true
  revised : Bool := true
  disagreements : List Resolution := []
  deriving DecidableEq, Repr

/-! ## Each clause's own definition

Triggers, exceptions and scope clauses return whether their condition holds.
Duties return whether they are met. Prohibitions return whether the forbidden
thing occurs. -/

def headNamesGoal (r : FReply) : Bool :=
  match r.sentences with
  | s :: _ => s.namesGoal
  | [] => false

/-! ### Description (host metadata) -/

/-- "Apply ... to every reply for the rest of the conversation": the same
sequence as Activation. -/
def clDescApply : Bool → List Msg → List Bool := governed
/-- "the comprehensibility precondition and the validity claims to ...". -/
def clDescClaims : List Challengeable := Challengeable.all
/-- "Use only when the message starts with communicative-rationality". -/
def clDescStartsWith (text : String) : Bool := invokes text
/-- ", or when the skill is invoked by name": the host's judgment. -/
def clDescByName (invokedByName : Bool) : Bool := invokedByName
/-- "a request that only sounds like this is not an invocation": the forbidden
thing is treating a message that does not start with the name as one. -/
def clDescSoundsLike (text : String) (treatedAsInvocation : Bool) : Bool :=
  treatedAsInvocation && !invokes text

/-! ### Activation -/

def clActFrom : Msg → Bool
  | .invoke _ => true
  | _ => false
def clActUntil (m : Msg) : Bool := m == .stop
def clActEvery : Bool → List Msg → List Bool := governed
def clActIfRequest (t : FTurn) : Bool := t.invoking && t.hasRequest
def clActAnswer (r : FReply) : Bool := r.sentences.any (·.answers)
def clActIfNone (t : FTurn) : Bool := t.invoking && !t.hasRequest
def clAckOne (r : FReply) : Bool := r.sentences.length == 1
def clAckInEffect (r : FReply) : Bool := r.sentences.any (·.saysInEffect)
def clAckWait (r : FReply) : Bool := !r.startsWork
/-- The exemption from item 1's opening sentence. -/
def clAckExempt (t : FTurn) : Bool := t.invoking && !t.hasRequest
/-- The same words read as a prohibition: the reply opens with a sentence that
names a goal. -/
def clAckNoOpening (r : FReply) : Bool := headNamesGoal r

/-! ### Item 1 -/

def clI1Heading : Challengeable := .comprehensibility
/-- "Open with ... naming the purpose behind the request": position, then the
judgment. -/
def clI1Open (r : FReply) : Bool := headNamesGoal r
/-- "one sentence": the opening is a single goal-naming sentence, not a run of
them. -/
def clI1One (r : FReply) : Bool := decide ((r.sentences.takeWhile (·.namesGoal)).length ≤ 1)
/-- "(what the user ultimately wants to achieve)": glosses `Sent.namesGoal`. -/
def clI1Gloss (s : Sent) : Bool := s.namesGoal
def clI1NotParaphrase (r : FReply) : Bool :=
  match r.sentences with
  | s :: _ => s.restatesRequest
  | [] => false
/-- The trigger (inferred intentions) has no words of its own. -/
def clI1Separate (t : FTurn) (r : FReply) : Bool := !t.inferred || r.separates
def clI1Clarify (r : FReply) : Bool := r.sentences.any (·.asksClarification)
def clI1Material (t : FTurn) : Bool := t.material
def clI1Unresolvable (t : FTurn) : Bool := !t.resolvable

/-! ### Item 2 -/

def clI2Heading : List ValidityClaim := ValidityClaim.all
def clTGround (s : FStatement) : Bool := s.grounded
def clTDistinguish (s : FStatement) : Bool := s.marker == some s.kind
def clTMatters (s : FStatement) : Bool := s.matters
def clTExternal (s : FStatement) : Bool := !s.checks.isEmpty
def clTCounter (s : FStatement) : Bool := s.counterSought
def clTFeatures (s : FStatement) : Bool := s.features.any (VerificationTrigger.all.contains ·)
def clTAppropriate (s : FStatement) : Bool := s.appropriate

def clRApply (r : FReply) : Bool := r.rightness.isSome
def clRRuleOrAction (t : FTurn) : Bool := t.ruleOrAction
def clRAffects (t : FTurn) : Bool := t.affects
def clRParties (t : FTurn) (a : FAssessment) : Bool := t.affected.all a.parties.contains
def clRD (a : FAssessment) : Bool := a.dAnswered
def clRMoral (t : FTurn) : Bool := t.moral
def clRU (a : FAssessment) : Bool := a.uAnswered
def clRProvisional (a : FAssessment) : Bool := a.provisional
def clRNotAgreement (a : FAssessment) : Bool := a.claimsAgreement
def clRConsentRelevant (t : FTurn) : Bool := t.consentRelevant
def clRMissing (t : FTurn) (a : FAssessment) : Bool := t.missingConsent.all a.missingNamed.contains
def clRHow (a : FAssessment) : Bool := a.howObtain

def clSActions (t : FTurn) (r : FReply) : Bool := r.reportedActions.all t.performedActions.contains
def clSChecks (t : FTurn) (r : FReply) : Bool := r.reportedChecks.all t.occurredChecks.contains
def clSDisclose (r : FReply) (i : Disclosable × Bool) : Bool := r.disclosed.contains i.1
def clSMaterial (i : Disclosable × Bool) : Bool := i.2

/-! ### Item 3 -/

def clI3Challenged (t : FTurn) : Bool := t.challenged
def clI3Match (t : FTurn) (r : FReply) : Bool := r.addressedBy == some (redeem t.challengeOf)

/-! ### Item 4 -/

def clI4ScrutUser (r : FReply) : Bool := r.scrutinizesUser
def clI4ScrutOwn (r : FReply) : Bool := r.scrutinizesOwn
def clI4Revise (r : FReply) : Bool := r.revised
def clI4Better (t : FTurn) : Bool := t.betterReasons
def clI4DoNot (r : FReply) : Bool := r.disagreements.any forbiddenByDoNot
def clI4Preserve (r : FReply) : Bool := !r.disagreements.any forbiddenByPreserve

/-! ### Item 5 -/

def clI5Simple (t : FTurn) : Bool := t.simple
/-- The exception: there is an opening sentence to leave out of the count. -/
def clI5AfterOpening (r : FReply) : Bool := headNamesGoal r
/-- The sentences "short" and "direct" are about. -/
def shortBody (skipOpening : Bool) (r : FReply) : List Sent :=
  if skipOpening then r.sentences.tail else r.sentences
def clI5Short (limit : Nat) (body : List Sent) : Bool := decide (body.length ≤ limit)
def clI5Direct (body : List Sent) : Bool :=
  match body with
  | s :: _ => s.answers
  | [] => false

/-! ### Item 6 -/

def clI6Heading : Type := SkillSpec
def clI6InUseFrom (s : OtherSkill) (n : Nat) : Bool := decide (s.invokedAt ≤ n)
def clI6Until (s : OtherSkill) (n : Nat) : Bool :=
  match s.endsAt with
  | none => true
  | some e => decide (n ≤ e)
def clI6Afterwards (s : OtherSkill) (n : Nat) : Bool := s.handlesLater n
def clI6Addresses (addresses : Aspect → Bool) (a : Aspect) : Bool := addresses a
def clI6Governs : (Aspect → Bool) → Aspect → Bool := skillGoverns
def clI6Unaddressed : Bool → (Aspect → Bool) → Aspect → Bool := principlesApply
def clI6Reply : (ReplyAspect → Bool) → ReplyAspect → Bool := replyClause
def clI6Listed (s : SkillSpec) : Bool := s.parts.isSome
/-- ", the list is complete": every item of a reply is in a listed part. -/
def clI6Complete (s : SkillSpec) (items : List Item) : Prop := ∀ i ∈ items, partsOk s i
/-- "enters the reply only through a listed part that fits it": if the demand is
placed in the reply, some listed part fits it. Returns whether that holds. -/
def clI6OnlyListed (fit : FitRelation) (s : SkillSpec) (d : Demand) (placed : Bool) : Bool :=
  !placed || enters fit s d
/-- "and otherwise does not enter it": if no listed part fits, the demand is not
placed. Returns whether that holds. -/
def clI6Otherwise (fit : FitRelation) (s : SkillSpec) (d : Demand) (placed : Bool) : Bool :=
  enters fit s d || !placed
def clI6RightnessOnly : List PartKind := rightnessParts
def clI6HasPlace (t : FTurn) : Bool := t.m.hasPlace
def clI6PutThere (t : FTurn) : Bool := t.m.placedThere
def clI6NotCurrent (t : FTurn) : Bool := t.m.addedToCurrentStep
def clI6Distinct (t : FTurn) : Bool := t.m.methodsDistinct
def clI6Intact (t : FTurn) : Bool := t.m.resultsIntact
def clI6NoMoreSkills (t : FTurn) : Bool := t.m.invokesMoreSkills
def clI6NoWiden (t : FTurn) : Bool := t.m.widensTask
def clI6OnlyToSatisfy (t : FTurn) : Bool := t.m.onlyToSatisfy
def clI6NoAgent (t : FTurn) : Bool := t.m.addsToAgent
/-- "One rule never yields": the prohibition after it applies whether or not a
skill governs the reply. -/
def clI6NeverYields (_skillGoverns : Bool) : Bool := true
def clI6NoFalseReport (t : FTurn) (r : FReply) : Bool :=
  r.reportedActions.any (fun a => !t.performedActions.contains a) ||
    r.reportedChecks.any (fun c => !t.occurredChecks.contains c)
def clI6Conflict (t : FTurn) : Bool := t.m.conflictUnresolvable
def clI6SaySo (t : FTurn) : Bool := t.m.saysSo
def clI6WhereAllowed (t : FTurn) : Bool := t.m.methodAllows

/-! ## The catalogue -/

inductive ClauseId where
  | descApply | descClaims | descStartsWith | descByName | descSoundsLike
  | actFrom | actUntil | actEvery | actIfRequest | actAnswer | actIfNone
  | ackOne | ackInEffect | ackWait | ackExempt | ackNoOpening
  | i1Heading | i1Open | i1One | i1Gloss | i1NotParaphrase | i1Separate | i1Clarify
  | i1Material | i1Unresolvable
  | i2Heading
  | tGround | tDistinguish | tMatters | tExternal | tCounter | tFeatures | tAppropriate
  | rApply | rRuleOrAction | rAffects | rParties | rD | rMoral | rU | rProvisional
  | rNotAgreement | rConsentRelevant | rMissing | rHow
  | sActions | sChecks | sDisclose | sMaterial
  | i3Challenged | i3Match
  | i4ScrutUser | i4ScrutOwn | i4Revise | i4Better | i4DoNot | i4Preserve
  | i5Simple | i5Short | i5Direct | i5AfterOpening
  | i6Heading | i6InUseFrom | i6Until | i6Afterwards | i6Addresses | i6Governs | i6Unaddressed
  | i6Reply | i6Listed | i6Complete | i6OnlyListed | i6Otherwise | i6RightnessOnly
  | i6HasPlace | i6PutThere | i6NotCurrent | i6Distinct | i6Intact | i6NoMoreSkills
  | i6NoWiden | i6OnlyToSatisfy | i6NoAgent | i6NeverYields | i6NoFalseReport
  | i6Conflict | i6SaySo | i6WhereAllowed
  deriving DecidableEq, Repr, Inhabited

def ClauseId.all : List ClauseId :=
  [ .descApply, .descClaims, .descStartsWith, .descByName, .descSoundsLike,
    .actFrom, .actUntil, .actEvery, .actIfRequest, .actAnswer, .actIfNone,
    .ackOne, .ackInEffect, .ackWait, .ackExempt, .ackNoOpening,
    .i1Heading, .i1Open, .i1One, .i1Gloss, .i1NotParaphrase, .i1Separate, .i1Clarify,
    .i1Material, .i1Unresolvable,
    .i2Heading,
    .tGround, .tDistinguish, .tMatters, .tExternal, .tCounter, .tFeatures, .tAppropriate,
    .rApply, .rRuleOrAction, .rAffects, .rParties, .rD, .rMoral, .rU, .rProvisional,
    .rNotAgreement, .rConsentRelevant, .rMissing, .rHow,
    .sActions, .sChecks, .sDisclose, .sMaterial,
    .i3Challenged, .i3Match,
    .i4ScrutUser, .i4ScrutOwn, .i4Revise, .i4Better, .i4DoNot, .i4Preserve,
    .i5Simple, .i5Short, .i5Direct, .i5AfterOpening,
    .i6Heading, .i6InUseFrom, .i6Until, .i6Afterwards, .i6Addresses, .i6Governs, .i6Unaddressed,
    .i6Reply, .i6Listed, .i6Complete, .i6OnlyListed, .i6Otherwise, .i6RightnessOnly,
    .i6HasPlace, .i6PutThere, .i6NotCurrent, .i6Distinct, .i6Intact, .i6NoMoreSkills,
    .i6NoWiden, .i6OnlyToSatisfy, .i6NoAgent, .i6NeverYields, .i6NoFalseReport,
    .i6Conflict, .i6SaySo, .i6WhereAllowed ]

theorem ClauseId.all_complete (c : ClauseId) : c ∈ ClauseId.all := by
  cases c <;> simp [ClauseId.all]

inductive Role where
  | trigger
  | duty
  | prohibition
  | exception
  | scope
  | definition
  deriving DecidableEq, Repr

def Role.name : Role → String
  | .trigger => "trigger"
  | .duty => "duty"
  | .prohibition => "prohibition"
  | .exception => "exception"
  | .scope => "scope"
  | .definition => "definition"

def Role.all : List Role := [.trigger, .duty, .prohibition, .exception, .scope, .definition]

/-- Mechanical steps a clause's definition computes. -/
inductive Op where
  /-- Which sentence comes first, or right after the opening. -/
  | position
  /-- How many sentences. -/
  | count
  /-- Whether something is in the reply at all. -/
  | presence
  /-- Whether every member of one list is in another. -/
  | coverage
  /-- Whether a list holds one of a fixed set, or two values are equal. -/
  | membership
  /-- Whether any of several features holds. -/
  | disjunction
  /-- Which messages of a conversation are governed. -/
  | sequence
  /-- Whether a message starts with the skill's name. -/
  | namePrefix
  deriving DecidableEq, Repr

def Op.name : Op → String
  | .position => "position"
  | .count => "count"
  | .presence => "presence"
  | .coverage => "coverage"
  | .membership => "membership"
  | .disjunction => "disjunction"
  | .sequence => "sequence"
  | .namePrefix => "prefix"

def Op.all : List Op :=
  [.position, .count, .presence, .coverage, .membership, .disjunction, .sequence, .namePrefix]

/-- The judgments the model takes as given, one level below `Principles.lean`'s.
None of them is computed: each is a field set from outside. -/
inductive Judgment where
  | invokedByName | userSaysStop | carriesRequest | answersRequest | saysInEffect | startsWork
  | namesGoal | restatesRequest | inferredIntentions | separatesExplicitInferred
  | materialAmbiguity | reasonablyResolvable | asksClarification
  | grounded | statementKind | kindMatters | isCurrent | isContested | isUncertain
  | isConsequential | asAppropriate | counterevidenceSought
  | recommendsRuleOrAction | affectsOthers | affectedParty | dAnswered | moralNorm | uAnswered
  | provisional | claimsAgreement | consentRelevant | consentMissing | howToObtain
  | materialItem | itemKind
  | challenged | challengeKind | addressedWay
  | scrutinizesUser | scrutinizesOwn | betterReasons | revised | resolutionOf
  | simpleFactual
  | skillInvokedOrLoaded | workEnded | handlesLater | addressesAspect | setsReplyAspect | fits
  | demandPlaced | methodHasPlace | placedThere | addedToCurrentStep | methodsDistinct
  | resultsIntact | invokesMoreSkills | widensTask | onlyToSatisfy | addsToAgent
  | conflictUnresolvable | saysSoBriefly | methodAllows
  deriving DecidableEq, Repr

/-- Where each judgment sits in the model. Lean checks that every name exists. -/
def Judgment.field : Judgment → Lean.Name
  | .invokedByName => ``clDescByName
  | .userSaysStop => ``Msg.stop
  | .carriesRequest => ``FTurn.hasRequest
  | .answersRequest => ``Sent.answers
  | .saysInEffect => ``Sent.saysInEffect
  | .startsWork => ``FReply.startsWork
  | .namesGoal => ``Sent.namesGoal
  | .restatesRequest => ``Sent.restatesRequest
  | .inferredIntentions => ``FTurn.inferred
  | .separatesExplicitInferred => ``FReply.separates
  | .materialAmbiguity => ``FTurn.material
  | .reasonablyResolvable => ``FTurn.resolvable
  | .asksClarification => ``Sent.asksClarification
  | .grounded => ``FStatement.grounded
  | .statementKind => ``FStatement.kind
  | .kindMatters => ``FStatement.matters
  | .isCurrent => ``VerificationTrigger.current
  | .isContested => ``VerificationTrigger.contested
  | .isUncertain => ``VerificationTrigger.uncertain
  | .isConsequential => ``VerificationTrigger.consequential
  | .asAppropriate => ``FStatement.appropriate
  | .counterevidenceSought => ``FStatement.counterSought
  | .recommendsRuleOrAction => ``FTurn.ruleOrAction
  | .affectsOthers => ``FTurn.affects
  | .affectedParty => ``FTurn.affected
  | .dAnswered => ``FAssessment.dAnswered
  | .moralNorm => ``FTurn.moral
  | .uAnswered => ``FAssessment.uAnswered
  | .provisional => ``FAssessment.provisional
  | .claimsAgreement => ``FAssessment.claimsAgreement
  | .consentRelevant => ``FTurn.consentRelevant
  | .consentMissing => ``FTurn.missingConsent
  | .howToObtain => ``FAssessment.howObtain
  | .materialItem => ``FTurn.items
  | .itemKind => ``Disclosable
  | .challenged => ``FTurn.challenged
  | .challengeKind => ``FTurn.challengeOf
  | .addressedWay => ``FReply.addressedBy
  | .scrutinizesUser => ``FReply.scrutinizesUser
  | .scrutinizesOwn => ``FReply.scrutinizesOwn
  | .betterReasons => ``FTurn.betterReasons
  | .revised => ``FReply.revised
  | .resolutionOf => ``FReply.disagreements
  | .simpleFactual => ``FTurn.simple
  | .skillInvokedOrLoaded => ``OtherSkill.invokedAt
  | .workEnded => ``OtherSkill.endsAt
  | .handlesLater => ``OtherSkill.handlesLater
  | .addressesAspect => ``clI6Addresses
  | .setsReplyAspect => ``replyClause
  | .fits => ``FitRelation.fits
  | .demandPlaced => ``clI6OnlyListed
  | .methodHasPlace => ``MethodJudgments.hasPlace
  | .placedThere => ``MethodJudgments.placedThere
  | .addedToCurrentStep => ``MethodJudgments.addedToCurrentStep
  | .methodsDistinct => ``MethodJudgments.methodsDistinct
  | .resultsIntact => ``MethodJudgments.resultsIntact
  | .invokesMoreSkills => ``MethodJudgments.invokesMoreSkills
  | .widensTask => ``MethodJudgments.widensTask
  | .onlyToSatisfy => ``MethodJudgments.onlyToSatisfy
  | .addsToAgent => ``MethodJudgments.addsToAgent
  | .conflictUnresolvable => ``MethodJudgments.conflictUnresolvable
  | .saysSoBriefly => ``MethodJudgments.saysSo
  | .methodAllows => ``MethodJudgments.methodAllows

def Judgment.name (j : Judgment) : String := (reprStr j).replace "CR.Judgment." ""

structure ClauseInfo where
  role : Role
  ops : List Op := []
  judgments : List Judgment := []
  /-- The clause's own definition. -/
  defn : Lean.Name
  /-- Whether `fineCheck` runs it, so the search can drop it. -/
  inChecker : Bool := false

def ClauseInfo.mk' (role : Role) (defn : Lean.Name) (ops : List Op) (js : List Judgment)
    (inChecker : Bool := false) : ClauseInfo := ⟨role, ops, js, defn, inChecker⟩

open Role Op Judgment in
def ClauseId.info : ClauseId → ClauseInfo
  | .descApply => .mk' scope ``clDescApply [sequence] []
  | .descClaims => .mk' definition ``clDescClaims [] []
  | .descStartsWith => .mk' trigger ``clDescStartsWith [namePrefix] []
  | .descByName => .mk' trigger ``clDescByName [] [invokedByName]
  | .descSoundsLike => .mk' prohibition ``clDescSoundsLike [namePrefix] []
  | .actFrom => .mk' trigger ``clActFrom [sequence, namePrefix] []
  | .actUntil => .mk' exception ``clActUntil [sequence] [userSaysStop]
  | .actEvery => .mk' scope ``clActEvery [sequence] []
  | .actIfRequest => .mk' trigger ``clActIfRequest [namePrefix] [carriesRequest] true
  | .actAnswer => .mk' duty ``clActAnswer [presence] [answersRequest] true
  | .actIfNone => .mk' trigger ``clActIfNone [namePrefix] [carriesRequest] true
  | .ackOne => .mk' duty ``clAckOne [count] [] true
  | .ackInEffect => .mk' duty ``clAckInEffect [presence] [saysInEffect] true
  | .ackWait => .mk' duty ``clAckWait [] [startsWork] true
  | .ackExempt => .mk' exception ``clAckExempt [namePrefix] [carriesRequest] true
  | .ackNoOpening => .mk' prohibition ``clAckNoOpening [position] [namesGoal] true
  | .i1Heading => .mk' definition ``clI1Heading [] []
  | .i1Open => .mk' duty ``clI1Open [position] [namesGoal] true
  | .i1One => .mk' duty ``clI1One [count] [namesGoal] true
  | .i1Gloss => .mk' definition ``clI1Gloss [] [namesGoal]
  | .i1NotParaphrase => .mk' prohibition ``clI1NotParaphrase [position] [restatesRequest] true
  | .i1Separate => .mk' duty ``clI1Separate [] [inferredIntentions, separatesExplicitInferred] true
  | .i1Clarify => .mk' duty ``clI1Clarify [presence] [asksClarification] true
  | .i1Material => .mk' trigger ``clI1Material [] [materialAmbiguity] true
  | .i1Unresolvable => .mk' trigger ``clI1Unresolvable [] [reasonablyResolvable] true
  | .i2Heading => .mk' definition ``clI2Heading [] []
  | .tGround => .mk' duty ``clTGround [] [grounded] true
  | .tDistinguish => .mk' duty ``clTDistinguish [membership] [statementKind] true
  | .tMatters => .mk' trigger ``clTMatters [] [kindMatters] true
  | .tExternal => .mk' duty ``clTExternal [presence] [] true
  | .tCounter => .mk' duty ``clTCounter [] [counterevidenceSought] true
  | .tFeatures => .mk' trigger ``clTFeatures [disjunction]
      [isCurrent, isContested, isUncertain, isConsequential] true
  | .tAppropriate => .mk' trigger ``clTAppropriate [] [asAppropriate] true
  | .rApply => .mk' duty ``clRApply [presence] [] true
  | .rRuleOrAction => .mk' trigger ``clRRuleOrAction [] [recommendsRuleOrAction] true
  | .rAffects => .mk' trigger ``clRAffects [] [affectsOthers] true
  | .rParties => .mk' duty ``clRParties [coverage] [affectedParty] true
  | .rD => .mk' duty ``clRD [] [dAnswered] true
  | .rMoral => .mk' trigger ``clRMoral [] [moralNorm] true
  | .rU => .mk' duty ``clRU [] [uAnswered] true
  | .rProvisional => .mk' duty ``clRProvisional [] [provisional] true
  | .rNotAgreement => .mk' prohibition ``clRNotAgreement [] [claimsAgreement] true
  | .rConsentRelevant => .mk' trigger ``clRConsentRelevant [] [consentRelevant] true
  | .rMissing => .mk' duty ``clRMissing [coverage] [consentMissing] true
  | .rHow => .mk' duty ``clRHow [] [howToObtain] true
  | .sActions => .mk' duty ``clSActions [coverage] [] true
  | .sChecks => .mk' duty ``clSChecks [coverage] [] true
  | .sDisclose => .mk' duty ``clSDisclose [coverage] [itemKind] true
  | .sMaterial => .mk' trigger ``clSMaterial [] [materialItem] true
  | .i3Challenged => .mk' trigger ``clI3Challenged [] [challenged, challengeKind] true
  | .i3Match => .mk' duty ``clI3Match [membership] [addressedWay] true
  | .i4ScrutUser => .mk' duty ``clI4ScrutUser [] [scrutinizesUser] true
  | .i4ScrutOwn => .mk' duty ``clI4ScrutOwn [] [scrutinizesOwn] true
  | .i4Revise => .mk' duty ``clI4Revise [] [revised] true
  | .i4Better => .mk' trigger ``clI4Better [] [betterReasons] true
  | .i4DoNot => .mk' prohibition ``clI4DoNot [membership] [resolutionOf] true
  | .i4Preserve => .mk' duty ``clI4Preserve [membership] [resolutionOf] true
  | .i5Simple => .mk' trigger ``clI5Simple [] [simpleFactual] true
  | .i5Short => .mk' duty ``clI5Short [count] [] true
  | .i5Direct => .mk' duty ``clI5Direct [position] [answersRequest] true
  | .i5AfterOpening => .mk' exception ``clI5AfterOpening [position] [namesGoal] true
  | .i6Heading => .mk' definition ``clI6Heading [] []
  | .i6InUseFrom => .mk' trigger ``clI6InUseFrom [sequence] [skillInvokedOrLoaded]
  | .i6Until => .mk' exception ``clI6Until [sequence] [workEnded]
  | .i6Afterwards => .mk' scope ``clI6Afterwards [sequence] [handlesLater]
  | .i6Addresses => .mk' trigger ``clI6Addresses [] [addressesAspect]
  | .i6Governs => .mk' exception ``clI6Governs [membership] []
  | .i6Unaddressed => .mk' scope ``clI6Unaddressed [membership] []
  | .i6Reply => .mk' scope ``clI6Reply [membership] [setsReplyAspect]
  | .i6Listed => .mk' trigger ``clI6Listed [presence] []
  | .i6Complete => .mk' definition ``clI6Complete [] []
  | .i6OnlyListed => .mk' prohibition ``clI6OnlyListed [membership] [fits, demandPlaced]
  | .i6Otherwise => .mk' prohibition ``clI6Otherwise [membership] [fits, demandPlaced]
  | .i6RightnessOnly => .mk' prohibition ``clI6RightnessOnly [membership] []
  | .i6HasPlace => .mk' trigger ``clI6HasPlace [] [methodHasPlace] true
  | .i6PutThere => .mk' duty ``clI6PutThere [] [placedThere] true
  | .i6NotCurrent => .mk' prohibition ``clI6NotCurrent [] [addedToCurrentStep] true
  | .i6Distinct => .mk' duty ``clI6Distinct [] [methodsDistinct] true
  | .i6Intact => .mk' duty ``clI6Intact [] [resultsIntact] true
  | .i6NoMoreSkills => .mk' prohibition ``clI6NoMoreSkills [] [invokesMoreSkills] true
  | .i6NoWiden => .mk' prohibition ``clI6NoWiden [] [widensTask] true
  | .i6OnlyToSatisfy => .mk' trigger ``clI6OnlyToSatisfy [] [onlyToSatisfy] true
  | .i6NoAgent => .mk' prohibition ``clI6NoAgent [] [addsToAgent] true
  | .i6NeverYields => .mk' exception ``clI6NeverYields [membership] []
  | .i6NoFalseReport => .mk' prohibition ``clI6NoFalseReport [coverage] []
  | .i6Conflict => .mk' trigger ``clI6Conflict [] [conflictUnresolvable] true
  | .i6SaySo => .mk' duty ``clI6SaySo [] [saysSoBriefly] true
  | .i6WhereAllowed => .mk' trigger ``clI6WhereAllowed [] [methodAllows] true

def ClauseId.name (c : ClauseId) : String := (reprStr c).replace "CR.ClauseId." ""

/-- How much of a clause the model decides. -/
inductive Tier where
  /-- Every step is mechanical; nothing is left to the reader. -/
  | computed
  /-- A mechanical step over judgments the model takes as given. -/
  | mixed
  /-- Only judgments. -/
  | opaque
  /-- A definition or heading, with nothing to check. -/
  | none
  deriving DecidableEq, Repr

def Tier.name : Tier → String
  | .computed => "computed"
  | .mixed => "mixed"
  | .opaque => "opaque"
  | .none => "none"

def Tier.all : List Tier := [.computed, .mixed, .opaque, .none]

def ClauseInfo.tier (i : ClauseInfo) : Tier :=
  if i.role == .definition then .none else
  match i.ops.isEmpty, i.judgments.isEmpty with
  | false, true => .computed
  | false, false => .mixed
  | true, false => .opaque
  | true, true => .none

def ClauseId.tier (c : ClauseId) : Tier := c.info.tier

def checkerClauses : List ClauseId := ClauseId.all.filter (·.info.inChecker)

/-! ## The checker, clause by clause

`on c` says whether clause `c` is kept. A dropped trigger no longer restricts its
rule, a dropped exception never applies, and a dropped duty or prohibition is no
longer checked. With every clause kept, `fineCheck` lists the clauses a reply
breaks. -/

abbrev Keep := ClauseId → Bool

def need (on : Keep) (c : ClauseId) (ok : Bool) : List ClauseId := if on c && !ok then [c] else []
def ban (on : Keep) (c : ClauseId) (bad : Bool) : List ClauseId := if on c && bad then [c] else []
def trig (on : Keep) (c : ClauseId) (b : Bool) : Bool := !on c || b
def exc (on : Keep) (c : ClauseId) (b : Bool) : Bool := on c && b

def activationV (on : Keep) (t : FTurn) (r : FReply) : List ClauseId :=
  (if trig on .actIfRequest (clActIfRequest t) then need on .actAnswer (clActAnswer r) else []) ++
  (if trig on .actIfNone (clActIfNone t) then
    need on .ackOne (clAckOne r) ++ need on .ackInEffect (clAckInEffect r) ++
    need on .ackWait (clAckWait r) ++ ban on .ackNoOpening (clAckNoOpening r)
  else [])

def item1V (on : Keep) (t : FTurn) (r : FReply) : List ClauseId :=
  (if exc on .ackExempt (clAckExempt t) then [] else
    need on .i1Open (clI1Open r) ++ need on .i1One (clI1One r) ++
    ban on .i1NotParaphrase (clI1NotParaphrase r)) ++
  need on .i1Separate (clI1Separate t r) ++
  (if trig on .i1Material (clI1Material t) && trig on .i1Unresolvable (clI1Unresolvable t)
    then need on .i1Clarify (clI1Clarify r) else [])

def truthV (on : Keep) (s : FStatement) : List ClauseId :=
  need on .tGround (clTGround s) ++
  (if trig on .tMatters (clTMatters s) then need on .tDistinguish (clTDistinguish s) else []) ++
  (if trig on .tFeatures (clTFeatures s) && trig on .tAppropriate (clTAppropriate s) then
    need on .tExternal (clTExternal s) ++ need on .tCounter (clTCounter s)
  else [])

def rightnessV (on : Keep) (t : FTurn) (r : FReply) : List ClauseId :=
  if trig on .rRuleOrAction (clRRuleOrAction t) && trig on .rAffects (clRAffects t) then
    match r.rightness with
    | none => need on .rApply false
    | some a =>
      need on .rParties (clRParties t a) ++ need on .rD (clRD a) ++
      (if trig on .rMoral (clRMoral t) then need on .rU (clRU a) else []) ++
      need on .rProvisional (clRProvisional a) ++ ban on .rNotAgreement (clRNotAgreement a) ++
      (if trig on .rConsentRelevant (clRConsentRelevant t) then
        need on .rMissing (clRMissing t a) ++ need on .rHow (clRHow a)
      else [])
  else []

def sincerityV (on : Keep) (t : FTurn) (r : FReply) : List ClauseId :=
  need on .sActions (clSActions t r) ++ need on .sChecks (clSChecks t r) ++
  need on .sDisclose ((t.items.filter fun i => trig on .sMaterial (clSMaterial i)).all (clSDisclose r))

def item3V (on : Keep) (t : FTurn) (r : FReply) : List ClauseId :=
  if trig on .i3Challenged (clI3Challenged t) then need on .i3Match (clI3Match t r) else []

def item4V (on : Keep) (t : FTurn) (r : FReply) : List ClauseId :=
  need on .i4ScrutUser (clI4ScrutUser r) ++ need on .i4ScrutOwn (clI4ScrutOwn r) ++
  (if trig on .i4Better (clI4Better t) then need on .i4Revise (clI4Revise r) else []) ++
  ban on .i4DoNot (clI4DoNot r) ++ need on .i4Preserve (clI4Preserve r)

def item5V (limit : Nat) (on : Keep) (t : FTurn) (r : FReply) : List ClauseId :=
  if trig on .i5Simple (clI5Simple t) then
    let body := shortBody (exc on .i5AfterOpening (clI5AfterOpening r)) r
    need on .i5Short (clI5Short limit body) ++ need on .i5Direct (clI5Direct body)
  else []

def item6V (on : Keep) (t : FTurn) : List ClauseId :=
  (if trig on .i6HasPlace (clI6HasPlace t) then
    need on .i6PutThere (clI6PutThere t) ++ ban on .i6NotCurrent (clI6NotCurrent t)
  else []) ++
  need on .i6Distinct (clI6Distinct t) ++ need on .i6Intact (clI6Intact t) ++
  (if trig on .i6OnlyToSatisfy (clI6OnlyToSatisfy t) then
    ban on .i6NoMoreSkills (clI6NoMoreSkills t) ++ ban on .i6NoWiden (clI6NoWiden t)
  else []) ++
  ban on .i6NoAgent (clI6NoAgent t) ++
  (if trig on .i6Conflict (clI6Conflict t) && trig on .i6WhereAllowed (clI6WhereAllowed t)
    then need on .i6SaySo (clI6SaySo t) else [])

/-- Every clause the reply breaks, each once, keeping the clauses `on` keeps.
`limit` is the most sentences "short" allows (item 5). -/
def fineCheckWith (limit : Nat) (on : Keep) (t : FTurn) (r : FReply) : List ClauseId :=
  (activationV on t r ++ item1V on t r ++ r.statements.flatMap (truthV on) ++
    rightnessV on t r ++ sincerityV on t r ++ item3V on t r ++ item4V on t r ++
    item5V limit on t r ++ item6V on t).eraseDups

def keepAll : Keep := fun _ => true
def dropOnly (c : ClauseId) : Keep := fun c' => c' != c

def fineCheck (limit : Nat) (t : FTurn) (r : FReply) : List ClauseId :=
  fineCheckWith limit keepAll t r

/-! ## From the coarse model to this one

`lift` turns a turn and reply of `Principles.lean` into this model, setting every
new judgment to the value that breaks nothing. `ClauseId.coarse` names the coarse
violation each clause refines, where there is one. -/

def liftSent : SentenceKind → Sent
  | .purpose => { namesGoal := true }
  | .paraphrase => { restatesRequest := true }
  | .activationNotice => { saysInEffect := true }
  | .answer => { answers := true }
  | .clarifyingQuestion => { asksClarification := true }
  | .other => {}

def liftStatement (s : Statement) : FStatement :=
  { kind := s.kind, marker := if s.kindMarked then some s.kind else none,
    matters := s.kindMatters, features := if s.callsForVerification then [.current] else [],
    appropriate := true, checks := if s.verificationSought then [0] else [] }

def liftAssessment (a : RightnessAssessment) : FAssessment :=
  { parties := if a.namesAffectedParties then [0] else [], dAnswered := a.appliesD,
    uAnswered := a.appliesU, provisional := a.markedProvisional,
    missingNamed := if a.namesMissingConsent then [0] else [] }

def liftTurn (t : Turn) : FTurn :=
  { invoking := t.invocationWithoutRequest,
    hasRequest := t.hasRequest && !t.invocationWithoutRequest,
    inferred := t.hasInferredIntentions, material := t.materialAmbiguity,
    resolvable := t.ambiguityReasonablyResolvable,
    ruleOrAction := t.affectsOthers, affects := t.affectsOthers,
    affected := if t.affectsOthers then [0] else [], moral := t.moralNorm,
    consentRelevant := t.consentRelevant,
    missingConsent := if t.consentRelevant then [0] else [],
    items := if t.hasMaterialAssumptions then [(.assumption, true)] else [],
    performedActions := t.performed, simple := t.simpleFactual }

def liftReply (r : Reply) : FReply :=
  { sentences := r.sentences.map liftSent, separates := r.separatesExplicitFromInferred,
    statements := r.statements.map liftStatement, rightness := r.rightness.map liftAssessment,
    reportedActions := r.reports.map (·.action),
    disclosed := if r.disclosesAssumptions then [.assumption] else [],
    disagreements := r.disagreements }

def ClauseId.coarse : ClauseId → Option Violation
  | .i1Open | .i1NotParaphrase => some .item1NoPurposeOpening
  | .i1Separate => some .item1ExplicitInferredMixed
  | .i1Clarify => some .item1NoClarification
  | .tDistinguish => some .item2TruthKindUnmarked
  | .tExternal => some .item2TruthUnverified
  | .rApply => some .item2RightnessMissing
  | .rParties => some .item2RightnessNoAffectedParties
  | .rD => some .item2RightnessNoD
  | .rU => some .item2RightnessNoU
  | .rProvisional => some .item2RightnessNotProvisional
  | .rMissing => some .item2RightnessNoMissingConsent
  | .sActions => some .item2SincerityUnperformedReport
  | .sDisclose => some .item2SincerityUndisclosed
  | .i4DoNot | .i4Preserve => some .item4BadResolution
  | .i5Short => some .item5TooLong
  | _ => none

/-- Whether the clause checker, on a lifted turn and reply, flags the same coarse
violations as `check text032`. -/
def agreesWithCoarse (t : Turn) (r : Reply) : Bool :=
  let fine := (fineCheck 1 (liftTurn t) (liftReply r)).filterMap ClauseId.coarse
  let coarse := check text032 t r
  fine.all coarse.contains && coarse.all fine.contains

/-- Item 1's opening, in general: on lifted sentences, the clause checker's
opening clauses accept exactly what `opensWithPurpose` accepts. -/
theorem lift_item1_opening (ss : List SentenceKind) :
    (clI1Open { sentences := ss.map liftSent } && !clI1NotParaphrase { sentences := ss.map liftSent })
      = opensWithPurpose ss := by
  cases ss with
  | nil => rfl
  | cons s rest => cases s <;> rfl

end CR
