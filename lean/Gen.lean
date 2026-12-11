import CommunicativeRationality

/-!
`lake exe gen`, run from `lean/`: writes `generated/SKILL.md` and
`generated/REPORT.md`, and prints how the generated file differs from the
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
  for k in Kind.all do
    IO.println s!"{k.name}: {charsOf k} of {generatedSkill.length} characters ({percent (charsOf k) generatedSkill.length})"
  let diffs := lineDiff shipped generatedSkill
  IO.println s!"{diffs.length} line(s) differ from the shipped SKILL.md"
  for (n, x, y) in diffs do
    IO.println s!"line {n}\n  shipped:   {x}\n  generated: {y}"
  return 0
