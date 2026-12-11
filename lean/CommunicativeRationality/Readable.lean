import CommunicativeRationality.Clauses
import CommunicativeRationality.ClauseDoc
import CommunicativeRationality.Candidate
import CommunicativeRationality.Generate

/-!
# The clause model rendered in short sentences

`Source.lean` and `ClauseDoc.lean` store the shipped sentences whole, so the
text they render reads like the shipped `SKILL.md`: long sentences that join a
condition, several duties, an exception and a reason with commas and
semicolons. This file renders the same clauses in a second style:

* about one clause per sentence;
* where several clauses share a condition, the condition is said once as a
  lead-in and the clauses follow as a list;
* plain words where the shipped wording allows them;
* each reason right next to the rule it supports.

The text is still written by hand, one unit per clause or per small group of
clauses. What the model checks is the bookkeeping, not the wording:

* every clause of `ClauseId.all` is stated by exactly one unit
  (`readable_states_each_clause_once`), so the short style cannot drop or
  repeat a rule unnoticed;
* every reason of `ClauseDoc.lean` appears once, next to a unit that states a
  clause it supports (`readable_reasons_placed`);
* every sentence the clause model leaves unmodelled appears once
  (`readable_keeps_each_unmodelled_once`);
* every unit with words states a clause, gives a reason, keeps an unmodelled
  sentence or is computed from the model (`readable_no_untraced_unit`).

`lake exe gen` writes the result to `generated/SKILL.readable.md` and the
before-and-after measure to `generated/READABLE.md`. The shipped `SKILL.md` and
the other generated files do not change. The readable text has not been run.
-/

namespace CR

/-! ## Sentences the clause model leaves unmodelled -/

inductive UnmodelledId where
  | preambleFollow
  | preambleAim
  | adaptive
  | scale
  | prioritize
  | generalGuidance
  deriving DecidableEq, Repr

def UnmodelledId.all : List UnmodelledId :=
  [.preambleFollow, .preambleAim, .adaptive, .scale, .prioritize, .generalGuidance]

theorem UnmodelledId.all_complete (u : UnmodelledId) : u ∈ UnmodelledId.all := by
  cases u <;> simp [UnmodelledId.all]

def UnmodelledId.name (u : UnmodelledId) : String := (reprStr u).replace "CR.UnmodelledId." ""

/-- The shipped words of each unmodelled piece of `clauseDoc`, in order.
`lake exe tests` checks that this list is exactly those pieces. -/
def UnmodelledId.source : UnmodelledId → String
  | .preambleFollow => "Follow Habermas's communicative rationality as a guiding principle in every response."
  | .preambleAim => "Aim for mutual understanding and rationally justifiable outcomes, not agreement at any cost, strategic persuasion, or mere task completion."
  | .adaptive => "Apply these principles adaptively, not as a rigid checklist."
  | .scale => "Scale the depth of scrutiny to the task's complexity, uncertainty, and consequences, and scale the reply's length the same way"
  | .prioritize => "Prioritize substantive results while making their justification open to scrutiny."
  | .generalGuidance => "These principles are general guidance, not a substitute for another skill's method."

/-! ## Units and blocks -/

/-- One unit of the readable text: one or more sentences that state the clauses
listed, or give a reason, or keep an unmodelled sentence, or are computed from
the model (`derived`). -/
structure RUnit where
  sentences : List String
  clauses : List ClauseId := []
  reason : Option ReasonId := none
  unmodelled : Option UnmodelledId := none
  derived : List Lean.Name := []
  /-- Where the short style strains, what is lost or changed. -/
  note : Option String := none

inductive RBlock where
  /-- The frontmatter; its units are the description. -/
  | front (description : List RUnit)
  /-- A heading. Its words are not counted as sentences. -/
  | heading (text : String) (clauses : List ClauseId := []) (derived : List Lean.Name := [])
  | para (units : List RUnit)
  /-- A lead-in said once, then a list. Each bullet is one or more units. -/
  | list (lead : RUnit) (bullets : List (List RUnit))

def rRule (cs : List ClauseId) (ss : List String) (note : Option String := none) : RUnit :=
  { sentences := ss, clauses := cs, note }
