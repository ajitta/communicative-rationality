import CommunicativeRationality.Clauses
import CommunicativeRationality.ClauseSearch
import CommunicativeRationality.ClauseDoc
import CommunicativeRationality.Readable

/-!
# The clause model rendered from structure

`Readable.lean` gives every clause a hand-written sentence and checks only the
bookkeeping: that each clause has one. Whether a sentence keeps its clause's
condition, polarity and scope is left to the reader, and grouping clauses under
a shared condition made some scope unclear ("Otherwise it does not enter the
reply").

Here a clause is not a sentence but a set of fields, and sentences come from a
few fixed patterns over those fields:

* a clause's **form** (`Form`) is an imperative (verb and object), a clause
  with a subject, a verb and the rest, a question, or a phrase that another
  clause takes in a slot;
* the **words that carry modality** are not in any hand-written text. They are
  keywords (`Kw`) placed by the patterns: "do not" for a prohibition stated as
  an imperative, "not" or "cannot" when a form is negated, "only" for a
  restriction, "if" and "and" for the conditions of a group, "except when",
  "until", "after", "instead of" and "never" for exceptions;
* the **conditions** are not in the sentences either. A group (`Group`) lists
  the trigger clauses that guard its clauses, and the pattern says them once,
  as "If A and B:" before a list or "If A, ..." before one clause. A group may
  hold one nested group with further conditions;
* **no word refers outside its sentence**: no "it", "they", "this", "that"
  as a demonstrative, "otherwise", "so", "then" and the like. A later sentence
  names the thing again.

What stays hand-written is the leaves: the subjects, verbs, objects and
phrases inside the forms, and the reasons and unmodelled sentences. `lake exe
gen` compares each clause's leaves with the shipped words of that clause and
lists every clause whose content words differ in `generated/CHECK.md`, the
table for a person to read.

What the kernel checks (`decide`, no `native_decide`):

* `patterned_states_each_clause_once`: every clause is rendered exactly once,
  in a sentence, a lead, a heading or a slot;
* `patterned_modality_matches_role`: for every clause, the keywords it owns
  match the role the catalogue of `Clauses.lean` gives it: a prohibition owns
  exactly one negation (or one "only" if it is a restriction), a duty none, a
  trigger one condition word, an exception one exception word, and nothing
  else owns those words;
* `grouping_matches_checker`, `exceptions_match_checker`: for every duty and
  prohibition the checker runs, the conditions the text puts it under are
  exactly the triggers that guard it in `fineCheckWith`, and the exceptions
  likewise. This is tested by switching each trigger off at the clause's
  witness and seeing whether the verdict on the clause changes;
* `patterned_reasons_placed`, `patterned_keeps_each_unmodelled_once`.

`lake exe tests` checks what the kernel cannot read cheaply, the strings: no
leaf of a clause contains a modality word, and no rendered sentence contains a
referring word from `anaphora`.

None of this shows that a leaf means its clause. That is what the table is for.
-/

namespace CR

/-! ## Keywords -/

inductive KwKind where
  | negation
  | restriction
  | exception
  | condition
  | connective
  | reason
  deriving DecidableEq, Repr

inductive Kw where
  | if_
  | when_
  | where_
  | andIf
  | from_
  | not_
  | cannot
  | doNot
  | only
  | exceptWhen
  | exceptIn
  | after_
  | insteadOf
  | until_
  | never
  | and_
  | or_
  | reason
  deriving DecidableEq, Repr

def Kw.text : Kw → String
  | .if_ => "if"
  | .when_ => "when"
  | .where_ => "where"
  | .andIf => "and"
  | .from_ => "from"
  | .not_ => "not"
  | .cannot => "cannot"
  | .doNot => "do not"
  | .only => "only"
  | .exceptWhen => "except when"
  | .exceptIn => "except in"
  | .after_ => "after"
  | .insteadOf => "instead of"
  | .until_ => "until"
  | .never => "never"
  | .and_ => "and"
  | .or_ => "or"
  | .reason => "Reason:"

def Kw.kind : Kw → KwKind
  | .if_ | .when_ | .where_ | .andIf | .from_ => .condition
  | .not_ | .cannot | .doNot => .negation
  | .only => .restriction
  | .exceptWhen | .exceptIn | .after_ | .insteadOf | .until_ | .never => .exception
  | .and_ | .or_ => .connective
  | .reason => .reason

/-! ## Tokens and forms -/

inductive Tok where
  /-- A keyword, placed by a pattern or a form. -/
  | kw (k : Kw)
  /-- A fixed word of a pattern ("does" in "does not", "is", "can"). -/
  | glue (s : String)
  /-- Hand-written words. -/
  | leaf (s : String)
  /-- Words computed from a list in the model. -/
  | model (s : String)
  /-- Punctuation, attached to the word before it. -/
  | punct (s : String)
  /-- Another clause's form, rendered here. -/
  | slot (c : ClauseId)
  deriving Repr

inductive Verb where
  /-- Third person and base form: "carries" / "carry". -/
  | plain (third base : String)
  | be
  /-- "can {rest}" / "cannot {rest}". -/
  | can (rest : String)
  deriving Repr

inductive Form where
  /-- An imperative. A duty renders "{verb} [only] {obj}", a prohibition
  "do not {verb} {obj}". -/
  | act (verb : String) (obj : List Tok) (restrict : Bool := false)
  /-- "{subj} {verb} {rest}", negated by the pattern when `neg`. -/
  | clause (subj : List Tok) (v : Verb) (rest : List Tok) (neg : Bool := false)
  /-- "({label}) {body}?" and, optionally, a further sentence. -/
  | question (label : String) (body : List Tok) (more : List Tok := [])
  /-- Words another clause takes in a slot. -/
  | phrase (toks : List Tok)
  /-- A heading's words. -/
  | title (toks : List Tok)
  deriving Repr

def w (s : String) : Tok := .leaf s
def md (s : String) : Tok := .model s
def kw (k : Kw) : Tok := .kw k
def pu (s : String) : Tok := .punct s
def sl (c : ClauseId) : Tok := .slot c

def Verb.toks : Verb → Bool → List Tok
  | .plain t _, false => [.leaf t]
  | .plain _ b, true => [.glue "does", .kw .not_, .leaf b]
  | .be, false => [.glue "is"]
  | .be, true => [.glue "is", .kw .not_]
  | .can r, false => [.glue "can", .leaf r]
  | .can r, true => [.kw .cannot, .leaf r]

/-! ## The fields of each clause -/

/-- The labels of `Aspect` and `ReplyAspect` without "its", so that no word
refers back. -/
def Aspect.bare : Aspect → String
  | .scope => "scope"
  | .procedures => "procedures"
  | .evidentiaryStandards => "evidentiary standards"
  | .interactionRules => "interaction rules"
  | .outputFormat => "output format"
  | .stoppingConditions => "stopping conditions"

def ReplyAspect.bare : ReplyAspect → String
  | .parts => "parts"
  | .order => "order"
  | .opening => "opening"
  | .length => "length"

def spec : ClauseId → Form
  -- Description
  | .descApply => .act "apply"
      [w "Habermas's communicative rationality to every reply for the rest of the conversation"]
  | .descClaims => .clause [w "the skill"] (.plain "covers" "cover")
      [w "the comprehensibility precondition and the validity claims to",
        md (joinPlain "and" (ValidityClaim.all.map ValidityClaim.fullLabel))]
  | .descStartsWith => .clause [w "the message"] (.plain "starts" "start") [w "with", md skillName]
  | .descByName => .clause [w "the skill"] .be [w "invoked by name"]
  | .descSoundsLike => .clause [w "a request that merely sounds like the skill's subject"] .be
      [w "an invocation"] (neg := true)
  -- Activation
  | .actFrom => .phrase [w "the message that invokes the skill"]
  | .actUntil => .clause [w "the user"] (.plain "says" "say") [w "to stop"]
  | .actEvery => .act "apply" [w "the Principles to every reply in the conversation"]
  | .actIfRequest => .clause [w "the invoking message"] (.plain "carries" "carry") [w "a request"]
  | .actAnswer => .act "answer" [w "the request under the Principles"]
  | .actIfNone => .clause [w "the invoking message"] (.plain "carries" "carry") [w "a request"]
      (neg := true)
  | .ackOne => .act "reply" [w "in one sentence", sl .ackInEffect]
  | .ackInEffect => .phrase [w "that the Principles are in effect for the conversation"]
  | .ackWait => .act "wait" [w "for the request"]
  | .ackExempt => .clause [w "the reply to an invoking message that"] (.plain "carries" "carry")
      [w "a request"] (neg := true)
  | .ackNoOpening => .act "open" [w "the reply with item 1's opening sentence"]
  -- PItem 1
  | .i1Heading => .title [w "Comprehensibility (precondition)"]
  | .i1Open => .act "open"
      [w "with", sl .i1One, w "naming the purpose behind the request", pu ",", sl .i1NotParaphrase]
  | .i1One => .phrase [w "one sentence"]
  | .i1Gloss => .clause [w "the purpose"] .be [w "what the user ultimately wants to achieve"]
  | .i1NotParaphrase => .phrase [kw .not_, w "a paraphrase of the request itself"]
  | .i1Separate => .act "distinguish" [w "explicit requirements from inferred intentions"]
  | .i1Clarify => .act "seek" [w "clarification"]
  | .i1Material => .phrase [w "a material ambiguity"]
  | .i1Unresolvable => .clause [sl .i1Material] (.can "reasonably be resolved") [] (neg := true)
  -- PItem 2
  | .i2Heading => .title
      [w "Validity claims:", md (joinCommas (ValidityClaim.all.map ValidityClaim.label))]
  | .tGround => .act "ground" [w "claims in evidence and sound reasoning"]
  | .tMatters => .clause [w "the difference"] (.plain "matters" "matter") []
  | .tDistinguish => .act "distinguish"
      [md (joinOxford "and" (StatementKind.all.map StatementKind.pluralLabel))]
  | .tFeatures => .clause [w "a claim"] .be [md featuresText]
  | .tAppropriate => .phrase [w "as appropriate"]
  | .tExternal => .act "seek"
      [w "external verification", kw .and_, sl .tCounter, pu ",", sl .tAppropriate]
  | .tCounter => .phrase [w "counterevidence"]
  | .rRuleOrAction => .clause [w "you"] (.plain "recommend or carry out" "recommend or carry out")
      [w "a rule or action", sl .rAffects]
  | .rAffects => .phrase [w "that affects others"]
  | .rApply => .act "assess" [w "the normative rightness of the rule or action"]
  | .rParties => .act "identify" [w "the affected parties"]
  | .rD => .question "D"
      [w "Could all affected parties accept the norm through reasoned, non-coercive discourse"]
  | .rMoral => .clause [w "the norm"] .be [w "moral"]
  | .rU => .question "U"
      [w "Could all affected parties jointly and freely accept the foreseeable consequences and side effects of the norm's general observance for each person's interests and values, compared with known alternatives"]
  | .rProvisional => .act "treat"
      [w "the result as a provisional assessment", pu ",", sl .rNotAgreement]
  | .rNotAgreement => .phrase [kw .not_, w "an established intersubjective agreement"]
  | .rConsentRelevant => .clause [w "actual consent"] .be [w "relevant"]
  | .rMissing => .act "identify" [w "whose consent is missing", kw .and_, sl .rHow]
  | .rHow => .phrase [w "how the missing consent could be obtained"]
  | .sActions => .act "report" [w "actions actually performed"] (restrict := true)
  | .sChecks => .act "report" [w "checks that actually occurred"] (restrict := true)
  | .sMaterial => .phrase [w "material"]
  | .sDisclose => .act "disclose" [sl .sMaterial, md disclosablesText]
  -- PItem 3
  | .i3Challenged => .clause [md item3HeadingText] .be [w "challenged"]
  | .i3Match => .act "address" [w "the challenge in the matching way"]
  -- PItem 4
  | .i4ScrutUser => .act "subject"
      [w "both the user's", kw .and_, sl .i4ScrutOwn, w "to critical scrutiny"]
  | .i4ScrutOwn => .phrase [w "your own claims"]
  | .i4Better => .clause [w "better reasons or evidence"] (.plain "emerge" "emerge") []
  | .i4Revise => .act "revise" [w "conclusions"]
  | .i4DoNot => .act "resolve" [w "disagreements through", md item4DoNotText]
  | .i4Preserve => .act "preserve" [w "unresolved disagreements explicitly"]
  -- PItem 5
  | .i5Simple => .phrase [w "a simple factual question"]
  | .i5Short => .clause [sl .i5Simple] (.plain "gets" "get") [w "a short", pu ",", sl .i5Direct]
  | .i5Direct => .phrase [w "direct answer"]
  | .i5AfterOpening => .phrase [w "item 1's opening sentence"]
  -- PItem 6
  | .i6Heading => .title [w "Skill compatibility"]
  | .i6InUseFrom => .clause [w "a skill other than", md skillName] .be
      [w "in use", kw .from_, w "the point the other skill is invoked or loaded"]
  | .i6Until => .clause [w "the other skill"] (.plain "stays" "stay")
      [w "in use", kw .until_,
        w "the work the other skill defines is delivered or the user stops or sets aside the other skill"]
  | .i6Afterwards => .clause [w "the other skill"] .be
      [w "also in use for each later message from the user that the other skill's text says how to handle"]
  | .i6Addresses => .clause [w "the other skill's text"] (.plain "addresses" "address")
      [w "an aspect of the task"]
  | .i6Governs => .clause [w "the other skill"] (.plain "governs" "govern")
      [w "the aspect", kw .insteadOf, w "the Principles"]
  | .i6Unaddressed => .clause [w "the Principles"] (.plain "apply" "apply")
      [w "as usual to every aspect the other skill's text leaves unaddressed"]
  | .i6Reply => .clause [w "the other skill"] (.plain "governs" "govern")
      [w "whatever the other skill's text sets about the reply's",
        md (joinOxford "and" (ReplyAspect.all.map ReplyAspect.bare))]
  | .i6Listed => .clause [w "the other skill"] (.plain "lists" "list") [w "the parts of the reply"]
  | .i6Complete => .clause [w "the list"] .be [w "complete"]
  | .i6OnlyListed => .clause [w "a demand of the Principles"] (.plain "enters" "enter")
      [w "the reply", kw .only, w "through a listed part that fits the demand"]
  | .i6Otherwise => .clause [w "a demand that no listed part fits"] (.plain "enters" "enter")
      [w "the reply"] (neg := true)
  | .i6RightnessOnly => .clause [kw .only, md (joinPlain "or" (rightnessParts.map PartKind.label))]
      (.plain "fits" "fit") [w "item 2's normative rightness assessment"]
  | .i6HasPlace => .clause [w "the other skill's method"] (.plain "has" "have")
      [w "a place outside the current step for something the Principles call for"]
  | .i6PutThere => .act "put" [w "what the Principles call for in the place"]
  | .i6NotCurrent => .act "add" [w "what the Principles call for to the current step"]
  | .i6Distinct => .act "keep"
      [w "the methods of several skills distinct", kw .and_, sl .i6Intact]
  | .i6Intact => .phrase [w "the intermediate results intact"]
  | .i6OnlyToSatisfy => .clause [w "invoking more skills or widening the task"]
      (.plain "would serve" "serve") [kw .only, w "to satisfy the Principles"]
  | .i6NoMoreSkills => .act "invoke" [w "more skills"]
  | .i6NoWiden => .act "widen" [w "the task"]
  | .i6NoAgent => .act "add"
      [w "the Principles to the instructions of an agent that a skill's method starts"]
  | .i6NeverYields => .clause [w "one rule", kw .never] (.plain "yields" "yield") []
  | .i6NoFalseReport => .act "report" [w "actions or checks that did", kw .not_, w "occur"]
  | .i6Conflict => .clause [w "a conflict"]
      (.can "be resolved without compromising the requested method or the integrity of the result")
      [] (neg := true)
  | .i6WhereAllowed => .phrase [kw .where_, w "the method allows"]
  | .i6SaySo => .act "state" [w "the conflict briefly", sl .i6WhereAllowed]

/-- The tokens of a form, before slots are filled. The role decides the
imperative's polarity. -/
def Form.toks (role : Role) : Form → List Tok
  | .act v obj r =>
    if role == .prohibition then .kw .doNot :: .leaf v :: obj
    else .leaf v :: ((if r then [Tok.kw .only] else []) ++ obj)
  | .clause s v rest n => s ++ v.toks n ++ rest
  | .question l body more => [.glue s!"({l})"] ++ body ++ [.punct "?"] ++ more
  | .phrase ts => ts
  | .title ts => ts

def Form.neg : Form → Bool
  | .clause _ _ _ n => n
  | _ => false

def Form.isQuestion : Form → Bool
  | .question .. => true
  | _ => false

/-- Which forms a role may take. -/
def Form.fits (role : Role) : Form → Bool
  | .act .. => role == .duty || role == .prohibition || role == .scope
  | .question .. => role == .duty
  | .title .. => role == .definition
  | .phrase .. => true
  | .clause .. => true

/-- The slots a clause's form fills. -/
def slotsOf (c : ClauseId) : List ClauseId :=
  ((spec c).toks c.info.role).filterMap fun t => match t with
    | .slot c' => some c'
    | _ => none

def slotted : List ClauseId := ClauseId.all.flatMap slotsOf

/-! ## Who owns each token -/

inductive Src where
  | clause (c : ClauseId)
  | reason (r : ReasonId)
  | kept (u : UnmodelledId)
  /-- Words a sentence computed from the model needs around the model's list. -/
  | computed
  /-- Headings with no clause. -/
  | layout
  deriving DecidableEq, Repr

abbrev T := Src × Tok

/-- A clause's tokens with every slot filled. Slots nest at most twice. -/
def clauseT : Nat → ClauseId → List T
  | 0, _ => []
  | n + 1, c =>
    ((spec c).toks c.info.role).flatMap fun t => match t with
      | .slot c' => clauseT n c'
      | t => [(.clause c, t)]

def ct (c : ClauseId) : List T := clauseT 3 c

/-! ## The document -/

inductive PItem where
  | clause (c : ClauseId)
  /-- A clause, then a reason sentence. -/
  | withReason (c : ClauseId) (r : ReasonId) (body : List Tok)
  /-- A clause that is also a reason (`i6Complete`). -/
  | clauseReason (c : ClauseId) (r : ReasonId)
  /-- A reason for the clause stated just before. -/
  | reasonOnly (r : ReasonId) (body : List Tok)
  | kept (u : UnmodelledId) (body : List Tok)
  | computed (anchors : List Lean.Name) (body : List Tok)
  /-- "{body}, from {from} until {until}." -/
  | span (body fromC untilC : ClauseId)
  /-- "{verb} only when {c1}, or when {c2}." -/
  | onlyWhen (verb : String) (c1 c2 : ClauseId)
  /-- "{a}: {b}." -/
  | joined (a b : ClauseId)
  deriving Repr

structure Sub where
  conds : List ClauseId
  items : List PItem
  inline : Bool := false
  deriving Repr

inductive PGItem where
  | item (i : PItem)
  | sub (s : Sub)
  deriving Repr

structure Group where
  conds : List ClauseId := []
  excepts : List ClauseId := []
  after : List ClauseId := []
  items : List PGItem
  /-- One sentence ("If A, do B.") instead of a lead and a list. -/
  inline : Bool := false
  /-- A list computed from the model, after the sentence. -/
  computed : List (List Tok) := []
  anchors : List Lean.Name := []
  deriving Repr

inductive Block where
  | front (items : List PItem)
  | heading (hashes : String) (number : String) (title : List Tok) (owner : Src)
  | para (items : List PItem)
  | group (g : Group)
  deriving Repr

def gi (c : ClauseId) : PGItem := .item (.clause c)

def pDescription : Block :=
  .front
    [ .clause .descApply, .clause .descClaims, .onlyWhen "use" .descStartsWith .descByName,
      .clause .descSoundsLike ]

def pActivation : List Block :=
  [ .heading "##" "" [w "Activation"] .layout,
    .para
      [ .span .actEvery .actFrom .actUntil,
        .reasonOnly .everyResponse
          [w "the Principles were written and measured as an instruction that holds for every response, not for one reply"] ],
    .group { conds := [.actIfRequest], items := [gi .actAnswer], inline := true },
    .group
      { conds := [.actIfNone],
        items :=
          [ gi .ackOne, gi .ackWait,
            .item (.withReason .ackNoOpening .noRequestYet
              [w "there is no request yet whose purpose item 1's opening sentence could name"]) ] } ]

def pPreamble : List Block :=
  [ .heading "##" "" [w "Principles"] .layout,
    .para
      [ .kept .preambleFollow
          [w "Follow Habermas's communicative rationality as a guiding principle in every response."],
        .kept .preambleAim
          [ w "Aim for mutual understanding and rationally justifiable outcomes.",
            w "Do not aim for agreement at any cost, strategic persuasion, or mere task completion." ] ] ]

def pItem1 : List Block :=
  [ .heading "###" "1. " [] (.clause .i1Heading),
    .group { excepts := [.ackExempt], items := [gi .i1Open] },
    .para [.clause .i1Gloss, .clause .i1Separate],
    .group { conds := [.i1Material, .i1Unresolvable], items := [gi .i1Clarify], inline := true } ]

def pClaim : ValidityClaim → List Block
  | .truth =>
    [ .para [.clause .tGround],
      .group { conds := [.tMatters], items := [gi .tDistinguish], inline := true },
      .group { conds := [.tFeatures, .tAppropriate], items := [gi .tExternal], inline := true } ]
  | .rightness =>
    [ .group
        { conds := [.rRuleOrAction, .rAffects],
          items :=
            [ gi .rApply, gi .rParties, gi .rD,
              .sub { conds := [.rMoral], items := [.clause .rU] },
              gi .rProvisional,
              .sub { conds := [.rConsentRelevant], items := [.clause .rMissing], inline := true } ] } ]
  | .sincerity =>
    [ .para [.clause .sActions, .clause .sChecks],
      .group { conds := [.sMaterial], items := [gi .sDisclose], inline := true } ]

def pItem2 : List Block :=
  .heading "###" "2. " [] (.clause .i2Heading) ::
  (ValidityClaim.all.map fun c =>
    .heading "####" "" [md c.fullLabel.capitalize] .layout :: pClaim c).flatten

def pItem3 : List Block :=
  [ .heading "###" "3. " [w "Answering a challenge"] .layout,
    .group
      { conds := [.i3Challenged], items := [gi .i3Match], inline := true,
        computed := Challengeable.all.map fun c =>
          [md s!"{c.label.capitalize}: through {(redeem c).label}"],
        anchors := [``Challengeable.all, ``redeem] } ]

def pItem4 : List Block :=
  [ .heading "###" "4. " [w "Scrutiny and disagreement"] .layout,
    .para [.clause .i4ScrutUser],
    .group { conds := [.i4Better], items := [gi .i4Revise], inline := true },
    .para [.clause .i4DoNot, .clause .i4Preserve] ]

def pItem5 : List Block :=
  [ .heading "###" "5. " [w "Proportion"] .layout,
    .para
      [ .kept .adaptive [w "Apply the Principles adaptively, not as a rigid checklist."],
        .kept .scale
          [ w "Scale the depth of scrutiny to the task's complexity, uncertainty, and consequences.",
            w "Scale the reply's length to the task's complexity, uncertainty, and consequences." ] ],
    .group
      { conds := [.i5Simple], after := [.i5AfterOpening], items := [gi .i5Short], inline := true },
    .para
      [ .kept .prioritize
          [ w "Prioritize substantive results.",
            w "Make the justification of the results open to scrutiny." ] ] ]

def pItem6 : List Block :=
  [ .heading "###" "6. " [] (.clause .i6Heading),
    .para
      [ .kept .generalGuidance
          [w "The Principles are general guidance, not a substitute for another skill's method."] ],
    .para [.clause .i6InUseFrom, .clause .i6Until, .clause .i6Afterwards],
    .para
      [ .computed [``Aspect.all]
          -- The owner chose on 2026-12-12 to read this list as examples: the
          -- 0.3.0 sentence splits matters into addressed and unaddressed, so a
          -- closed list would leave a gap. No eval measured either reading.
          -- `Aspect` itself still has these six constructors.
          [ w "A task has aspects such as",
            md (joinOxford "and" (Aspect.all.map Aspect.bare)) ] ],
    .group
      { conds := [.i6Addresses], inline := true,
        items :=
          [ .item (.withReason .i6Governs .methodDefines
              [w "the other skill's method defines how the task is done"]) ] },
    .para [.clause .i6Unaddressed, .clause .i6Reply],
    .group
      { conds := [.i6Listed],
        items :=
          [ .item (.clauseReason .i6Complete .listComplete), gi .i6OnlyListed, gi .i6Otherwise,
            gi .i6RightnessOnly ] },
    .para
      [ .computed [``methodPlaces]
          -- An eval record calls these "the examples of a place in the method"
          -- (docs/evals/2026-12-10-v0.2.1-concise), so the sentence says "such as".
          [ w "A method can have places outside the current step, such as",
            md (joinOxford "or" (methodPlaces.map PartKind.label)) ] ],
    .group { conds := [.i6HasPlace], items := [gi .i6PutThere, gi .i6NotCurrent] },
    .para [.clause .i6Distinct],
    .group { conds := [.i6OnlyToSatisfy], items := [gi .i6NoMoreSkills, gi .i6NoWiden] },
    .para
      [ .withReason .i6NoAgent .governReplies [w "the Principles govern replies to the user"],
        .joined .i6NeverYields .i6NoFalseReport ],
    .group { conds := [.i6Conflict, .i6WhereAllowed], items := [gi .i6SaySo] } ]

def patternedDoc : List Block :=
  [ pDescription, .heading "#" "" [md skillTitle] .layout ] ++ pActivation ++ pPreamble ++
    pItem1 ++ pItem2 ++ pItem3 ++ pItem4 ++ pItem5 ++ pItem6

/-! ## Token streams

Each line of the text is a list of sentences, each a list of owned tokens. The
string rendering comes later; everything the theorems read is here. -/

def reasonBody (r : ReasonId) (body : List Tok) : List T :=
  ((Src.reason r, Tok.kw .reason) :: (body ++ [Tok.punct "."]).map fun t => (Src.reason r, t))

def endWith (c : ClauseId) (ts : List T) : List T :=
  if (spec c).isQuestion then ts else ts ++ [(.clause c, .punct ".")]

/-- The sentences of an item. -/
def PItem.sentences : PItem → List (List T)
  | .clause c => [endWith c (ct c)]
  | .withReason c r body => [endWith c (ct c), reasonBody r body]
  | .reasonOnly r body => [reasonBody r body]
  | .clauseReason c _ => [endWith c (ct c)]
  | .kept u ss => ss.map fun s => [(.kept u, s)]
  | .computed _ body => [body.map ((.computed, ·)) ++ [(.computed, .punct ".")]]
  | .span b f u =>
    [ ct b ++ [(.clause b, .punct ","), (.clause f, .kw .from_)] ++ ct f ++
        [(.clause u, .kw .until_)] ++ ct u ++ [(.clause b, .punct ".")] ]
  | .onlyWhen v c1 c2 =>
    [ [(.clause c1, .leaf v), (.clause c1, .kw .only), (.clause c1, .kw .when_)] ++ ct c1 ++
        [(.clause c2, .punct ","), (.clause c2, .kw .or_), (.clause c2, .kw .when_)] ++ ct c2 ++
        [(.clause c2, .punct ".")] ]
  | .joined a b => [ct a ++ [(.clause a, .punct ":")] ++ ct b ++ [(.clause b, .punct ".")]]

/-- The conditions a lead states: those not rendered inside another clause. -/
def condT (cs : List ClauseId) : List T :=
  match cs.filter (fun c => !slotted.contains c) with
  | [] => []
  | c :: rest =>
    ((.clause c, .kw .if_) :: ct c) ++ rest.flatMap fun c' => (.clause c', .kw .andIf) :: ct c'

