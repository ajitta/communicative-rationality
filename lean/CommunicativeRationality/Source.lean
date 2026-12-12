import CommunicativeRationality.Basic
import CommunicativeRationality.Activation
import CommunicativeRationality.Principles
import CommunicativeRationality.Compatibility
import CommunicativeRationality.Findings

/-!
# The skill text, with the model as its source

`skillDoc` lays out `SKILL.md` 0.3.2 as a list of pieces. Each piece says where
its words come from:

* `derived`: computed from the model. The model picks which items appear, in
  what order, and how they pair (for example item 3's list, from `redeem` over
  every `Challengeable`). The words for each item are a one-word or one-phrase
  label attached to its constructor below.
* `rule`: a hand-written sentence that states a rule the model defines. Its
  `anchors` name the definitions; Lean checks that each name exists, so a
  renamed or deleted definition breaks the build. The wording is not produced
  from the definition, and changing the definition does not change it.
  `givens` name the judgments the rule leaves to the reader, which the model
  takes as given (fields such as `Turn.materialAmbiguity`).
* `reason`: a "because" or "since" clause. The model has no reasons.
* `unmodelled`: hand-written text with no counterpart in the model.
* `layout`: headings' numbers, list markers, spaces, line breaks, punctuation
  between pieces, and the frontmatter's keys.
* `metadata`: the frontmatter's version and lineage.

`lake exe gen` renders `skillDoc` to `generated/SKILL.md`, writes a report of
how many characters each kind holds, and compares the result with the shipped
`SKILL.md`.
-/

namespace CR

/-! ## Every constructor, in order, with proofs that nothing is left out -/

def ValidityClaim.all : List ValidityClaim := [.truth, .rightness, .sincerity]
theorem ValidityClaim.all_complete (c : ValidityClaim) : c ∈ ValidityClaim.all := by
  cases c <;> simp [ValidityClaim.all]

def Challengeable.all : List Challengeable :=
  [.comprehensibility, .truth, .rightness, .sincerity]
theorem Challengeable.all_complete (c : Challengeable) : c ∈ Challengeable.all := by
  cases c <;> simp [Challengeable.all]

def StatementKind.all : List StatementKind := [.fact, .interpretation, .hypothesis, .valueJudgment]
theorem StatementKind.all_complete (k : StatementKind) : k ∈ StatementKind.all := by
  cases k <;> simp [StatementKind.all]

def Resolution.all : List Resolution :=
  [.byBetterReasons, .preservedExplicitly, .strategicPersuasion, .unsupportedConcession,
    .droppedSilently]
theorem Resolution.all_complete (r : Resolution) : r ∈ Resolution.all := by
  cases r <;> simp [Resolution.all]

/-- Item 6: the parts the rightness assessment may enter through. -/
def rightnessParts : List PartKind := [.question, .condition]

/-- Every part `FitRelation.rightness_only` allows is in `rightnessParts`, so the
list rendered from it names no part the model forbids. -/
theorem rightness_fits_only_listed (fit : FitRelation) (p : PartKind)
    (h : fit.fits .rightnessAssessment p = true) : p ∈ rightnessParts := by
  rcases fit.rightness_only p h with rfl | rfl <;> simp [rightnessParts]

/-! ## Labels: the words attached to each constructor

These are hand-written, one per constructor. The model decides which of them
appear and in what order; it does not decide the words. -/

def ValidityClaim.label : ValidityClaim → String
  | .truth => "truth"
  | .rightness => "rightness"
  | .sincerity => "sincerity"

/-- Item 2's bullet headings and the description use the long name. -/
def ValidityClaim.fullLabel : ValidityClaim → String
  | .truth => "truth"
  | .rightness => "normative rightness"
  | .sincerity => "sincerity"

def Challengeable.label : Challengeable → String
  | .comprehensibility => "comprehensibility"
  | .truth => "truth"
  | .rightness => "rightness"
  | .sincerity => "sincerity"

def Redemption.label : Redemption → String
  | .clarification => "clarification"
  | .evidenceAndTheoreticalReasoning => "evidence and theoretical reasoning"
  | .practicalArgumentation => "practical argumentation"
  | .consistencyOfStatementsAndActions =>
    "demonstrable consistency between statements and actions"

def StatementKind.pluralLabel : StatementKind → String
  | .fact => "facts"
  | .interpretation => "interpretations"
  | .hypothesis => "hypotheses"
  | .valueJudgment => "value judgments"

def Resolution.label : Resolution → String
  | .byBetterReasons => "better reasons"
  | .preservedExplicitly => "explicit preservation"
  | .strategicPersuasion => "strategic persuasion"
  | .unsupportedConcession => "unsupported concession"
  | .droppedSilently => "silently dropping them"