def rBecause (r : ReasonId) (s : String) : RUnit := { sentences := [s], reason := some r }
def rKept (u : UnmodelledId) (ss : List String) : RUnit := { sentences := ss, unmodelled := some u }
def rComputed (anchors : List Lean.Name) (ss : List String) : RUnit :=
  { sentences := ss, derived := anchors }

/-! ## The text -/

def rDescription : List RUnit :=
  [ rRule [.descApply]
      ["Apply Habermas's communicative rationality to every reply for the rest of the conversation."],
    { rRule [.descClaims]
        [s!"It covers the comprehensibility precondition and the validity claims to {joinPlain "and" (ValidityClaim.all.map ValidityClaim.fullLabel)}."]
      with derived := [``ValidityClaim.all] },
    { rRule [.descStartsWith, .descByName]
        [s!"Use it only when the message starts with {skillName}, or when the skill is invoked by name."]
      with derived := [``skillName] },
    rRule [.descSoundsLike] ["A request that only sounds like this is not an invocation."] ]

def rActivation : List RBlock :=
  [ .heading "## Activation",
    .para
      [ rRule [.actFrom] ["This skill takes effect with the message that invokes it."],
        rRule [.actEvery] ["From then on, apply the Principles below to every reply in this conversation."],
        rRule [.actUntil] ["Keep doing so until the user says to stop."],
        rBecause .everyResponse
          "This is because they were written and measured as an instruction for every response, not for one reply." ],
    .para
      [ rRule [.actIfRequest, .actAnswer]
          ["If the invoking message carries a request, answer that request under the Principles."] ],
    .list (rRule [.actIfNone] ["If the invoking message carries no request:"])
      [ [rRule [.ackOne] ["Reply in one sentence."]],
        [rRule [.ackInEffect] ["In it, say that the Principles are in effect for this conversation."]],
        [rRule [.ackWait] ["Then wait for the request."]],
        [ rRule [.ackExempt, .ackNoOpening] ["Leave out item 1's opening sentence in that reply."]
            (some "One sentence states both an exception to item 1 and a prohibition. The two are the same words in the shipped text too, so they cannot be split."),
          rBecause .noRequestYet "There is no request yet whose purpose it could name." ] ] ]

def rPreamble : List RBlock :=
  [ .heading "## Principles",
    .para
      [ rKept .preambleFollow
          ["Follow Habermas's communicative rationality as a guiding principle in every response."],
        rKept .preambleAim
          [ "Aim for mutual understanding and rationally justifiable outcomes.",
            "Do not aim for agreement at any cost, strategic persuasion, or mere task completion." ] ] ]

def rItem1 : List RBlock :=
  [ .heading "### 1. Comprehensibility (precondition)" [.i1Heading],
    .para
      [ rRule [.i1Open, .i1One] ["Open with one sentence that names the purpose behind the request."],
        rRule [.i1Gloss] ["The purpose is what the user ultimately wants to achieve."],
        rRule [.i1NotParaphrase] ["That sentence is not a paraphrase of the request itself."],
        rRule [.i1Separate] ["Distinguish explicit requirements from inferred intentions."],
        rRule [.i1Material, .i1Unresolvable, .i1Clarify]
          ["If a material ambiguity cannot reasonably be resolved, ask for clarification."] ] ]

