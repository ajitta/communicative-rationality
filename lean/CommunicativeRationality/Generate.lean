import CommunicativeRationality.Source

/-!
# Rendering, the report, and the comparison with the shipped `SKILL.md`

Pure functions used by `lake exe gen` (which writes the files) and by
`lake exe tests` (which checks them).
-/

namespace CR

def generatedSkill : String := render skillDoc

def charsOf (k : Kind) : Nat :=
  ((skillDoc.filter (·.kind == k)).map (·.text.length)).foldl (· + ·) 0

/-- Lines where the generated text and the shipped text differ:
`(line number from 1, shipped line, generated line)`. -/
def lineDiff (shipped generated : String) : List (Nat × String × String) :=
  let a := shipped.splitOn "\n"
  let b := generated.splitOn "\n"
  let n := max a.length b.length
  (List.range n).filterMap fun i =>
    let x := a.getD i "<missing>"
    let y := b.getD i "<missing>"
    if x == y then none else some (i + 1, x, y)

/-- The differences the generator is expected to produce, with the reason for
each. Any other difference fails `lake exe tests`. -/
def expectedDiffs : List (Nat × String) :=
  [ (32, "Item 4. The model forbids three outcomes of a disagreement (`resolutionAllowed`): strategic persuasion, unsupported concession, and dropping it silently. The text names the first two in this sentence and says the third as a positive rule in the next one (\"Preserve unresolved disagreements explicitly\"). Rendering the forbidden list from the model adds the third.") ]

def percent (part total : Nat) : String :=
  let tenths := (part * 1000 + total / 2) / total
  s!"{tenths / 10}.{tenths % 10}%"

def nameList (ns : List Lean.Name) : String :=
  ", ".intercalate (ns.map fun n => s!"`{n}`")

def escapeCell (s : String) : String := (s.replace "|" "\\|").replace "\n" "\\n"

def report (shipped : String) : String := Id.run do
  let total := generatedSkill.length
  let mut out := "# Generated SKILL.md: where each part comes from\n\n"
  out := out ++ "Written by `lake exe gen` from `CommunicativeRationality/Source.lean`. Do not edit by hand.\n\n"
  let body := total - charsOf .metadata
  out := out ++ "## Characters by kind\n\n| Kind | Characters | Share | Share without metadata |\n|---|---:|---:|---:|\n"
  for k in Kind.all do
    let without := if k == .metadata then "" else percent (charsOf k) body
    out := out ++ s!"| {k.name} | {charsOf k} | {percent (charsOf k) total} | {without} |\n"
  out := out ++ s!"| total | {total} | 100.0% | 100.0% |\n\n"
  let rules := skillDoc.filter (·.kind == .rule)
  let withGivens := rules.filter (!·.givens.isEmpty)
  let derivedPieces := skillDoc.filter (·.kind == .derived)
  out := out ++ s!"{derivedPieces.length} derived pieces; {rules.length} rule pieces, of which {withGivens.length} leave a judgment to the reader.\n\n"
  out := out ++ "## Differences from the shipped SKILL.md\n\n"
  let diffs := lineDiff shipped generatedSkill
  if diffs.isEmpty then
    out := out ++ "None: the generated file equals the shipped one byte for byte.\n\n"
  else
    for (n, x, y) in diffs do
      let why := (expectedDiffs.lookup n).getD "Not expected."
      out := out ++ s!"### Line {n}\n\nShipped:\n\n```text\n{x}\n```\n\nGenerated:\n\n```text\n{y}\n```\n\nWhy: {why}\n\n"
  out := out ++ "## Every piece\n\nLayout pieces are left out.\n\n| Kind | Text | Anchors | Given judgments |\n|---|---|---|---|\n"
  for p in skillDoc do
    unless p.kind == .layout do
      out := out ++ s!"| {p.kind.name} | {escapeCell p.text} | {nameList p.anchors} | {nameList p.givens} |\n"
  return out

end CR
