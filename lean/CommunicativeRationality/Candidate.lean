import CommunicativeRationality.Source
import CommunicativeRationality.Generate
import CommunicativeRationality.Redundancy
import CommunicativeRationality.ClauseSearch

/-!
# A shorter candidate text, from the cuts the model proves

`candidateDoc` is `skillDoc` with the edits of each `Cut` applied. Each cut is
anchored to the theorem in `Redundancy.lean` that shows the words it removes
say nothing the rest of the model does not already say. Where a replacement
can be computed from the model, it is; otherwise it is hand-written and the cut
says so.

`lake exe gen` writes the result to `generated/SKILL.candidate.md` and a report
to `generated/CANDIDATE.md`. Neither is shipped and neither was run.
-/

namespace CR

structure Edit where
  /-- The exact text of one piece of `skillDoc`. -/
  original : String
  /-- Its replacement; `""` removes the piece and the space that follows it. -/
  replacement : String
  deriving Inhabited

structure Cut where
  id : String
  /-- Where in the text. -/
  place : String
  /-- The theorems the cut rests on; the build fails if one is renamed. -/
  anchors : List Lean.Name
  edits : List Edit
  /-- What the theorem shows, and what it rests on. -/
  why : String
  /-- Whether the words cut were in a text that was run, and where. -/
  measured : String
  /-- Whether the replacement is computed from the model. -/
  computed : Bool := false

/-- Item 6's clause on listed parts, which cut F capitalizes. -/
def item6ListClause : String :=
  "where the skill lists the parts of its reply, the list is complete, so a demand of these principles enters the reply only through a listed part that fits it, and otherwise does not enter it"

/-- Item 6's clause on listed parts without its last words, which cut H removes. -/
def item6ListClauseH : String :=
  item6ListClause.replace ", and otherwise does not enter it" ""

def cuts : List Cut :=
  [ { id := "B", place := "Item 2, heading",
      anchors := [``item2_parenthetical_repeats_bullets, ``ValidityClaim.all_complete],
      edits := [⟨"Validity claims (", "Validity claims"⟩,
        ⟨joinCommas (ValidityClaim.all.map ValidityClaim.label), ""⟩, ⟨"):", ":"⟩],
      why := "The three bullets name the same claims in the same order; both come from `ValidityClaim.all`. A fact about the layout.",
      measured := "Added in the measured revision 2-revised.txt to fix the count of validity claims (2026-12-10-preference-form); in every run since.",
      computed := true },
    { id := "C", place := "Item 3, heading",
      anchors := [``item3_heading_is_list_domain, ``item3_heading_032_covers_its_list],
      edits := [⟨"When ", ""⟩, ⟨item3HeadingText, ""⟩,
        ⟨" is challenged, address it in the matching way: ", "Address each challenge in the matching way: "⟩],
      why := "The heading names exactly what the list pairs with a way of addressing it, so the list carries the enumeration. The new opening words are hand-written.",
      measured := "\"When a validity claim is challenged\" was in every run; 0.3.2's \"comprehensibility or\" was not run (2026-12-11-lean-conflicts)." },
    { id := "D", place := "Item 4, the forbidden ends",
      anchors := [``item4_split, ``item4_preserve_covers_dropped],
      edits := [⟨item4ForbiddenText, joinPlain "or" (item4DoNotList.map Resolution.label)⟩],
      why := "The generator renders all three ends the model forbids; the third is already forbidden by \"Preserve unresolved disagreements explicitly\". Rendering only what the first sentence alone forbids gives the shipped wording back, so this cut removes the generator's addition, not shipped words.",
      measured := "The result equals the shipped, measured wording.",
      computed := true },
    { id := "E", place := "Item 6, the rule that never yields",
      anchors := [``never_yield_is_item2_sincerity, ``never_yield_keeps_format],
      edits := [⟨"One rule never yields: do not report actions or checks that did not occur.",
        "Item 2's rule on reporting actions and checks never yields."⟩],
      why := "The rule is item 2's sincerity rule on reports, item for item. Item 6 needs only to say that it never yields. The new sentence is hand-written.",
      measured := "In item 6 since 0.2.0, in every item 6 run (2026-12-10-skill-compatibility, 2026-12-10-clause6-revised). A shorter wording of it was run in 0.2.1 and not adopted (2026-12-10-v0.2.1-concise)." },
    { id := "F", place := "Item 6, the clause on the reply",
      anchors := [``reply_clause_follows],
      edits := [⟨"This holds for the reply too: whatever the skill sets about it (its parts, their order, its opening, its length) governs, and ", ""⟩,
        ⟨item6ListClause, item6ListClause.capitalize⟩],
      why := "Follows from \"the skill governs\" whatever its text addresses, which lists output format, if output format covers the reply's parts, order, opening and length. That reading is a definition in the model (`ReplyAspect.aspect`).",
      measured := "From the outside proposal for item 6; kept in the revision run as a whole in 2026-12-10-clause6-revised. No run removed it." },
    { id := "G", place := "Item 6, what a skill leaves unaddressed",
      anchors := [``unaddressed_clause_follows],
      edits := [⟨"; on whatever it leaves unaddressed, these principles apply as usual.", "."⟩],
      why := "Follows from Activation, which applies the Principles to every reply, if item 6's \"the skill governs\" is the only exception. That reading is a definition in the model (`principlesApply`). Without the clause a reader could take a skill in use as setting the Principles aside altogether; the model cannot express that reading.",
      measured := "From the outside proposal for item 6; kept in the revision run as a whole in 2026-12-10-clause6-revised. No run removed it." },
    { id := "H", place := "Item 6, the clause on listed parts",
      anchors := [``otherwise_is_contrapositive],
      edits := [⟨item6ListClause.capitalize, item6ListClauseH.capitalize⟩],
      why := "\", and otherwise does not enter it\" is the contrapositive of \"enters the reply only through a listed part that fits it\": the two clauses accept and reject the same cases (`ClauseSearch.lean`). The text never says that a demand that fits a listed part must enter the reply, so the cut loses no such rule. Applied to the clause as cut F leaves it.",
      measured := "From the outside proposal for item 6; kept in the revision run as a whole in 2026-12-10-clause6-revised. No run removed it." } ]

