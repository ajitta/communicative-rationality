import CommunicativeRationality.Clauses
import CommunicativeRationality.ClauseSearch
import CommunicativeRationality.Candidate

/-!
# The shipped text, clause by clause

`clauseDoc` cuts the shipped `SKILL.md` into pieces at clause boundaries. Each
rule piece names the clauses of `Clauses.lean` it states; each reason piece names
the clauses it gives a reason for; each piece records the kind its text had in
`Source.lean` (`was`), so the share of the text the model determines can be
counted before and after on the same characters.

`clauseDoc` renders the shipped file byte for byte; `lake exe tests` checks it.
-/

namespace CR

/-! ## Lists the clause model computes -/

def featuresText : String := joinOxford "or" (VerificationTrigger.all.map VerificationTrigger.label)
def disclosablesText : String := joinOxford "and" (Disclosable.all.map Disclosable.pluralLabel)
def aspectsText : String := joinPlain "and" (Aspect.all.map Aspect.label)
def replyAspectsText : String := joinCommas (ReplyAspect.all.map ReplyAspect.label)
def methodPlacesText : String := joinCommas (methodPlaces.map PartKind.label)
def item4DoNotText : String := joinPlain "or" (item4DoNotList.map Resolution.label)

/-! ## Reasons as support links

A reason piece says why the rules it is attached to hold. The model records
which clauses each reason is given for. It does not prove a reason true; where a
reason, read as a premise, gives its clause, `ClauseSearch.lean` proves that. -/

inductive ReasonId where
  | everyResponse
  | noRequestYet
  | methodDefines
  | governReplies
  | listComplete
  deriving DecidableEq, Repr

def ReasonId.all : List ReasonId :=
  [.everyResponse, .noRequestYet, .methodDefines, .governReplies, .listComplete]

def ReasonId.name (r : ReasonId) : String := (reprStr r).replace "CR.ReasonId." ""

def ReasonId.supports : ReasonId → List ClauseId
  | .everyResponse => [.actFrom, .actUntil, .actEvery]
  | .noRequestYet => [.ackExempt, .ackNoOpening]
  | .methodDefines => [.i6Governs]
  | .governReplies => [.i6NoAgent]
  | .listComplete => [.i6OnlyListed]

/-- What the model shows about the link, by theorem, or why it shows nothing. -/
def ReasonId.status : ReasonId → String
  | .everyResponse => "Not modelled: the reason is a claim about how the text was written and measured (docs/evals), not about a reply."
  | .noRequestYet => "Read as the premise `noGoalWithoutRequest`, it gives the prohibition (`ack_ban_follows_from_its_reason`). It does not give the exception: without it, item 1's duty and the prohibition clash on every reply (`no_ack_reply_without_exemption`)."
  | .methodDefines => "Not modelled: the model takes \"the skill governs\" as a definition (`skillGoverns`) and has no notion of a method defining a task."
  | .governReplies => "Not modelled: the model has no agents started by a skill's method."
  | .listComplete => "Gives \"only through a listed part\" (`complete_list_gives_listed_part`) but not \"that fits it\" (`listed_part_need_not_fit`)."

/-- The theorems the status cites; the build fails if one is renamed. -/
def ReasonId.anchors : ReasonId → List Lean.Name
  | .noRequestYet => [``ack_ban_follows_from_its_reason, ``no_ack_reply_without_exemption,
      ``noGoalWithoutRequest]
  | .listComplete => [``complete_list_gives_listed_part, ``listed_part_need_not_fit]
  | _ => []

/-! ## Pieces -/

structure CPiece where
  kind : Kind
  text : String
  clauses : List ClauseId := []
  reason : Option ReasonId := none
  anchors : List Lean.Name := []
  /-- The kind this text had in `Source.lean`. -/
  was : Kind
  deriving Inhabited

def cRule (text : String) (cs : List ClauseId) (was : Kind := .rule) : CPiece :=
  { kind := .rule, text, clauses := cs, was }
def cDerived (text : String) (anchors : List Lean.Name) (was : Kind := .derived) : CPiece :=
  { kind := .derived, text, anchors, was }
def cReason (text : String) (r : ReasonId) : CPiece :=
  { kind := .reason, text, reason := some r, was := .reason }
def cUnmodelled (text : String) : CPiece := { kind := .unmodelled, text, was := .unmodelled }
def cLayout (text : String) : CPiece := { kind := .layout, text, was := .layout }
def cMetadata (text : String) : CPiece := { kind := .metadata, text, was := .metadata }