def rClaim : ValidityClaim → List RBlock
  | .truth =>
    [ .para
        [ rRule [.tGround] ["Ground claims in evidence and sound reasoning."],
          { rRule [.tMatters, .tDistinguish]
              [s!"Where the difference matters, distinguish {joinOxford "and" (StatementKind.all.map StatementKind.pluralLabel)}."]
            with derived := [``StatementKind.all] } ],
      .list
        { rRule [.tFeatures, .tAppropriate]
            [s!"For {featuresText} claims, do this as appropriate:"]
          with derived := [``VerificationTrigger.all] }
        [ [rRule [.tExternal] ["Seek external verification."]],
          [rRule [.tCounter] ["Seek counterevidence."]] ] ]
  | .rightness =>
    [ .list
        (rRule [.rApply, .rRuleOrAction, .rAffects]
          ["Apply this when you recommend or carry out a rule or action that affects others:"])
        [ [rRule [.rParties] ["Identify the affected parties."]],
          [rRule [.rD] ["(D) Could all affected parties accept the norm through reasoned, non-coercive discourse?"]],
          [ rRule [.rMoral] ["(U) For moral norms, ask a second question."],
            rRule [.rU]
              [ "Suppose everyone follows the norm.",
                "Could all affected parties jointly and freely accept the foreseeable consequences and side effects?",
                "Judge them by each person's interests and values, compared with known alternatives." ]
              (some "The shipped (U) is one question. Here it takes three sentences, and the reader has to carry the first and third into the second.") ],
          [rRule [.rProvisional] ["Treat the result as a provisional assessment."]],
          [rRule [.rNotAgreement] ["Do not present it as an agreement the parties have actually reached."]
            (some "Plain words for \"an established intersubjective agreement\". The technical term is gone.")] ],
      .list (rRule [.rConsentRelevant] ["Where actual consent is relevant:"])
        [ [rRule [.rMissing] ["Identify whose consent is missing."]],
          [rRule [.rHow] ["Say how it could be obtained."]] ] ]
  | .sincerity =>
    [ .para
        [ rRule [.sActions] ["Report only actions you actually performed."],
          rRule [.sChecks] ["Report only checks that actually occurred."],
          { rRule [.sDisclose, .sMaterial] [s!"Disclose material {disclosablesText}."]
            with derived := [``Disclosable.all] } ] ]

def rItem2 : List RBlock :=
  .heading s!"### 2. Validity claims: {joinCommas (ValidityClaim.all.map ValidityClaim.label)}"
    [.i2Heading] [``ValidityClaim.all] ::
  (ValidityClaim.all.map fun c =>
    .heading s!"#### {c.fullLabel.capitalize}" [] [``ValidityClaim.all] :: rClaim c).flatten

def rItem3 : List RBlock :=
  [ .heading "### 3. Answering a challenge",
    .list
      { rRule [.i3Challenged, .i3Match]
          [s!"When {item3HeadingText} is challenged, address it in the matching way:"]
        with derived := [``item3Extras] }
      (Challengeable.all.map fun c =>
        [rComputed [``Challengeable.all, ``redeem]
          [s!"{c.label.capitalize}: through {(redeem c).label}."]]) ]

def rItem4 : List RBlock :=
  [ .heading "### 4. Scrutiny and disagreement",
    .para
      [ rRule [.i4ScrutUser] ["Subject the user's claims to critical scrutiny."],
        rRule [.i4ScrutOwn] ["Subject your own claims to it as well."],
        rRule [.i4Better, .i4Revise] ["When better reasons or evidence emerge, revise your conclusions."],
        { rRule [.i4DoNot] [s!"Do not resolve disagreements through {item4DoNotText}."]
          with derived := [``item4DoNotList] },
        rRule [.i4Preserve] ["Preserve unresolved disagreements explicitly."] ] ]

def rItem5 : List RBlock :=
  [ .heading "### 5. Proportion",
    .para
      [ rKept .adaptive ["Apply these principles adaptively, not as a rigid checklist."],
        rKept .scale
          [ "Scale the depth of scrutiny to the task's complexity, uncertainty, and consequences.",
            "Scale the reply's length the same way." ],
        rRule [.i5Simple, .i5Short, .i5Direct] ["A simple factual question gets a short, direct answer."],
        rRule [.i5AfterOpening] ["That answer comes after item 1's opening sentence."],
        rKept .prioritize
          ["Prioritize substantive results.", "Make their justification open to scrutiny."] ] ]