/-- The frontmatter of the candidate says what it is, so that it cannot pass
for the shipped skill. Not a cut. -/
def candidateMetadataEdits : List Edit :=
  [ ⟨"0.3.2", "0.3.2-candidate"⟩,
    ⟨"The Principles section is, word for word, the text in docs/evals/2026-12-11-lean-conflicts/texts/principles-0.3.2.txt. Items 1-5 were measured as an account preference and as a loaded skill (docs/evals); item 6 was measured with three method skills from other plugins (2026-12-10-skill-compatibility), and its 0.3.0 wording against 0.2.0, in one second turn and with a subagent (2026-12-10-clause6-revised); 0.3.1 changes one word of item 6 (binds to governs), reviewed but not run (2026-12-11-item6-governs); 0.3.2 adds a few words to items 3 and 5 and one clause to the Activation section so that three conflicts a Lean 4 model found no longer arise in that model, not run (2026-12-11-lean-conflicts). The Activation section is an addition for the skill form.",
     "Candidate, not shipped and not run. Generated by lake exe gen from lean/CommunicativeRationality/Candidate.lean: SKILL.md 0.3.2 with the cuts listed in lean/generated/CANDIDATE.md, each anchored to a theorem of the Lean model. Its Principles section differs from the measured text."⟩ ]

def allEdits : List Edit := candidateMetadataEdits ++ (cuts.map (·.edits)).flatten

/-- Apply the edits; a removed piece takes the single space after it along. The
edits are applied in order, so a later edit can change what an earlier one left. -/
def applyEdits (edits : List Edit) (ps : List Piece) : List Piece :=
  let step := fun (acc : List Piece × Bool) (p : Piece) =>
    let (out, prevRemoved) := acc
    if prevRemoved && p.kind == .layout && p.text == " " then (out, false) else
    let t := edits.foldl (fun t e => if e.original == t then e.replacement else t) p.text
    if t == p.text then (p :: out, false)
    else if t == "" then (out, true)
    else ({ p with text := t } :: out, false)
  (ps.foldl step ([], false)).1.reverse