/-- The exception word: "except in" before a clause that names a reply
(`ackExempt`: the exemption holds for that one reply, not the conversation),
"except when" otherwise. -/
def exceptKw : ClauseId → Kw
  | .ackExempt => .exceptIn
  | _ => .exceptWhen

def unlessT (us : List ClauseId) : List T :=
  us.flatMap fun u => (.clause u, .kw (exceptKw u)) :: ct u

def afterT (as : List ClauseId) : List T :=
  as.flatMap fun a => (.clause a, .kw .after_) :: ct a

/-- A line: its indent (0 for a paragraph, 1 and 2 for list levels) and its
sentences. -/
structure Line where
  indent : Nat
  sentences : List (List T)
  heading : Option String := none

def PItem.line (indent : Nat) (i : PItem) : Line := { indent, sentences := i.sentences }

/-- Drop the final full stop of a sentence, to continue it. -/
def dropStop (ts : List T) : List T :=
  match ts.getLast? with
  | some (_, .punct ".") => ts.dropLast
  | _ => ts

/-- "If A, {first sentence of the first item}" and the rest of that item's
sentences, as one line. -/
def inlineLine (indent : Nat) (lead : List T) (after : List T) (i : PItem) (colon : Bool) : Line :=
  match i.sentences with
  | [] => { indent, sentences := [] }
  | s :: rest =>
    let comma := if lead.isEmpty then [] else [(Src.layout, Tok.punct ",")]
    let stop := if colon then (Src.layout, Tok.punct ":") else (Src.layout, Tok.punct ".")
    { indent, sentences := (lead ++ comma ++ dropStop s ++ after ++ [stop]) :: rest }