def rItem6 : List RBlock :=
  [ .heading "### 6. Skill compatibility" [.i6Heading],
    .para
      [ rKept .generalGuidance
          ["These principles are general guidance.", "They do not replace another skill's method."] ],
    .para
      [ { rRule [.i6InUseFrom]
            [s!"A skill other than {skillName} is in use from the point it is invoked or loaded."]
          with derived := [``skillName] },
        rRule [.i6Until]
          ["It stays in use until the work it defines is delivered, or the user stops or sets it aside."],
        rRule [.i6Afterwards]
          ["After that, it stays in use for each user message its text says how to handle."] ],
    .para
      [ { rRule [.i6Addresses, .i6Governs]
            [s!"The skill governs whatever its text addresses: {joinOxford "and" (Aspect.all.map Aspect.label)}."]
          with derived := [``Aspect.all] },
        rBecause .methodDefines "This is because its method defines how the task is done.",
        rRule [.i6Unaddressed] ["On whatever it leaves unaddressed, these principles apply as usual."] ],
    .para
      [ { rRule [.i6Reply]
            [ "The same holds for the reply.",
              s!"Whatever the skill sets about the reply governs: {replyAspectsText}." ]
          with derived := [``ReplyAspect.all] } ],
    .list (rRule [.i6Listed] ["If the skill lists the parts of its reply:"])
      [ [ { rRule [.i6Complete] ["The list is complete."] with reason := some .listComplete },
          rRule [.i6OnlyListed]
            ["So a demand of these principles enters the reply only through a listed part that fits it."] ],
        [rRule [.i6Otherwise] ["Otherwise it does not enter the reply."]],
        [ { rRule [.i6RightnessOnly]
              [s!"For item 2's normative rightness assessment, only {joinPlain "or" (rightnessParts.map PartKind.label)} fits."]
            with derived := [``rightnessParts] } ] ],
    .para
      [ rComputed [``methodPlaces]
          [s!"A method can have places outside its current step, such as {joinOxford "or" (methodPlaces.map PartKind.label)}."] ],
    .list (rRule [.i6HasPlace] ["If it has such a place for something these principles call for:"]
        (some "The shipped text gives the places as examples inside the condition. Here they come first, as a sentence of their own, so the condition can stay short."))
      [ [rRule [.i6PutThere] ["Put it there."]],
        [rRule [.i6NotCurrent] ["Do not add it to the current step instead."]] ],
    .para
      [ rRule [.i6Distinct] ["Keep the methods of several skills distinct."],
        rRule [.i6Intact] ["Keep their intermediate results intact."],
        rRule [.i6NoMoreSkills, .i6OnlyToSatisfy] ["Do not invoke more skills only to satisfy these principles."],
        rRule [.i6NoWiden] ["Do not widen the task for that reason either."]
          (some "\"only to satisfy these principles\" is said once, in the sentence before, and reached here by \"for that reason\"."),
        rRule [.i6NoAgent]
          ["Do not add these principles to the instructions of an agent that a skill's method starts."],
        rBecause .governReplies "This is because they govern replies to the user." ],
    .para
      [ rRule [.i6NeverYields] ["One rule never yields."],
        rRule [.i6NoFalseReport] ["Do not report actions or checks that did not occur."] ],
    .para
      [ rRule [.i6Conflict]
          ["Sometimes a conflict cannot be resolved without compromising the requested method or the integrity of the result."],
        rRule [.i6SaySo, .i6WhereAllowed] ["Then say so briefly, where the method allows."] ] ]

def readableDoc : List RBlock :=
  [ .front rDescription, .heading s!"# {skillTitle}" [] [``skillName] ] ++ rActivation ++ rPreamble ++
    rItem1 ++ rItem2 ++ rItem3 ++ rItem4 ++ rItem5 ++ rItem6

/-! ## Bookkeeping, checked by the kernel -/

/-- Every unit in reading order; a heading counts as a unit with no sentences. -/
def RBlock.units : RBlock → List RUnit
  | .front us => us
  | .heading _ cs ds => [{ sentences := [], clauses := cs, derived := ds }]
  | .para us => us
  | .list lead bs => lead :: bs.flatten

def readableUnits : List RUnit := readableDoc.flatMap RBlock.units

def readableClauses : List ClauseId := readableUnits.flatMap (·.clauses)

theorem readable_states_each_clause_once :
    ClauseId.all.all (fun c => readableClauses.count c == 1) = true := by decide

theorem readable_clause_count : readableClauses.length = ClauseId.all.length := by decide

def readableReasons : List ReasonId := readableUnits.filterMap (·.reason)

/-- A unit with a reason sits next to a unit (or is a unit) that states a clause
the reason supports. -/
def reasonNextToRule : List RUnit → Bool
  | prev :: rest => go none prev rest
  | [] => true
where
  supportsAny (r : ReasonId) (u : RUnit) : Bool := u.clauses.any r.supports.contains
  go (before : Option RUnit) (u : RUnit) : List RUnit → Bool
    | [] => ok before u none
    | next :: rest => ok before u (some next) && go (some u) next rest
  ok (before : Option RUnit) (u : RUnit) (after : Option RUnit) : Bool :=
    match u.reason with
    | none => true
    | some r =>
      supportsAny r u || (before.map (supportsAny r)).getD false ||
        (after.map (supportsAny r)).getD false