def cPara (sentences : List (List CPiece)) : List CPiece :=
  (sentences.intersperse [cLayout " "]).flatten

def cNumbered (n : Nat) (body : List CPiece) : List CPiece := cLayout s!"\n\n{n}. " :: body

/-- The frontmatter's metadata is taken from `Source.lean` unchanged. -/
def sourceMetadata : List String :=
  (frontmatter.filter (·.kind == .metadata)).map (·.text)

def cFrontmatter : List CPiece :=
  [ cLayout "---\nname: ", cDerived skillName [``skillName], cLayout "\ndescription: ",
    cRule "Apply Habermas's communicative rationality to every reply for the rest of the conversation" [.descApply],
    cLayout " - ",
    cRule "the comprehensibility precondition and the validity claims to " [.descClaims],
    cDerived (joinPlain "and" (ValidityClaim.all.map ValidityClaim.fullLabel)) [``ValidityClaim.all],
    cLayout ". ",
    cRule "Use only when the message starts with " [.descStartsWith],
    cDerived skillName [``skillName],
    cRule ", or when the skill is invoked by name" [.descByName] .unmodelled,
    cRule "; a request that only sounds like this is not an invocation." [.descSoundsLike],
    cLayout "\nlicense: MIT\nmetadata:\n  version: \"", cMetadata (sourceMetadata.getD 0 ""),
    cLayout "\"\n  lineage: \"", cMetadata (sourceMetadata.getD 1 ""),
    cLayout "\"\n---\n\n# ", cDerived skillTitle [``skillName] ]

def cActivation : List CPiece :=
  cLayout "\n\n## Activation\n\n" :: cPara
  [ [ cRule "From the message that invokes this skill" [.actFrom],
      cRule " until the user says to stop" [.actUntil],
      cRule ", apply the Principles below to every reply in this conversation" [.actEvery],
      cReason ", because they were written and measured as an instruction that holds for every response, not for one reply" .everyResponse,
      cLayout "." ],
    [ cRule "If the invoking message carries a request, " [.actIfRequest],
      cRule "answer that request under the Principles." [.actAnswer] ],
    [ cRule "If it carries none, " [.actIfNone],
      cRule "reply in one sentence" [.ackOne],
      cRule " that the Principles are in effect for this conversation" [.ackInEffect],
      cRule ", and wait for the request" [.ackWait],
      cRule "; leave out item 1's opening sentence in that reply" [.ackExempt, .ackNoOpening],
      cReason ", because there is no request yet whose purpose it could name" .noRequestYet,
      cLayout "." ] ]

def cPreamble : List CPiece :=
  cLayout "\n\n## Principles\n\n" :: cPara
  [ [ cUnmodelled "Follow Habermas's communicative rationality as a guiding principle in every response." ],
    [ cUnmodelled "Aim for mutual understanding and rationally justifiable outcomes, not agreement at any cost, strategic persuasion, or mere task completion." ] ]

def cItem1 : List CPiece :=
  cNumbered 1 <|
  [ cRule "Comprehensibility (precondition)" [.i1Heading], cLayout ": " ] ++ cPara
  [ [ cRule "Open with " [.i1Open], cRule "one sentence" [.i1One],
      cRule " naming the purpose behind the request" [.i1Open],
      cRule " (what the user ultimately wants to achieve)" [.i1Gloss],
      cRule ", not a paraphrase of the request itself." [.i1NotParaphrase] ],
    [ cRule "Distinguish explicit requirements from inferred intentions." [.i1Separate] ],
    [ cRule "Seek clarification" [.i1Clarify], cRule " when a material ambiguity" [.i1Material],
      cRule " cannot reasonably be resolved." [.i1Unresolvable] ] ]