def Sub.lines (s : Sub) : List Line :=
  if s.inline then
    match s.items with
    | i :: _ => [inlineLine 1 (condT s.conds) [] i false]
    | [] => []
  else
    { indent := 1, sentences := [condT s.conds ++ [(.layout, .punct ":")]] } ::
      s.items.map (PItem.line 2)

def Group.lines (g : Group) : List Line :=
  let lead := condT g.conds ++
    (if !(condT g.conds).isEmpty && !g.excepts.isEmpty then [(Src.layout, Tok.punct ",")] else []) ++
    unlessT g.excepts
  if g.inline then
    match g.items with
    | .item i :: _ =>
      inlineLine 0 lead (afterT g.after) i (!g.computed.isEmpty) ::
        g.computed.map fun ts =>
          ({ indent := 1, sentences := [ts.map (fun t => (Src.computed, t)) ++ [(Src.computed, Tok.punct ".")]] } : Line)
    | _ => []
  else
    { indent := 0, sentences := [lead ++ [(.layout, .punct ":")]] } ::
      g.items.flatMap fun gi => match gi with
        | .item i => [i.line 1]
        | .sub s => s.lines

def Block.lines : Block → List Line
  | .front is => [{ indent := 0, sentences := is.flatMap PItem.sentences, heading := some "front" }]
  | .heading h n title owner =>
    let ts := match owner with
      | .clause c => ct c
      | o => title.map ((o, ·))
    [{ indent := 0, sentences := [ts], heading := some s!"{h} {n}" }]
  | .para is => [{ indent := 0, sentences := is.flatMap PItem.sentences }]
  | .group g => g.lines