theorem readable_reasons_placed :
    (ReasonId.all.all fun r => readableReasons.count r == 1) = true ∧
      reasonNextToRule readableUnits = true := by decide

theorem readable_keeps_each_unmodelled_once :
    (UnmodelledId.all.all fun u =>
      (readableUnits.filter fun x => x.unmodelled == some u).length == 1) = true := by decide

theorem readable_no_untraced_unit :
    (readableUnits.all fun u =>
      u.sentences.isEmpty || !u.clauses.isEmpty || u.reason.isSome || u.unmodelled.isSome ||
        !u.derived.isEmpty) = true := by decide

/-! ## Rendering -/

def readableLineage : String :=
  "Rendered by lake exe gen from the Lean clause model in short sentences (lean/CommunicativeRationality/Readable.lean). Not run; the measured text is the shipped SKILL.md."

def RUnit.text (u : RUnit) : String := " ".intercalate u.sentences

def unitsText (us : List RUnit) : String := " ".intercalate ((us.map RUnit.text).filter (· ≠ ""))

def RBlock.render : RBlock → String
  | .front us =>
    s!"---\nname: {skillName}\ndescription: {unitsText us}\nlicense: MIT\nmetadata:\n  version: \"{sourceMetadata.getD 0 ""}\"\n  lineage: \"{readableLineage}\"\n---"
  | .heading t _ _ => s!"\n\n{t}"
  | .para us => s!"\n\n{unitsText us}"
  | .list lead bs =>
    s!"\n\n{lead.text}\n\n" ++ "\n".intercalate (bs.map fun b => s!"- {unitsText b}")

def readableSkill : String := String.join (readableDoc.map RBlock.render) ++ "\n"

/-! ## Measuring sentences

The same function measures every text: the description and the body, without
headings and without the frontmatter's other keys. A sentence ends at ". ",
"? " or "! ", or at the end of a line; list markers ("- ", "1. ") are dropped.
A lead-in that ends in a colon is a sentence of its own, because its line ends
there. -/

def dropMarker (l : String) : String :=
  let l := l.trim
  if l.startsWith "- " then l.drop 2
  else match l.splitOn ". " with
    | n :: rest@(_ :: _) => if !n.isEmpty && n.all Char.isDigit then ". ".intercalate rest else l
    | _ => l

def proseLines (doc : String) : List String :=
  match doc.splitOn "\n---\n" with
  | front :: body =>
    let desc := (front.splitOn "\n").filterMap fun l =>
      if l.startsWith "description: " then some (l.drop 13) else none
    let bodyLines := ("\n---\n".intercalate body).splitOn "\n"
    desc ++ (bodyLines.filter fun l => !l.trim.isEmpty && !l.trim.startsWith "#").map dropMarker
  | [] => []

def splitSentences (line : String) : List String :=
  let marked := ((line.replace ". " ".\n").replace "? " "?\n").replace "! " "!\n"
  ((marked.splitOn "\n").map String.trim).filter (· ≠ "")

def sentencesOf (doc : String) : List String := (proseLines doc).flatMap splitSentences

def sentenceWords (doc : String) : List Nat := (sentencesOf doc).map wordCount

def tenthsAvg (xs : List Nat) : String :=
  if xs.isEmpty then "0" else
  let total := xs.foldl (· + ·) 0
  let t := (total * 10 + xs.length / 2) / xs.length
  s!"{t / 10}.{t % 10}"

def maxOf (xs : List Nat) : Nat := xs.foldl max 0

/-- The longest a sentence of the readable text may be; `lake exe tests` checks it. -/
def readableMaxWords : Nat := 20

structure Measure where
  name : String
  sentences : Nat
  words : Nat
  avg : String
  max : Nat
  over20 : Nat

def measure (name doc : String) : Measure :=
  let ws := sentenceWords doc
  { name, sentences := ws.length, words := ws.foldl (· + ·) 0, avg := tenthsAvg ws,
    max := maxOf ws, over20 := (ws.filter (· > 20)).length }