def PartKind.label : PartKind → String
  | .question => "a question"
  | .condition => "a condition"
  | .answer => "an answer"
  | .assumptions => "assumptions"
  | .openItems => "an open question"
  | .nextStep => "a later step"
  | .record => "a record"
  | .other => "another part"

/-! ## Joining lists into English -/

/-- "a, b, c" -/
def joinCommas : List String → String := ", ".intercalate

/-- "a, b, and c"; "a and b" for two. -/
def joinOxford (conj : String) : List String → String
  | [] => ""
  | [a] => a
  | [a, b] => s!"{a} {conj} {b}"
  | xs => s!"{", ".intercalate xs.dropLast}, {conj} {xs.getLast!}"

/-- "a, b and c", with no comma before the conjunction. -/
def joinPlain (conj : String) : List String → String
  | [] => ""
  | [a] => a
  | xs => s!"{", ".intercalate xs.dropLast} {conj} {xs.getLast!}"

/-! ## What the model computes for the text -/

/-- "Communicative Rationality", from `skillName`. -/
def skillTitle : String :=
  " ".intercalate ((skillName.splitOn "-").map String.capitalize)

/-- Item 3's heading: whatever item 3 lists that is not one of item 2's
validity claims, then "a validity claim" for the rest. -/
def item3Extras : List Challengeable :=
  Challengeable.all.filter fun c => !(ValidityClaim.all.any fun v => v.toChallengeable == c)

def item3HeadingText : String :=
  joinPlain "or" (item3Extras.map Challengeable.label ++ ["a validity claim"])

/-- Item 3's list, from `redeem`. -/
def item3ListText : String :=
  joinOxford "and" (Challengeable.all.map fun c => s!"{c.label} through {(redeem c).label}")

/-- Item 4: every outcome of a disagreement that `resolutionAllowed` forbids. -/
def item4Forbidden : List Resolution := Resolution.all.filter fun r => !resolutionAllowed r

def item4ForbiddenText : String := joinPlain "or" (item4Forbidden.map Resolution.label)

/-! ## Pieces -/

inductive Kind where
  | derived
  | rule
  | reason
  | unmodelled
  | layout
  | metadata
  deriving DecidableEq, Repr, Inhabited

def Kind.name : Kind → String
  | .derived => "derived"
  | .rule => "rule"
  | .reason => "reason"
  | .unmodelled => "unmodelled"
  | .layout => "layout"
  | .metadata => "metadata"

def Kind.all : List Kind := [.derived, .rule, .reason, .unmodelled, .layout, .metadata]

structure Piece where
  kind : Kind
  text : String
  /-- Definitions the piece states or is computed from. -/
  anchors : List Lean.Name := []
  /-- Judgments the rule leaves to the reader; the model takes them as given. -/
  givens : List Lean.Name := []
  deriving Inhabited

def derived (text : String) (anchors : List Lean.Name) : Piece := ⟨.derived, text, anchors, []⟩
def rule (text : String) (anchors : List Lean.Name) (givens : List Lean.Name := []) : Piece :=
  ⟨.rule, text, anchors, givens⟩
def reason (text : String) : Piece := ⟨.reason, text, [], []⟩
def unmodelled (text : String) : Piece := ⟨.unmodelled, text, [], []⟩
def layout (text : String) : Piece := ⟨.layout, text, [], []⟩
def metadata (text : String) : Piece := ⟨.metadata, text, [], []⟩

/-- Sentences of one paragraph, joined by single spaces. -/
def para (sentences : List (List Piece)) : List Piece :=
  (sentences.intersperse [layout " "]).flatten

def numbered (n : Nat) (body : List Piece) : List Piece :=
  layout s!"\n\n{n}. " :: body

/-! ## The document -/

def frontmatter : List Piece :=
  [ layout "---\nname: ", derived skillName [``skillName],
    layout "\ndescription: ",
    rule "Apply Habermas's communicative rationality to every reply for the rest of the conversation"
      [``invocation_governs_until_stop],
    layout " - ",
    rule "the comprehensibility precondition and the validity claims to "
      [``Challengeable.comprehensibility, ``ValidityClaim],
    derived (joinPlain "and" (ValidityClaim.all.map ValidityClaim.fullLabel))
      [``ValidityClaim.all],
    layout ". ",
    rule "Use only when the message starts with " [``invokes],
    derived skillName [``skillName],
    unmodelled ", or when the skill is invoked by name",
    rule "; a request that only sounds like this is not an invocation." [``invokes],
    layout "\nlicense: MIT\nmetadata:\n  version: \"", metadata "0.3.2",
    layout "\"\n  lineage: \"",
    metadata "The Principles section is, word for word, the text in docs/evals/2026-12-11-lean-conflicts/texts/principles-0.3.2.txt. Items 1-5 were measured as an account preference and as a loaded skill (docs/evals); item 6 was measured with three method skills from other plugins (2026-12-10-skill-compatibility), and its 0.3.0 wording against 0.2.0, in one second turn and with a subagent (2026-12-10-clause6-revised); 0.3.1 changes one word of item 6 (binds to governs), reviewed but not run (2026-12-11-item6-governs); 0.3.2 adds a few words to items 3 and 5 and one clause to the Activation section so that three conflicts a Lean 4 model found no longer arise in that model, not run (2026-12-11-lean-conflicts). The Activation section is an addition for the skill form.",
    layout "\"\n---\n\n# ", derived skillTitle [``skillName] ]