def patternedLines : List Line := patternedDoc.flatMap Block.lines

def docT : List T := patternedLines.flatMap fun l => l.sentences.flatten

/-! ## What the kernel checks -/

/-- Every clause, in the order it is rendered, counting each lead, heading,
sentence and slot. -/
def renderedClauses : List ClauseId :=
  (docT.filterMap fun (s, _) => match s with
    | .clause c => some c
    | _ => none).eraseDups

/-- A clause is rendered once if its tokens form one unbroken run, or one run in
its host's tokens; counted by occurrences of its first owned token's line
position, it is simpler to count where each clause is placed. -/
def placements : List ClauseId :=
  patternedDoc.flatMap fun b => match b with
    | .front is => is.flatMap itemClauses
    | .heading _ _ _ (.clause c) => [c] ++ slotClosure c
    | .heading .. => []
    | .para is => is.flatMap itemClauses
    | .group g =>
      shownConds g.conds ++ g.excepts.flatMap withSlots ++ g.after.flatMap withSlots ++
        g.items.flatMap fun gi => match gi with
          | .item i => itemClauses i
          | .sub s => shownConds s.conds ++ s.items.flatMap itemClauses
where
  slotClosure (c : ClauseId) : List ClauseId :=
    (slotsOf c).flatMap fun c' => c' :: slotsOf c'
  withSlots (c : ClauseId) : List ClauseId := c :: slotClosure c
  shownConds (cs : List ClauseId) : List ClauseId :=
    (cs.filter fun c => !slotted.contains c).flatMap withSlots
  itemClauses : PItem → List ClauseId
    | .clause c | .withReason c _ _ | .clauseReason c _ => withSlots c
    | .kept .. | .computed .. | .reasonOnly .. => []
    | .span a b c => withSlots a ++ withSlots b ++ withSlots c
    | .onlyWhen _ a b | .joined a b => withSlots a ++ withSlots b