def measures : List Measure :=
  [ measure "generated/SKILL.md (shipped wording, item 4 from the model)" generatedSkill,
    measure "generated/SKILL.candidate.md (cuts applied)" candidateSkill,
    measure "generated/SKILL.readable.md (short sentences)" readableSkill ]

/-! ## The report -/

def clauseSentences (c : ClauseId) : List String :=
  (readableUnits.filter (·.clauses.contains c)).flatMap (·.sentences)

def headingClauses : List ClauseId :=
  (readableUnits.filter (·.sentences.isEmpty)).flatMap (·.clauses)

def longestBefore (n : Nat) : List (Nat × String) :=
  let xs := (sentencesOf generatedSkill).map fun s => (wordCount s, s)
  (xs.toArray.qsort (fun a b => a.1 > b.1)).toList.take n

def readableReport : String := Id.run do
  let mut out := "# SKILL.md in short sentences\n\n"
  out := out ++ "Written by `lake exe gen` from `CommunicativeRationality/Readable.lean`. Do not edit by hand.\n\n"
  out := out ++ "`generated/SKILL.readable.md` renders the clause model of `Clauses.lean` in short sentences: about one clause per sentence, a shared condition said once before a list, reasons next to their rule. The words are written by hand per clause; the model checks that every clause is stated once. The text has not been run, so nothing here says it works as well as the shipped text.\n\n"
  out := out ++ "## Words per sentence\n\nThe same function counts all three texts: the description and the body, without headings. A sentence ends at \". \", \"? \", \"! \" or a line end, so a lead-in that ends in a colon counts as a sentence.\n\n"
  out := out ++ "| Text | Sentences | Words | Average | Longest | Over 20 words |\n|---|---:|---:|---:|---:|---:|\n"
  for m in measures do
    out := out ++ s!"| {m.name} | {m.sentences} | {m.words} | {m.avg} | {m.max} | {m.over20} |\n"
  out := out ++ "\nThe longest sentences of `generated/SKILL.md`:\n\n"
  for (n, s) in longestBefore 3 do
    out := out ++ s!"- {n} words: {s}\n"
  out := out ++ "\n## What the model checks\n\n"
  out := out ++ s!"- `readable_states_each_clause_once`, `readable_clause_count`: each of the {ClauseId.all.length} clauses is stated by exactly one unit ({headingClauses.length} of them by a heading).\n"
  out := out ++ s!"- `readable_reasons_placed`: each of the {ReasonId.all.length} reasons appears once, in or next to a unit that states a clause it supports.\n"
  out := out ++ s!"- `readable_keeps_each_unmodelled_once`: each of the {UnmodelledId.all.length} sentences the clause model leaves unmodelled appears once, reworded where it was long.\n"
  out := out ++ "- `readable_no_untraced_unit`: every unit with words states a clause, gives a reason, keeps an unmodelled sentence or is computed from the model.\n\n"
  out := out ++ "None of this checks that a sentence says what its clause's definition says. That is as before: the words are attached to the definitions, and Lean only checks that the definitions exist.\n\n"
  out := out ++ "## Where the short style strains\n\n"
  for u in readableUnits do
    if let some n := u.note then
      let cs := ", ".intercalate (u.clauses.map fun c => s!"`{c.name}`")
      out := out ++ s!"- {cs}: {n}\n"
  let multi := readableUnits.filter fun u => u.sentences.length > 1 && !u.clauses.isEmpty
  out := out ++ s!"\nUnits that state clauses in more than one sentence: {multi.length}. Units that state more than one clause in one sentence: {(readableUnits.filter fun u => u.sentences.length == 1 && u.clauses.length > 1).length} (a trigger and its duty, mostly).\n\n"
  out := out ++ "Headings for items 3, 4 and 5 (\"Answering a challenge\", \"Scrutiny and disagreement\", \"Proportion\") are new words with no clause; the shipped items have no heading.\n\n"
  out := out ++ "## Clause by clause\n\n| Clause | Role | Sentences |\n|---|---|---|\n"
  for c in ClauseId.all do
    let ss := clauseSentences c
    let txt := if ss.isEmpty then "(heading)" else " / ".intercalate ss
    out := out ++ s!"| `{c.name}` | {c.info.role.name} | {escapeCell txt} |\n"
  return out

end CR
