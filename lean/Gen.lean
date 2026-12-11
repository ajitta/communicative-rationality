import CommunicativeRationality

/-!
`lake exe gen`, run from `lean/`: writes `generated/SKILL.md` and
`generated/REPORT.md`, the candidate `generated/SKILL.candidate.md` and
`generated/CANDIDATE.md`, the clause report `generated/CLAUSES.md`, the short-sentence rendering
`generated/SKILL.readable.md` with `generated/READABLE.md`, the rendering from fixed patterns
`generated/SKILL.patterned.md` with `generated/PATTERNED.md` and the table for a person
`generated/CHECK.md`, and prints how the generated file differs from the
shipped `SKILL.md`. It never writes the shipped file.
-/

open CR

def shippedPath : System.FilePath :=
  "../plugins/communicative-rationality/skills/communicative-rationality/SKILL.md"

def main : IO UInt32 := do
  let shipped ← IO.FS.readFile shippedPath
  IO.FS.createDirAll "generated"
  IO.FS.writeFile "generated/SKILL.md" generatedSkill
  IO.FS.writeFile "generated/REPORT.md" (report shipped)
  IO.FS.writeFile "generated/SKILL.candidate.md" candidateSkill
  IO.FS.writeFile "generated/CANDIDATE.md" (candidateReport shipped)
  IO.FS.writeFile "generated/CLAUSES.md" (clauseReport shipped)
  IO.FS.writeFile "generated/SKILL.readable.md" readableSkill
  IO.FS.writeFile "generated/READABLE.md" readableReport
  IO.FS.writeFile "generated/SKILL.patterned.md" patternedSkill
  IO.FS.writeFile "generated/PATTERNED.md" patternedReport
  IO.FS.writeFile "generated/CHECK.md" checkTable
  for k in Kind.all do
    IO.println s!"{k.name}: {charsOf k} of {generatedSkill.length} characters ({percent (charsOf k) generatedSkill.length})"
  let diffs := lineDiff shipped generatedSkill
  IO.println s!"{diffs.length} line(s) differ from the shipped SKILL.md"
  for (n, x, y) in diffs do
    IO.println s!"line {n}\n  shipped:   {x}\n  generated: {y}"
  for (name, a, b) in countRows shipped do
    IO.println s!"candidate, {name}: {a} -> {b} words"
  IO.println s!"clause document renders the shipped SKILL.md: {clauseRender == shipped}"
  for k in Kind.all do
    IO.println s!"clauses, {k.name}: {charsWas k} -> {charsNow k} characters"
  IO.println s!"patterned text: {checkRows.length} rows for a person to check"
  for m in patternedMeasures do
    IO.println s!"words per sentence, {m.name}: average {m.avg}, longest {m.max}, over 20: {m.over20}"
  return 0