def cClaimBullet : ValidityClaim → List CPiece
  | .truth => cPara
    [ [ cRule "Ground claims in evidence and sound reasoning." [.tGround] .unmodelled ],
      [ cRule "Distinguish " [.tDistinguish],
        cDerived (joinOxford "and" (StatementKind.all.map StatementKind.pluralLabel)) [``StatementKind.all],
        cRule " where the difference matters." [.tMatters] ],
      [ cRule "Seek external verification" [.tExternal], cRule " and counterevidence" [.tCounter],
        cRule " for " [.tFeatures],
        cDerived featuresText [``VerificationTrigger.all] .rule,
        cRule " claims" [.tFeatures], cRule ", as appropriate." [.tAppropriate] ] ]
  | .rightness => cPara
    [ [ cRule "Apply" [.rApply],
        cRule " when recommending or carrying out a rule or action" [.rRuleOrAction],
        cRule " that affects others." [.rAffects] ],
      [ cRule "Identify the affected parties." [.rParties] ],
      [ cRule "(D) Could all affected parties accept the norm through reasoned, non-coercive discourse?" [.rD] ],
      [ cRule "(U) " [.rU], cRule "For moral norms, " [.rMoral],
        cRule "could all affected parties jointly and freely accept the foreseeable consequences and side effects of its general observance for each person's interests and values, compared with known alternatives?" [.rU] ],
      [ cRule "Treat the result as a provisional assessment" [.rProvisional],
        cRule ", not an established intersubjective agreement." [.rNotAgreement] ],
      [ cRule "Where actual consent is relevant, " [.rConsentRelevant],
        cRule "identify whose consent is missing" [.rMissing],
        cRule " and how it could be obtained." [.rHow] ] ]
  | .sincerity => cPara
    [ [ cRule "Report only actions actually performed" [.sActions],
        cRule " and checks that actually occurred." [.sChecks] ],
      [ cRule "Disclose " [.sDisclose], cRule "material " [.sMaterial],
        cDerived disclosablesText [``Disclosable.all] .rule,
        -- In `Source.lean` this full stop was part of the rule piece.
        { cLayout "." with was := .rule } ] ]

def cItem2 : List CPiece :=
  cNumbered 2 <|
  [ cRule "Validity claims (" [.i2Heading],
    cDerived (joinCommas (ValidityClaim.all.map ValidityClaim.label)) [``ValidityClaim.all],
    cLayout "):" ] ++
  (ValidityClaim.all.map fun c =>
    [ cLayout "\n\n- ", cDerived c.fullLabel.capitalize [``ValidityClaim.all], cLayout ": " ] ++
      cClaimBullet c).flatten

def cItem3 : List CPiece :=
  cNumbered 3
  [ cRule "When " [.i3Challenged],
    cDerived item3HeadingText [``item3Extras],
    cRule " is challenged" [.i3Challenged],
    cRule ", address it in the matching way: " [.i3Match],
    cDerived item3ListText [``Challengeable.all, ``redeem],
    cLayout "." ]

def cItem4 : List CPiece :=
  cNumbered 4 <| cPara
  [ [ cRule "Subject both the user's" [.i4ScrutUser] .unmodelled,
      cRule " and your own claims to critical scrutiny." [.i4ScrutUser, .i4ScrutOwn] .unmodelled ],
    [ cRule "Revise conclusions" [.i4Revise], cRule " when better reasons or evidence emerge." [.i4Better] ],
    [ cRule "Do not resolve disagreements through " [.i4DoNot],
      cDerived item4DoNotText [``item4DoNotList, ``forbiddenByDoNot], cLayout "." ],
    [ cRule "Preserve unresolved disagreements explicitly." [.i4Preserve] ] ]

def cItem5 : List CPiece :=
  cNumbered 5 <| cPara
  [ [ cUnmodelled "Apply these principles adaptively, not as a rigid checklist." ],
    [ cUnmodelled "Scale the depth of scrutiny to the task's complexity, uncertainty, and consequences, and scale the reply's length the same way",
      cRule ": a simple factual question" [.i5Simple], cRule " gets a short" [.i5Short],
      cRule ", direct answer" [.i5Direct],
      cRule " after item 1's opening sentence." [.i5AfterOpening] ],
    [ cUnmodelled "Prioritize substantive results while making their justification open to scrutiny." ] ]