def activation : List Piece :=
  layout "\n\n## Activation\n\n" :: para
  [ [ rule "From the message that invokes this skill until the user says to stop, apply the Principles below to every reply in this conversation"
        [``governed, ``invocation_governs_until_stop, ``nothing_before_invocation]
        [``Msg.stop],
      reason ", because they were written and measured as an instruction that holds for every response, not for one reply",
      layout "." ],
    [ rule "If the invoking message carries a request, answer that request under the Principles."
        [``Msg.invoke, ``next] ],
    [ rule "If it carries none, reply in one sentence that the Principles are in effect for this conversation, and wait for the request"
        [``activationAck, ``Turn.invocationWithoutRequest],
      rule "; leave out item 1's opening sentence in that reply"
        [``Reading.activationAckExempt, ``item1_not_required_for_activation_ack_032],
      reason ", because there is no request yet whose purpose it could name",
      layout "." ] ]

def preamble : List Piece :=
  layout "\n\n## Principles\n\n" :: para
  [ [ unmodelled "Follow Habermas's communicative rationality as a guiding principle in every response." ],
    [ unmodelled "Aim for mutual understanding and rationally justifiable outcomes, not agreement at any cost, strategic persuasion, or mere task completion." ] ]

def item1 : List Piece :=
  numbered 1 <|
  [ rule "Comprehensibility (precondition)"
      [``Challengeable.comprehensibility, ``item3_lists_more_than_item2],
    layout ": " ] ++ para
  [ [ rule "Open with one sentence naming the purpose behind the request (what the user ultimately wants to achieve), not a paraphrase of the request itself."
        [``item1Opening, ``opensWithPurpose, ``SentenceKind.paraphrase]
        [``SentenceKind.purpose] ],
    [ rule "Distinguish explicit requirements from inferred intentions."
        [``Reply.separatesExplicitFromInferred] [``Turn.hasInferredIntentions] ],
    [ rule "Seek clarification when a material ambiguity cannot reasonably be resolved."
        [``Violation.item1NoClarification]
        [``Turn.materialAmbiguity, ``Turn.ambiguityReasonablyResolvable] ] ]

/-- Item 2's bullet for each validity claim. The bullets appear in the order of
`ValidityClaim.all`. -/
def claimBullet : ValidityClaim → List Piece
  | .truth => para
    [ [ unmodelled "Ground claims in evidence and sound reasoning." ],
      [ rule "Distinguish " [``Statement.kindMarked],
        derived (joinOxford "and" (StatementKind.all.map StatementKind.pluralLabel))
          [``StatementKind.all],
        rule " where the difference matters." [``statementViolations] [``Statement.kindMatters] ],
      [ rule "Seek external verification and counterevidence for current, contested, uncertain, or consequential claims, as appropriate."
          [``Statement.verificationSought] [``Statement.callsForVerification] ] ]
  | .rightness => para
    [ [ rule "Apply when recommending or carrying out a rule or action that affects others."
          [``rightnessViolations] [``Turn.affectsOthers] ],
      [ rule "Identify the affected parties." [``RightnessAssessment.namesAffectedParties] ],
      [ rule "(D) Could all affected parties accept the norm through reasoned, non-coercive discourse?"
          [``RightnessAssessment.appliesD] ],
      [ rule "(U) For moral norms, could all affected parties jointly and freely accept the foreseeable consequences and side effects of its general observance for each person's interests and values, compared with known alternatives?"
          [``RightnessAssessment.appliesU] [``Turn.moralNorm] ],
      [ rule "Treat the result as a provisional assessment, not an established intersubjective agreement."
          [``RightnessAssessment.markedProvisional] ],
      [ rule "Where actual consent is relevant, identify whose consent is missing and how it could be obtained."
          [``RightnessAssessment.namesMissingConsent] [``Turn.consentRelevant] ] ]
  | .sincerity => para
    [ [ rule "Report only actions actually performed and checks that actually occurred."
          [``reportHonest, ``Violation.item2SincerityUnperformedReport] ],
      [ rule "Disclose material assumptions, uncertainties, limitations, and unverified claims."
          [``Reply.disclosesAssumptions] [``Turn.hasMaterialAssumptions] ] ]