theorem patterned_states_each_clause_once :
    ClauseId.all.all (fun c => placements.count c == 1) = true ∧
      placements.length = ClauseId.all.length := by decide +kernel

/-- Every slotted condition of a group is filled by a clause of that group, or by
another of its conditions, so it is said where the group says its conditions. -/
def slottedCondsHome (g : Group) : Bool :=
  (g.conds.filter slotted.contains).all fun c =>
    (g.conds.any fun d => (slotsOf d).contains c) ||
    g.items.any fun gi => match gi with
      | .item (.clause d) | .item (.withReason d _ _) => (slotsOf d).contains c
      | .sub s => s.items.any fun i => match i with
        | .clause d => (slotsOf d).contains c
        | _ => false
      | _ => false

def groups : List Group := patternedDoc.filterMap fun b => match b with
  | .group g => some g
  | _ => none

theorem patterned_slotted_conditions_at_home : groups.all slottedCondsHome = true := by decide +kernel

/-! ### Modality -/

/-- The clauses whose shipped words put "only" on them as a restriction. The
fourth clause with "only" in its shipped words, `descSoundsLike` ("a request
that only sounds like this"), uses it as an adverb of degree, rendered
"merely". `lake exe tests` checks this list against the shipped text. -/
def onlyClauses : List ClauseId :=
  [.descStartsWith, .sActions, .sChecks, .i6OnlyListed, .i6RightnessOnly, .i6OnlyToSatisfy]

/-- Triggers said as part of another clause's words, with no condition word:
"a material ambiguity", "that affects others", "as appropriate", "material",
"a simple factual question". -/
def attributiveTriggers : List ClauseId :=
  [.i1Material, .rAffects, .tAppropriate, .sMaterial, .i5Simple]

/-- Negations inside a clause's object, which its definition computes:
`clI6NoFalseReport` reports actions that are `!performed`. -/
def innerNegations : ClauseId → Nat
  | .i6NoFalseReport => 1
  | _ => 0

theorem noFalseReport_inner_negation (t : FTurn) (r : FReply) :
    clI6NoFalseReport t r =
      (r.reportedActions.any (fun a => !t.performedActions.contains a) ||
        r.reportedChecks.any (fun c => !t.occurredChecks.contains c)) := rfl

/-- The negated triggers and exception whose negation is in the model's
definition, not only in the words. -/
theorem actIfNone_negates_request (t : FTurn) :
    clActIfNone t = (t.invoking && !t.hasRequest) := rfl
theorem ackExempt_negates_request (t : FTurn) :
    clAckExempt t = (t.invoking && !t.hasRequest) := rfl
theorem i1Unresolvable_negates_resolvable (t : FTurn) :
    clI1Unresolvable t = !t.resolvable := rfl

def ownedKws (c : ClauseId) : List Kw :=
  docT.filterMap fun (s, t) => match s, t with
    | .clause c', .kw k => if c' == c then some k else none
    | _, _ => none

def countKind (k : KwKind) (ks : List Kw) : Nat := (ks.filter (·.kind == k)).length

def expectedNegation (c : ClauseId) : Nat :=
  (match c.info.role with
    | .prohibition => if onlyClauses.contains c then 0 else 1
    | .duty => 0
    | _ => if (spec c).neg then 1 else 0) + innerNegations c

def expectedRestriction (c : ClauseId) : Nat := if onlyClauses.contains c then 1 else 0
def expectedException (c : ClauseId) : Nat := if c.info.role == .exception then 1 else 0
def expectedCondition (c : ClauseId) : Nat :=
  if c.info.role == .trigger && !attributiveTriggers.contains c then 1 else 0

def modalityOk (c : ClauseId) : Bool :=
  let ks := ownedKws c
  countKind .negation ks == expectedNegation c &&
    countKind .restriction ks == expectedRestriction c &&
    countKind .exception ks == expectedException c &&
    countKind .condition ks == expectedCondition c &&
    (spec c).fits c.info.role &&
    -- a duty is never negated by its form
    !(c.info.role == .duty && (spec c).neg)

theorem patterned_modality_matches_role : ClauseId.all.all modalityOk = true := by decide +kernel

/-- Keywords are owned by clauses or reasons only: no lead, heading or computed
sentence carries a modality word of its own. -/
theorem patterned_no_unowned_modality :
    (docT.all fun (s, t) => match s, t with
      | .clause _, _ => true
      | .reason _, .kw k => k == .reason
      | _, .kw _ => false
      | _, _ => true) = true := by decide +kernel

/-! ### Scope: the conditions each clause is said under -/

/-- For every clause placed in a group, the group's conditions (with a nested
group's added) and exceptions. Slotted clauses take their host's. -/
def scopes : List (ClauseId × List ClauseId × List ClauseId) :=
  groups.flatMap fun g =>
    g.items.flatMap fun gi => match gi with
      | .item i => (itemBody i).map fun c => (c, g.conds, g.excepts ++ g.after)
      | .sub s =>
        (s.items.flatMap itemBody).map fun c => (c, g.conds ++ s.conds, g.excepts ++ g.after)
where
  itemBody : PItem → List ClauseId
    | .clause c | .withReason c _ _ | .clauseReason c _ => c :: placements.slotClosure c
    | _ => []

def pathConds (c : ClauseId) : List ClauseId :=
  match scopes.find? (·.1 == c) with
  | some (_, cs, _) => cs
  | none => []

def pathExceptions (c : ClauseId) : List ClauseId :=
  match scopes.find? (·.1 == c) with
  | some (_, _, es) => es
  | none => []

def checkerBody : List ClauseId :=
  checkerClauses.filter fun c => c.info.role == .duty || c.info.role == .prohibition

def checkerTriggers : List ClauseId := checkerClauses.filter (·.info.role == .trigger)

/-- Makes a trigger's condition false in a turn and reply. -/
def falsify : ClauseId → FTurn × FReply → FTurn × FReply
  | .actIfRequest, (t, r) => ({ t with invoking := false }, r)
  | .actIfNone, (t, r) => ({ t with hasRequest := true }, r)
  | .i1Material, (t, r) => ({ t with material := false }, r)
  | .i1Unresolvable, (t, r) => ({ t with resolvable := true }, r)
  | .tMatters, (t, r) => (t, { r with statements := r.statements.map fun s => { s with matters := false } })
  | .tFeatures, (t, r) => (t, { r with statements := r.statements.map fun s => { s with features := [] } })
  | .tAppropriate, (t, r) =>
    (t, { r with statements := r.statements.map fun s => { s with appropriate := false } })
  | .rRuleOrAction, (t, r) => ({ t with ruleOrAction := false }, r)
  | .rAffects, (t, r) => ({ t with affects := false }, r)
  | .rMoral, (t, r) => ({ t with moral := false }, r)
  | .rConsentRelevant, (t, r) => ({ t with consentRelevant := false }, r)
  | .sMaterial, (t, r) => ({ t with items := t.items.map fun i => (i.1, false) }, r)
  | .i3Challenged, (t, r) => ({ t with challenged := false }, r)
  | .i4Better, (t, r) => ({ t with betterReasons := false }, r)
  | .i5Simple, (t, r) => ({ t with simple := false }, r)
  | .i6HasPlace, (t, r) => ({ t with m := { t.m with hasPlace := false } }, r)
  | .i6OnlyToSatisfy, (t, r) => ({ t with m := { t.m with onlyToSatisfy := false } }, r)
  | .i6Conflict, (t, r) => ({ t with m := { t.m with conflictUnresolvable := false } }, r)
  | .i6WhereAllowed, (t, r) => ({ t with m := { t.m with methodAllows := false } }, r)
  | _, x => x

/-- Whether the verdict on `d` changes when the switch `c` is dropped, at `x`. -/
def switchMatters (c d : ClauseId) (x : FTurn × FReply) : Bool :=
  (fineCheckWith witnessLimit keepAll x.1 x.2).contains d !=
    (fineCheckWith witnessLimit (dropOnly c) x.1 x.2).contains d

/-- With trigger `c` made false at `d`'s witness, dropping `c` changes the verdict
on `d` exactly when `c` guards `d`. -/
def triggerProbe (c d : ClauseId) : Bool := switchMatters c d (falsify c (clauseWitness d))

/-- An exception, made to hold: for `ackExempt`, at `d`'s witness turned into an
invocation with no request; for `i5AfterOpening`, at its own witness. -/
def exceptionProbe (e d : ClauseId) : Bool :=
  match e with
  | .ackExempt =>
    let (t, r) := clauseWitness d
    switchMatters e d ({ t with invoking := true, hasRequest := false }, r)
  | _ => switchMatters e d (clauseWitness e)

def checkerExceptions : List ClauseId := checkerClauses.filter (·.info.role == .exception)

theorem grouping_matches_checker :
    checkerBody.all (fun d =>
      checkerTriggers.all fun c => triggerProbe c d == (pathConds d).contains c) = true := by
  decide +kernel

theorem exceptions_match_checker :
    checkerBody.all (fun d =>
      checkerExceptions.all fun e => exceptionProbe e d == (pathExceptions d).contains e) = true := by
  decide +kernel

/-- Clauses the checker does not run whose placement under a condition is a
reading, not a test: `i6Governs`, which `Compatibility.lean` defines from the
aspect the other skill addresses, and the four about a listed reply. -/
def scopedOutsideChecker : List ClauseId :=
  scopes.filterMap fun (c, cs, _) => if !checkerClauses.contains c && !cs.isEmpty then some c else none

theorem scoped_outside_checker :
    scopedOutsideChecker =
      [.i6Governs, .i6Complete, .i6OnlyListed, .i6Otherwise, .i6RightnessOnly] := by decide +kernel

/-! ### Reasons and unmodelled sentences -/

structure PUnit where
  clauses : List ClauseId
  reason : Option ReasonId

def PItem.unit : PItem → PUnit
  | .clause c => ⟨[c], none⟩
  | .withReason c r _ => ⟨[c], some r⟩
  | .clauseReason c r => ⟨[c], some r⟩
  | .reasonOnly r _ => ⟨[], some r⟩
  | .span a b c => ⟨[a, b, c], none⟩
  | .onlyWhen _ a b | .joined a b => ⟨[a, b], none⟩
  | _ => ⟨[], none⟩

def patternedItems : List PItem :=
  patternedDoc.flatMap fun b => match b with
    | .front is | .para is => is
    | .group g => g.items.flatMap fun gi => match gi with
      | .item i => [i]
      | .sub s => s.items
    | .heading .. => []

/-- Each reason once, in a unit that states a clause it supports or next to one. -/
def reasonsPlaced : Bool :=
  let us := patternedItems.map PItem.unit
  ReasonId.all.all fun r =>
    (us.filter (·.reason == some r)).length == 1 &&
      (List.range us.length).all fun i =>
        match us[i]? with
        | some u =>
          if u.reason == some r then
            let near := [us[i]?, (if i == 0 then none else us[i - 1]?), us[i + 1]?]
            near.any fun n => match n with
              | some v => v.clauses.any r.supports.contains
              | none => false
          else true
        | none => true

theorem patterned_reasons_placed : reasonsPlaced = true := by decide +kernel

theorem patterned_keeps_each_unmodelled_once :
    UnmodelledId.all.all (fun u =>
      (patternedItems.filter fun i => match i with
        | .kept u' _ => u' == u
        | _ => false).length == 1) = true := by decide +kernel

/-! ## Rendering to text -/

def Tok.text : Tok → String
  | .kw k => k.text
  | .glue s | .leaf s | .model s | .punct s => s
  | .slot _ => ""

def isAttach (s : String) : Bool :=
  [",", ".", ":", "?", ";"].contains s

def joinT (ts : List T) : String :=
  ts.foldl (fun acc (_, t) =>
    let s := t.text
    if s.isEmpty then acc
    else if acc.isEmpty then s
    else match t with
      | .punct p => if isAttach p then acc ++ p else acc ++ " " ++ p
      | _ => acc ++ " " ++ s) ""

def capFirst (s : String) : String := s.capitalize

def sentenceText (ts : List T) : String := capFirst (joinT ts)

def Line.text (l : Line) : String :=
  " ".intercalate (l.sentences.map sentenceText)

def patternedLineage : String :=
  "Rendered by lake exe gen from fixed sentence patterns over the fields of the Lean clause model (lean/CommunicativeRationality/Patterned.lean). Not run; the measured text is the shipped SKILL.md."

def Line.render (l : Line) : String :=
  match l.heading with
  | some "front" =>
    s!"---\nname: {skillName}\ndescription: {l.text}\nlicense: MIT\nmetadata:\n  version: \"{sourceMetadata.getD 0 ""}\"\n  lineage: \"{patternedLineage}\"\n---"
  | some h =>
    let words := " ".intercalate (l.sentences.map joinT)
    let title := if h.startsWith "#### " then words.capitalize else words
    s!"\n\n{h}{title}"
  | none =>
    match l.indent with
    | 0 => s!"\n\n{l.text}"
    | 1 => s!"\n- {l.text}"
    | _ => s!"\n  - {l.text}"

/-- Lists follow their lead with a blank line, as `Readable.lean` writes them. -/
def renderLines : List Line → String
  | [] => ""
  | l :: rest =>
    let s := l.render
    let s := match rest with
      | n :: _ => if l.indent == 0 && l.heading.isNone && n.indent > 0 then s ++ "\n" else s
      | [] => s
    s ++ renderLines rest

def patternedSkill : String := renderLines patternedLines ++ "\n"

/-! ## Checks on the words, run by `lake exe tests` -/

def lowerWords (s : String) : List String :=
  ((s.split fun ch => ch.isWhitespace).map fun x =>
      (x.toList.filter fun ch => ch.isAlphanum || ch == '\'' || ch == '-').asString.toLower).filter
    (· ≠ "")

/-- Words that state modality. No hand-written leaf of a clause may contain one. -/
def modalWords : List String :=
  ["not", "never", "only", "except", "unless", "must", "cannot", "nor", "don't", "can't",
    "otherwise"]

/-- Words that refer outside the sentence. "that" counts only as a demonstrative:
at the start of a sentence or after a preposition or a verb of saying. -/
def anaphora : List String :=
  ["it", "its", "it's", "they", "them", "their", "theirs", "this", "these", "those",
    "otherwise", "then", "so", "such", "same", "former", "latter", "above", "below",
    "afterwards", "thereby", "there's", "he", "she", "him", "her"]

def prepositions : List String :=
  ["in", "to", "for", "of", "with", "by", "from", "on", "at", "after", "before", "through",
    "into", "about", "is"]

def demonstrativeThat (ws : List String) : Bool :=
  (ws.head? == some "that") ||
    (ws.zip (ws.drop 1)).any fun (a, b) => b == "that" && prepositions.contains a

def leavesOf (c : ClauseId) : List String :=
  docT.filterMap fun (s, t) => match s, t with
    | .clause c', .leaf x => if c' == c then some x else none
    | _, _ => none

def leavesWithModalWords : List (ClauseId × String) :=
  ClauseId.all.flatMap fun c =>
    (leavesOf c).filterMap fun x =>
      if (lowerWords x).any modalWords.contains then some (c, x) else none

def patternedSentences : List String := sentencesOf patternedSkill

/-- "such as" introduces examples and refers to nothing; drop "such" there. -/
def dropSuchAs : List String → List String
  | "such" :: "as" :: rest => "as" :: dropSuchAs rest
  | x :: rest => x :: dropSuchAs rest
  | [] => []

def sentencesWithAnaphora : List String :=
  patternedSentences.filter fun s =>
    let ws := dropSuchAs (lowerWords s)
    ws.any anaphora.contains || demonstrativeThat ws

/-! ## Measures -/

/-- Words of the rendered sentences by where they come from. -/
inductive Origin where
  | pattern
  | model
  | leaf
  | reason
  | kept
  | computed
  deriving DecidableEq, Repr

def Origin.name : Origin → String
  | .pattern => "patterns (keywords, \"does\", \"is\", \"can\", question labels)"
  | .model => "lists computed from the model"
  | .leaf => "hand-written leaves of clauses"
  | .reason => "reasons"
  | .kept => "sentences the model leaves unmodelled"
  | .computed => "words around a computed list, and new headings"

def Origin.all : List Origin := [.pattern, .model, .leaf, .reason, .kept, .computed]

def tOrigin : T → Origin
  | (_, .kw _) | (_, .glue _) | (_, .punct _) | (_, .slot _) => .pattern
  | (_, .model _) => .model
  | (.clause _, .leaf _) => .leaf
  | (.reason _, .leaf _) => .reason
  | (.kept _, .leaf _) => .kept
  | (_, .leaf _) => .computed

def tWords (t : T) : Nat := wordCount t.2.text

/-- The body's tokens, without the frontmatter's other keys. Headings count. -/
def wordsBy (o : Origin) : Nat :=
  ((docT.filter fun t => tOrigin t == o).map tWords).foldl (· + ·) 0

def totalTokenWords : Nat := (Origin.all.map wordsBy).foldl (· + ·) 0

/-! ## The table for a person -/

/-- Words that carry no content for the comparison with the shipped text. -/
def stopWords : List String :=
  ["a", "an", "the", "that", "this", "these", "those", "it", "its", "they", "them", "their",
    "which", "who", "whose", "and", "or", "of", "to", "in", "for", "on", "with", "by", "from",
    "as", "is", "are", "be", "do", "does", "not", "no", "only", "if", "when", "where", "until",
    "after", "below", "so", "then", "both", "each", "other", "also", "you", "your", "can",
    "cannot", "could", "one", "1", "2", "1's", "2's", "item", "principles", "here", "there",
    "what", "whatever", "how", "instead", "never", "because", "since", "none"]

def stem (s : String) : String :=
  let s := if s.endsWith "'s" then s.dropRight 2 else s
  if s.endsWith "ies" then s.dropRight 3 ++ "y"
  else if s.endsWith "ing" && s.length > 5 then s.dropRight 3
  else if s.endsWith "ed" && s.length > 4 then s.dropRight 2
  else if s.endsWith "es" && s.length > 4 then s.dropRight 2
  else if s.endsWith "s" && s.length > 3 then s.dropRight 1
  else if s.endsWith "e" && s.length > 3 then s.dropRight 1
  else s

def contentStems (s : String) : List String :=
  ((lowerWords s).filter fun x => !stopWords.contains x).map stem

/-- The clause, its slots, its host and the clauses that share a shipped piece
with it: the words of one shipped phrase. -/
def family (c : ClauseId) : List ClauseId :=
  let hosts := ClauseId.all.filter fun h => (slotsOf h).contains c
  let sharing := (clauseDoc.filter (·.clauses.contains c)).flatMap (·.clauses)
  (c :: (slotsOf c ++ (slotsOf c).flatMap slotsOf ++ hosts ++ sharing)).eraseDups

/-- The clauses under the same heading. A noun said again where the shipped
text had a pronoun comes from here. -/
def sections : List (List ClauseId) := Id.run do
  let mut out : List (List ClauseId) := []
  let mut cur : List ClauseId := []
  for b in patternedDoc do
    match b with
    | .heading .. =>
      out := out ++ [cur]
      cur := []
    | _ =>
      cur := cur ++ ((Block.lines b).flatMap fun l => l.sentences.flatten.filterMap fun (o, _) =>
        match o with
        | .clause c => some c
        | _ => none)
  return out ++ [cur]

def sectionOf (c : ClauseId) : List ClauseId :=
  ((sections.find? (·.contains c)).getD [c]).eraseDups

/-- Words of a clause's tokens that a reader sees, keywords aside. -/
def wordsOf (c : ClauseId) : List String :=
  docT.filterMap fun (o, t) => match o, t with
    | .clause c', .leaf x | .clause c', .model x | .clause c', .glue x =>
      if c' == c then some x else none
    | _, _ => none

def stemsOf (xs : List String) : List String := xs.flatMap contentStems

/-- Content words of the clause's leaves that the shipped words of its section
lack, and content words of its own shipped words that its family's rendered
words lack. -/
def clauseDiff (c : ClauseId) : List String × List String :=
  let shipped := stemsOf ((family c ++ sectionOf c).flatMap clauseTexts)
  let added := ((leavesOf c).flatMap lowerWords).filter fun x =>
    !stopWords.contains x && !shipped.contains (stem x)
  let rendered := stemsOf ((family c).flatMap wordsOf)
  let dropped := ((clauseTexts c).flatMap lowerWords).filter fun x =>
    !stopWords.contains x && !rendered.contains (stem x)
  (added.eraseDups, dropped.eraseDups)

def reasonShipped (r : ReasonId) : String :=
  match clauseDoc.find? (·.reason == some r) with
  | some p => p.text
  | none => ""

def reasonLeaves (r : ReasonId) : String :=
  " ".intercalate (docT.filterMap fun (o, t) => match o, t with
    | .reason r', .leaf x => if r' == r then some x else none
    | _, _ => none)

def reasonRendered (r : ReasonId) : String :=
  joinT (docT.filter fun (s, _) => s == .reason r)

/-- A reason is compared with the shipped words of the clauses it supports too,
for the nouns it says again. -/
def reasonDiff (r : ReasonId) : List String × List String :=
  let shipped := stemsOf (reasonShipped r :: (r.supports.flatMap fun c => (sectionOf c).flatMap clauseTexts))
  let mine := reasonLeaves r
  let added := (lowerWords mine).filter fun x => !stopWords.contains x && !shipped.contains (stem x)
  let m := contentStems mine
  let dropped := (lowerWords (reasonShipped r)).filter fun x =>
    !stopWords.contains x && !m.contains (stem x)
  (added.eraseDups, dropped.eraseDups)

def textDiff (shipped rendered : String) : List String × List String :=
  let s := contentStems shipped
  let m := contentStems rendered
  ( ((lowerWords rendered).filter fun x => !stopWords.contains x && !s.contains (stem x)).eraseDups,
    ((lowerWords shipped).filter fun x => !stopWords.contains x && !m.contains (stem x)).eraseDups )

def keptRendered (u : UnmodelledId) : String :=
  joinT (docT.filter fun (s, _) => s == .kept u)

structure CheckRow where
  what : String
  sentence : String
  check : String

/-- The sentence that holds a clause, or the lead it is said in. -/
def sentenceOf (c : ClauseId) : String :=
  match (patternedLines.flatMap (·.sentences)).find? (·.any fun (o, _) => o == .clause c) with
  | some ts => sentenceText ts
  | none => ""

def describeDiff (added dropped : List String) : String :=
  let a := if added.isEmpty then "" else s!"New words: {", ".intercalate added}. "
  let d := if dropped.isEmpty then "" else s!"Shipped words not kept: {", ".intercalate dropped}. "
  (a ++ d).trim

/-- What a person reads besides the wording: a placement the checker does not
test, and one scope the shipped text leaves to the reader too. -/
def readingRows : List CheckRow :=
  [ { what := "`i6Governs`",
      sentence := sentenceOf .i6Governs,
      check := "Placed under \"If the other skill's text addresses an aspect of the task\". `Compatibility.lean` defines the clause from that judgment; the checker does not run it, so the placement is checked by reading." },
    { what := "`i6Complete`, `i6OnlyListed`, `i6Otherwise`, `i6RightnessOnly`",
      sentence := (sentenceOf .i6Listed).dropRight 1 ++ ": " ++
        " / ".intercalate ([ClauseId.i6Complete, .i6OnlyListed, .i6Otherwise, .i6RightnessOnly].map sentenceOf),
      check := "All four are placed under \"If the other skill lists the parts of the reply\". The checker does not run them, so the placement is checked by reading." },
    { what := "`sDisclose`, `sMaterial`",
      sentence := sentenceOf .sDisclose,
      check := "\"material\" stands before the list, as in the shipped text. Check that it reads as covering all four kinds, as `sincerityV` applies it." } ]

def clauseRows : List CheckRow :=
  ClauseId.all.filterMap fun c =>
    let (a, d) := clauseDiff c
    if a.isEmpty && d.isEmpty then none
    else some { what := s!"`{c.name}` ({c.info.role.name})", sentence := sentenceOf c,
                check := describeDiff a d }

/-- `listComplete` is said by the clause `i6Complete`; its row is that clause's. -/
def reasonRows : List CheckRow :=
  (ReasonId.all.filter (· != .listComplete)).filterMap fun r =>
    let (a, d) := reasonDiff r
    if a.isEmpty && d.isEmpty then none
    else some { what := s!"reason `{r.name}`", sentence := reasonRendered r, check := describeDiff a d }

def keptRows : List CheckRow :=
  UnmodelledId.all.filterMap fun u =>
    let (a, d) := textDiff u.source (keptRendered u)
    if a.isEmpty && d.isEmpty then none
    else some { what := s!"unmodelled `{u.name}`", sentence := keptRendered u, check := describeDiff a d }

def shippedLayoutStems : List String :=
  stemsOf ((clauseDoc.filter (·.kind == .layout)).map (·.text))

/-- Lines with words no clause owns: headings the shipped text does not have,
and the two sentences around a computed list. -/
def computedRows : List CheckRow :=
  patternedLines.filterMap fun l =>
    let hand := l.sentences.flatten.filter fun t => tOrigin t == .computed
    let ws := " ".intercalate (hand.map (·.2.text))
    if hand.isEmpty || (contentStems ws).all shippedLayoutStems.contains then none
    else
      some { what := if l.heading.isSome then "new heading" else "new sentence",
             sentence := if l.heading.isSome then " ".intercalate (l.sentences.map joinT) else l.text,
             check := s!"Words no clause owns: \"{ws}\"." }

def checkRows : List CheckRow := readingRows ++ clauseRows ++ reasonRows ++ keptRows ++ computedRows

def checkTable : String := Id.run do
  let mut out := "# What a person still has to check\n\n"
  out := out ++ "Written by `lake exe gen` from `CommunicativeRationality/Patterned.lean`. Do not edit by hand.\n\n"
  out := out ++ "`generated/SKILL.patterned.md` builds its sentences from fixed patterns, so its conditions, polarity, exceptions and the words \"only\" and \"not\" come from the model and are checked there (`PATTERNED.md`). The words inside the patterns are still written by hand. A row below is a clause, reason or sentence whose content words differ from the shipped words for it, or whose placement is a reading the checker does not test. Everything not listed uses the shipped content words of its clause, rearranged only by the patterns.\n\n"
  out := out ++ "How words are compared: function words are dropped and the rest cut to a crude stem, so a row can list a word that is only inflected differently. A word counts as new when the shipped words of the clause's whole section lack it, so a noun said again where the shipped text had \"it\" or \"they\" is not a row. A shipped word counts as not kept when the rendered words of the clause, its slots, its host and the clauses that share its shipped phrase lack it. \"Reason:\" stands where the shipped text had \"because\" or \"since\", and is not a row.\n\n"
  out := out ++ s!"{checkRows.length} rows: {readingRows.length} placements to read, {clauseRows.length} clauses with different words, {reasonRows.length} reasons, {keptRows.length} unmodelled sentences, {computedRows.length} lines with words no clause owns.\n\n"
  out := out ++ "| What | Rendered | What to check |\n|---|---|---|\n"
  for r in checkRows do
    out := out ++ s!"| {escapeCell r.what} | {escapeCell r.sentence} | {escapeCell r.check} |\n"
  return out

/-- The longest a sentence of the patterned text may be; `lake exe tests` checks it. -/
def patternedMaxWords : Nat := 30

def patternedMeasures : List Measure :=
  measures ++ [measure "generated/SKILL.patterned.md (patterns over fields)" patternedSkill]

def percentOf (a b : Nat) : String :=
  if b == 0 then "0%" else s!"{(a * 100 + b / 2) / b}%"

def patternedReport : String := Id.run do
  let mut out := "# SKILL.md built from the clause structure\n\n"
  out := out ++ "Written by `lake exe gen` from `CommunicativeRationality/Patterned.lean`. Do not edit by hand.\n\n"
  out := out ++ "`generated/SKILL.patterned.md` renders each clause of `Clauses.lean` from fields (a form with subject, verb and object, or an imperative, a question or a phrase) through fixed patterns. Conditions are said once, by the pattern, from the triggers a group lists; negation, \"only\" and exception words are placed by the patterns from the clause's role. The text has not been run, so nothing here says it works as well as the shipped text.\n\n"
  out := out ++ "## Words per sentence\n\n| Text | Sentences | Words | Average | Longest | Over 20 words |\n|---|---:|---:|---:|---:|---:|\n"
  for m in patternedMeasures do
    out := out ++ s!"| {m.name} | {m.sentences} | {m.words} | {m.avg} | {m.max} | {m.over20} |\n"
  let long := ((sentencesOf patternedSkill).map fun s => (wordCount s, s)).filter (·.1 > 20)
  out := out ++ "\nSentences over 20 words in the patterned text:\n\n"
  for (n, s) in long do
    out := out ++ s!"- {n} words: {s}\n"
  out := out ++ "\nThe patterned text is longer than the short-sentence text because no word may refer outside its sentence: \"it\", \"its\", \"they\" and \"them\" become the noun again (\"the other skill\", \"the Principles\").\n\n"
  out := out ++ "## Where the words come from\n\nWords of the rendered text, headings included and the frontmatter's other keys excluded:\n\n| Origin | Words | Share |\n|---|---:|---:|\n"
  for o in Origin.all do
    out := out ++ s!"| {o.name} | {wordsBy o} | {percentOf (wordsBy o) totalTokenWords} |\n"
  out := out ++ s!"| total | {totalTokenWords} | 100% |\n\n"
  let leafClauses := ClauseId.all.filter fun c => !(leavesOf c).isEmpty
  out := out ++ s!"Of the {leafClauses.length} clauses with leaves, {clauseRows.length} have a row in `CHECK.md`; the others use their clause's shipped content words.\n\n"
  out := out ++ "## What the kernel checks\n\n"
  out := out ++ s!"- `patterned_states_each_clause_once`: each of the {ClauseId.all.length} clauses is placed exactly once: in a sentence, a lead, a heading, or a slot of another clause's form.\n"
  out := out ++ "- `patterned_modality_matches_role`: for every clause, the keywords it owns match the role `Clauses.lean` gives it. A prohibition owns one negation (\"do not\", \"not\", \"cannot\"), or one \"only\" if its shipped words restrict; a duty owns none; a trigger owns one condition word (\"if\", \"when\", \"where\", \"and\", \"from\") unless it is said as an attribute; an exception owns one exception word (\"except when\", \"after\", \"until\", \"instead of\", \"never\"); no other clause owns these words. `i6NoFalseReport` owns a second negation, which its definition computes (`noFalseReport_inner_negation`).\n"
  out := out ++ "- `patterned_no_unowned_modality`: no lead, heading or computed sentence carries a modality word of its own.\n"
  out := out ++ s!"- `grouping_matches_checker`: for each of the {checkerBody.length} duties and prohibitions the checker runs, and each of its {checkerTriggers.length} triggers, the trigger is among the conditions the text says the clause under exactly when switching the trigger off at the clause's witness changes the checker's verdict on the clause. So every list says its clauses under exactly the conditions that guard them, and no condition reaches a clause it does not guard.\n"
  out := out ++ "- `exceptions_match_checker`: the same for the two exceptions the checker runs, `ackExempt` and `i5AfterOpening`.\n"
  out := out ++ "- `patterned_slotted_conditions_at_home`: a condition said inside another clause's words is said inside a clause of the group it guards.\n"
  out := out ++ s!"- `scoped_outside_checker`: {scopedOutsideChecker.length} clauses are placed under a condition without the checker to test it: {", ".intercalate (scopedOutsideChecker.map fun c => s!"`{c.name}`")}. They are rows in `CHECK.md`.\n"
  out := out ++ "- `patterned_reasons_placed`, `patterned_keeps_each_unmodelled_once`: as for the short-sentence text.\n\n"
  out := out ++ "`lake exe tests` adds the string checks: no leaf of a clause contains a modality word (\"not\", \"never\", \"only\", \"except\", \"unless\", \"must\", \"cannot\", \"nor\", \"otherwise\"), and no sentence contains a word that refers outside it (\"it\", \"they\", \"this\", \"these\", \"otherwise\", \"then\", \"so\", \"such\", \"same\" and others, and \"that\" as a demonstrative).\n\n"
  out := out ++ "## What is not checked\n\nThat a leaf means its clause: the hand-written subjects, verbs and objects. `CHECK.md` lists where they depart from the shipped words. The two-way test of grouping covers the clauses the checker runs; five clauses outside it are placed by reading. The model's own limits hold as before: it takes the reply already divided into sentences, statements and reports.\n"
  return out

end CR