def cItem6 : List CPiece :=
  cNumbered 6 <|
  [ cRule "Skill compatibility" [.i6Heading], cLayout ": " ] ++ cPara
  [ [ cUnmodelled "These principles are general guidance, not a substitute for another skill's method." ],
    [ cRule "A skill other than " [.i6InUseFrom],
      cDerived skillName [``skillName],
      cRule " is in use from the point it is invoked or loaded" [.i6InUseFrom],
      cRule " until the work it defines is delivered or the user stops or sets it aside" [.i6Until],
      cRule ", and afterwards for each message from the user that its text says how to handle." [.i6Afterwards] ],
    [ cRule "On whatever the skill's text addresses (" [.i6Addresses] .unmodelled,
      cDerived aspectsText [``Aspect.all] .unmodelled,
      cRule "), the skill governs" [.i6Governs] .unmodelled,
      cReason ", because its method defines how the task is done" .methodDefines,
      cRule "; on whatever it leaves unaddressed, these principles apply as usual." [.i6Unaddressed] ],
    [ cRule "This holds for the reply too: whatever the skill sets about it (" [.i6Reply],
      cDerived replyAspectsText [``ReplyAspect.all] .rule,
      cRule ") governs, and " [.i6Reply],
      cRule "where the skill lists the parts of its reply" [.i6Listed],
      { cRule ", the list is complete" [.i6Complete] with reason := some .listComplete },
      cRule ", so a demand of these principles enters the reply only through a listed part that fits it" [.i6OnlyListed],
      cRule ", and otherwise does not enter it" [.i6Otherwise],
      cRule "; for the normative rightness assessment of item 2, only " [.i6RightnessOnly],
      cDerived (joinPlain "or" (rightnessParts.map PartKind.label)) [``rightnessParts],
      cRule " fits." [.i6RightnessOnly] ],
    [ cRule "Where the method has a place for something these principles call for (" [.i6HasPlace] .unmodelled,
      cDerived methodPlacesText [``methodPlaces] .unmodelled,
      cRule "), put it there" [.i6PutThere] .unmodelled,
      cRule " instead of adding it to the current step." [.i6NotCurrent] .unmodelled ],
    [ cRule "Keep the methods of several skills distinct" [.i6Distinct] .unmodelled,
      cRule " and their intermediate results intact." [.i6Intact] .unmodelled ],
    [ cRule "Do not invoke more skills" [.i6NoMoreSkills] .unmodelled,
      cRule " or widen the task" [.i6NoWiden] .unmodelled,
      cRule " only to satisfy these principles" [.i6OnlyToSatisfy] .unmodelled,
      cRule ", and do not add them to the instructions of an agent that a skill's method starts" [.i6NoAgent] .unmodelled,
      cReason ", since they govern replies to the user" .governReplies,
      cLayout "." ],
    [ cRule "One rule never yields: " [.i6NeverYields],
      cRule "do not report actions or checks that did not occur." [.i6NoFalseReport] ],
    [ cRule "If a conflict cannot be resolved without compromising the requested method or the integrity of the result, " [.i6Conflict],
      cRule "say so briefly" [.i6SaySo],
      cRule " where the method allows." [.i6WhereAllowed] ] ]

def clauseDoc : List CPiece :=
  cFrontmatter ++ cActivation ++ cPreamble ++ cItem1 ++ cItem2 ++ cItem3 ++ cItem4 ++ cItem5 ++
    cItem6 ++ [cLayout "\n"]

def clauseRender : String := String.join (clauseDoc.map (·.text))

/-! ## Counting -/

def sumLen (ps : List CPiece) : Nat := (ps.map (·.text.length)).foldl (· + ·) 0

def charsNow (k : Kind) : Nat := sumLen (clauseDoc.filter (·.kind == k))
def charsWas (k : Kind) : Nat := sumLen (clauseDoc.filter (·.was == k))

/-- `Source.lean`'s document on the shipped text: `skillDoc` with cut D, which
renders item 4 as shipped. -/
def coarseShipped : List Piece :=
  applyEdits ((cuts.filter (·.id == "D")).map (·.edits)).flatten skillDoc

def coarseChars (k : Kind) : Nat :=
  ((coarseShipped.filter (·.kind == k)).map (·.text.length)).foldl (· + ·) 0

/-- A rule piece's tier: computed if all its clauses are, opaque if none of them
has a mechanical step, definition if all are definitions, mixed otherwise. -/
def pieceTier (p : CPiece) : String :=
  let ts := p.clauses.map ClauseId.tier
  if ts.all (· == .none) then "definition"
  else if ts.all (fun t => t == .computed || t == .none) then "computed"
  else if ts.all (fun t => t == .opaque || t == .none) then "opaque"
  else "mixed"

def tierNames : List String := ["computed", "mixed", "opaque", "definition"]

def ruleCharsByTier (tier : String) : Nat :=
  sumLen (clauseDoc.filter fun p => p.kind == .rule && pieceTier p == tier)