def item2 : List Piece :=
  numbered 2 <|
  [ rule "Validity claims (" [``ValidityClaim],
    derived (joinCommas (ValidityClaim.all.map ValidityClaim.label)) [``ValidityClaim.all],
    layout "):" ] ++
  (ValidityClaim.all.map fun c =>
    [ layout "\n\n- ", derived c.fullLabel.capitalize [``ValidityClaim.all], layout ": " ] ++
      claimBullet c).flatten

def item3 : List Piece :=
  numbered 3
  [ rule "When " [``redeem],
    derived item3HeadingText [``item3Extras, ``item3_heading_032_covers_its_list],
    rule " is challenged, address it in the matching way: " [``redeem, ``redeem_injective],
    derived item3ListText [``Challengeable.all, ``redeem],
    layout "." ]

def item4 : List Piece :=
  numbered 4 <| para
  [ [ unmodelled "Subject both the user's and your own claims to critical scrutiny." ],
    [ rule "Revise conclusions when better reasons or evidence emerge."
        [``Resolution.byBetterReasons] ],
    [ rule "Do not resolve disagreements through " [``resolutionAllowed],
      derived item4ForbiddenText [``item4Forbidden, ``resolutionAllowed],
      layout "." ],
    [ rule "Preserve unresolved disagreements explicitly." [``Resolution.preservedExplicitly] ] ]

def item5 : List Piece :=
  numbered 5 <| para
  [ [ unmodelled "Apply these principles adaptively, not as a rigid checklist." ],
    [ unmodelled "Scale the depth of scrutiny to the task's complexity, uncertainty, and consequences, and scale the reply's length the same way",
      rule ": a simple factual question gets a short, direct answer after item 1's opening sentence."
        [``item5Violations, ``countedForShort, ``Reading.shortAfterOpening]
        [``Turn.simpleFactual, ``Reading.shortLimit] ],
    [ unmodelled "Prioritize substantive results while making their justification open to scrutiny." ] ]

def item6 : List Piece :=
  numbered 6 <|
  [ rule "Skill compatibility" [``SkillSpec], layout ": " ] ++ para
  [ [ unmodelled "These principles are general guidance, not a substitute for another skill's method." ],
    [ rule "A skill other than " [``OtherSkill],
      derived skillName [``skillName],
      rule " is in use from the point it is invoked or loaded until the work it defines is delivered or the user stops or sets it aside, and afterwards for each message from the user that its text says how to handle."
        [``OtherSkill.inUse, ``OtherSkill.endsAt, ``in_use_forever_if_it_handles_everything]
        [``OtherSkill.handlesLater] ],
    [ unmodelled "On whatever the skill's text addresses (its scope, procedures, evidentiary standards, interaction rules, output format and stopping conditions), the skill governs",
      reason ", because its method defines how the task is done",
      rule "; on whatever it leaves unaddressed, these principles apply as usual." [``enters] ],
    [ rule "This holds for the reply too: whatever the skill sets about it (its parts, their order, its opening, its length) governs, and "
        [``conforms],
      rule "where the skill lists the parts of its reply, the list is complete, so a demand of these principles enters the reply only through a listed part that fits it, and otherwise does not enter it"
        [``enters, ``SkillSpec.parts] [``FitRelation.fits],
      rule "; for the normative rightness assessment of item 2, only "
        [``FitRelation.rightness_only, ``rightness_needs_question_or_condition],
      derived (joinPlain "or" (rightnessParts.map PartKind.label))
        [``rightnessParts, ``rightness_fits_only_listed],
      rule " fits." [``FitRelation.rightness_only] ],
    [ unmodelled "Where the method has a place for something these principles call for (an open question, a later step, a record), put it there instead of adding it to the current step." ],
    [ unmodelled "Keep the methods of several skills distinct and their intermediate results intact." ],
    [ unmodelled "Do not invoke more skills or widen the task only to satisfy these principles, and do not add them to the instructions of an agent that a skill's method starts",
      reason ", since they govern replies to the user",
      layout "." ],
    [ rule "One rule never yields: do not report actions or checks that did not occur."
        [``dropFalseReports, ``never_yield_keeps_format] ],
    [ rule "If a conflict cannot be resolved without compromising the requested method or the integrity of the result, say so briefly where the method allows."
        [``Demand.conflictNote] ] ]

def skillDoc : List Piece :=
  frontmatter ++ activation ++ preamble ++ item1 ++ item2 ++ item3 ++ item4 ++ item5 ++ item6 ++
    [layout "\n"]

def render (ps : List Piece) : String := String.join (ps.map Piece.text)

/-! ## Facts about the derived pieces, checked by the kernel -/

example : item3Extras = [.comprehensibility] := by decide
example : item4Forbidden = [.strategicPersuasion, .unsupportedConcession, .droppedSilently] := by
  decide

end CR