def candidateDoc : List Piece := applyEdits allEdits skillDoc

def candidateSkill : String := render candidateDoc

/-- How many pieces each edit's original matches, in `skillDoc` with the edits
before it applied. Every count must be 1. -/
def editMatchCounts : List (String × Nat) :=
  (List.range allEdits.length).map fun i =>
    let e := allEdits.getD i ⟨"", ""⟩
    (e.original, ((applyEdits (allEdits.take i) skillDoc).filter (·.text == e.original)).length)

/-! ## Word counts -/

def wordCount (s : String) : Nat := ((s.split Char.isWhitespace).filter (· ≠ "")).length

/-- The text between two markers; `""` if either is missing. -/
def between (s start stop : String) : String :=
  match s.splitOn start with
  | _ :: rest :: _ => ((rest.splitOn stop).headD "")
  | _ => ""

/-- Everything after the frontmatter. -/
def bodyOf (s : String) : String := (s.splitOn "\n---\n").getD 1 ""
def activationOf (s : String) : String := between s "## Activation\n" "## Principles"
def principlesOf (s : String) : String := (s.splitOn "## Principles\n").getD 1 ""

def countRows (shipped : String) : List (String × Nat × Nat) :=
  [ ("Activation section", wordCount (activationOf shipped), wordCount (activationOf candidateSkill)),
    ("Principles section", wordCount (principlesOf shipped), wordCount (principlesOf candidateSkill)),
    ("Body (below the frontmatter)", wordCount (bodyOf shipped), wordCount (bodyOf candidateSkill)) ]

def signed (a b : Nat) : String :=
  if b ≥ a then s!"+{b - a}" else s!"-{a - b}"

def candidateReport (shipped : String) : String := Id.run do
  let mut out := "# Candidate SKILL.md: the cuts the Lean model proves\n\n"
  out := out ++ "Written by `lake exe gen` from `CommunicativeRationality/Candidate.lean`. Do not edit by hand.\n\n"
  out := out ++ "`SKILL.candidate.md` is the 0.3.2 text with the cuts below. It is not shipped and was not run. Each cut removes words that the model's other definitions already say. That is a fact about the model: it depends on the model's definitions and readings, and on the judgments the model takes as given. Whether a model following the text does as well without these words is for an eval to show.\n\n"
  out := out ++ "## Word counts\n\nWords are runs of characters between whitespace.\n\n| Part | Shipped 0.3.2 | Candidate | Change |\n|---|---:|---:|---:|\n"
  for (name, a, b) in countRows shipped do
    out := out ++ s!"| {name} | {a} | {b} | {signed a b} |\n"
  out := out ++ "\n## Cuts\n\n"
  for c in cuts do
    out := out ++ s!"### {c.id}. {c.place}\n\n"
    out := out ++ s!"- **Theorems:** {nameList c.anchors}\n"
    out := out ++ s!"- **Why:** {c.why}\n"
    out := out ++ s!"- **Measured:** {c.measured}\n"
    let kind :=
      if c.computed then "computed from the model"
      else if c.edits.all (fun e => e.replacement.length ≤ 1 || e.original.startsWith e.replacement)
        then "none: the words are removed"
      else "hand-written"
    out := out ++ s!"- **Replacement:** {kind}\n\n"
    for e in c.edits do
      let after := if e.replacement == "" then "(removed)" else e.replacement
      out := out ++ s!"Before:\n\n```text\n{e.original}\n```\n\nAfter:\n\n```text\n{after}\n```\n\n"
  out := out ++ "## Lines that differ from the shipped SKILL.md\n\n"
  for (n, x, y) in lineDiff shipped candidateSkill do
    out := out ++ s!"### Line {n}\n\nShipped:\n\n```text\n{x}\n```\n\nCandidate:\n\n```text\n{y}\n```\n\n"
  return out

end CR