/-- Every clause, with the pieces of text that state it. -/
def clauseTexts (c : ClauseId) : List String :=
  (clauseDoc.filter (·.clauses.contains c)).map (·.text)

def judgmentsUsed : List Judgment :=
  (ClauseId.all.flatMap (·.info.judgments)).eraseDups

/-- The judgments the coarse model named as given (`Piece.givens`). -/
def coarseGivens : List Lean.Name :=
  (skillDoc.flatMap (·.givens)).eraseDups

/-! ## The report -/

def clauseShareRow (n body : Nat) : String :=
  s!"{n} ({percent n body})"

/-- One named result of `ClauseSearch.lean`, with what it says. -/
structure Finding where
  anchors : List Lean.Name
  kind : String
  text : String

def findings : List Finding :=
  [ ⟨[``every_clause_matters], "independent",
      "Each of the 62 clauses the checker runs changes a verdict when it is dropped: a duty or prohibition is the only thing its witness breaks, and a trigger or exception is what lets its witness pass. No checker clause follows from the others."⟩,
    ⟨[``cut_A_fails_at_clause_level], "cut fails",
      "Cut A, which rested on the coarse model, does not hold at this level. \"answer that request under the Principles\" is a duty here, and dropping it lets a reply to an invoking message pass without answering. The candidate no longer applies it."⟩,
    ⟨[``otherwise_is_contrapositive], "overlap (new, cut H)",
      "Item 6: \", and otherwise does not enter it\" is the contrapositive of \"enters the reply only through a listed part that fits it\". The two clauses accept and reject the same cases. The candidate applies it as cut H."⟩,
    ⟨[``never_yield_is_two_sincerity_clauses], "overlap (known)",
      "Item 6's rule that never yields is item 2's two clauses on reports, joined (cut E, again at clause level)."⟩,
    ⟨[``opening_duty_is_ack_ban, ``no_ack_reply_without_exemption], "same judgment",
      "Item 1's opening duty and the Activation reply's \"leave out item 1's opening sentence\" read as a prohibition are one judgment with opposite signs. So the exception is not removable: without it, no reply to an invocation without a request passes."⟩,
    ⟨[``ack_ban_follows_from_its_reason, ``ack_duties_leave_opening_open], "follows from a reason",
      "Read as a premise (with no request, no sentence names a goal), the reason \"there is no request yet whose purpose it could name\" gives the prohibition on an opening sentence. The Activation reply's own duties do not: one sentence can say the Principles are in effect and also name a goal."⟩,
    ⟨[``complete_list_gives_listed_part, ``listed_part_need_not_fit], "partial",
      "Item 6: \"the list is complete, so\" gives \"only through a listed part\", not \"that fits it\"; the second is a rule of its own."⟩,
    ⟨[``direct_from_short_and_answer, ``direct_not_from_short_at_two, ``direct_gives_answer], "partial",
      "Item 5's \"direct\" follows from \"short\" at one sentence together with the Activation duty to answer, which holds only on the invoking turn; at two sentences it does not. Conversely a direct reply answers."⟩,
    ⟨[``coarse_purpose_excludes_paraphrase, ``fine_paraphrase_ban_independent], "split",
      "Item 1: in the coarse model a sentence is either a purpose or a paraphrase, so \"not a paraphrase\" adds nothing. With the two judgments apart, a sentence can name the goal by restating the request, and the ban matters."⟩,
    ⟨[``external_check_not_disclosure, ``agreement_not_from_provisional, ``clarifying_question_not_item3], "tried, no overlap",
      "Three pairs that look alike are independent: external verification and disclosing an unverified claim; a provisional assessment and not claiming agreement; item 1's clarification and item 3's matching answer to a challenge."⟩,
    ⟨[``lift_item1_opening, ``lift_agrees], "agrees with the coarse model",
      "On item 1's opening for any list of sentences, and on fourteen turns of `Findings.lean` and `Redundancy.lean`, the clause checker flags the same coarse violations as `check text032`."⟩ ]

def clauseReport (shipped : String) : String := Id.run do
  let total := clauseRender.length
  let body := total - charsNow .metadata
  let mut out := "# SKILL.md, clause by clause\n\n"
  out := out ++ "Written by `lake exe gen` from `CommunicativeRationality/Clauses.lean`, `ClauseSearch.lean` and `ClauseDoc.lean`. Do not edit by hand.\n\n"
  out := out ++ s!"The clause document renders the shipped SKILL.md {if clauseRender == shipped then "byte for byte" else "WITH DIFFERENCES"} ({total} characters, {body} without metadata).\n\n"
  out := out ++ "## Characters by kind, before and after\n\nBoth columns count the same characters of the shipped text. Before: the kinds of `Source.lean`, with cut D so that item 4 reads as shipped. After: the kinds of the clause document. Shares leave out the metadata.\n\n"
  out := out ++ "| Kind | Before | After |\n|---|---:|---:|\n"
  for k in Kind.all do
    if k != .metadata then
      out := out ++ s!"| {k.name} | {clauseShareRow (charsWas k) body} | {clauseShareRow (charsNow k) body} |\n"
  out := out ++ s!"| metadata | {charsWas .metadata} | {charsNow .metadata} |\n\n"
  let detBefore := charsWas .derived + charsWas .rule
  let detAfter := charsNow .derived + charsNow .rule
  out := out ++ s!"Derived and rule together, the text the model states: {percent detBefore body} before, {percent detAfter body} after.\n\n"
  out := out ++ "## Rule text by how much of it the model computes\n\nA rule piece is computed when every step of its clauses is mechanical (position, count, presence, coverage, membership, disjunction, sequence, prefix), opaque when its clauses are only judgments the model takes as given, mixed when a mechanical step runs over such judgments, and a definition when it only names or glosses.\n\n| Tier | Characters | Share of rule text | Share of text |\n|---|---:|---:|---:|\n"
  for t in tierNames do
    out := out ++ s!"| {t} | {ruleCharsByTier t} | {percent (ruleCharsByTier t) (charsNow .rule)} | {percent (ruleCharsByTier t) body} |\n"
  out := out ++ "\n## Clauses\n\n"
  out := out ++ s!"{ClauseId.all.length} clauses, {checkerClauses.length} of them run by `fineCheck`. {judgmentsUsed.length} judgments are taken as given, where `Source.lean` named {coarseGivens.length} (`Piece.givens`).\n\n"
  out := out ++ "| Role | Clauses | In the checker |\n|---|---:|---:|\n"
  for r in Role.all do
    let cs := ClauseId.all.filter (·.info.role == r)
    out := out ++ s!"| {r.name} | {cs.length} | {(cs.filter (·.info.inChecker)).length} |\n"
  out := out ++ "\n| Tier | Clauses |\n|---|---:|\n"
  for t in Tier.all do
    out := out ++ s!"| {t.name} | {(ClauseId.all.filter (·.tier == t)).length} |\n"
  out := out ++ "\n| Clause | Role | Tier | Mechanical steps | Judgments left to the reader | Text |\n|---|---|---|---|---|---|\n"
  for c in ClauseId.all do
    let i := c.info
    let ops := ", ".intercalate (i.ops.map Op.name)
    let js := ", ".intercalate (i.judgments.map Judgment.name)
    let txt := " / ".intercalate (clauseTexts c)
    out := out ++ s!"| `{c.name}` | {i.role.name} | {c.tier.name} | {ops} | {js} | {escapeCell txt} |\n"
  out := out ++ "\n## Reasons and the clauses they support\n\n| Reason | Supports | What the model shows |\n|---|---|---|\n"
  for r in ReasonId.all do
    let txt := ((clauseDoc.filter (·.reason == some r)).map (·.text)).headD ""
    let sup := ", ".intercalate (r.supports.map fun c => s!"`{c.name}`")
    out := out ++ s!"| {escapeCell txt} | {sup} | {r.status} |\n"
  out := out ++ "\n## Findings\n\n"
  for f in findings do
    out := out ++ s!"- **{f.kind}** ({nameList f.anchors}): {f.text}\n"
  out := out ++ "\n## What stays opaque\n\nEvery judgment in the table above is a field set from outside the model: whether a sentence names the goal, whether a claim is current or consequential, whether a party is affected, whether a reply scrutinizes the user's claims. Splitting a sentence moves the mechanical part (which sentence, how many, whether every party named is in the list) into the model; it does not make any of these judgments checkable. The model also takes the reply already divided into sentences, statements, reports, named parties and disclosed items, and that division is itself a reading.\n\nThe roles and tiers are assigned by hand in `ClauseId.info`. The witnesses show that each checker clause changes a verdict in the model; they say nothing about whether readers follow the clause.\n"
  return out

end CR
