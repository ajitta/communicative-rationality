import CommunicativeRationality

/-!
Runtime tests: `lake exe tests`, run from `lean/`. The same cases as the
`example`s in `Findings.lean`, run by the compiled code, plus the string checks
that the kernel cannot evaluate, including that `SKILL.md` carries the 0.3.2
phrases the model reads, and that the text generated from `Source.lean` differs
from `SKILL.md` only where `expectedDiffs` says.
-/

open CR

def cases : List (String × Bool) :=
  [ ("invocation by name", invokes "communicative-rationality Draft a notice"),
    ("name later in the message is not an invocation",
      !invokes "Please use communicative-rationality"),
    ("strict item 1 flags the activation reply",
      check strict invokeOnly ack == [.item1NoPurposeOpening]),
    ("lenient item 1 accepts the activation reply", check lenient invokeOnly ack == []),
    ("purpose then answer is short at two", check strict factual purposeThenAnswer == []),
    ("purpose then answer is too long at one",
      check oneSentenceShort factual purposeThenAnswer == [.item5TooLong]),
    ("full rightness assessment passes", check strict teamRule ruleReply == []),
    ("missing rightness assessment",
      check strict teamRule { ruleReply with rightness := none } == [.item2RightnessMissing]),
    ("report of a check that did not happen",
      check strict teamRule { ruleReply with reports := [⟨1⟩, ⟨2⟩] }
        == [.item2SincerityUnperformedReport]),
    ("unsupported concession",
      check strict teamRule { ruleReply with disagreements := [.unsupportedConcession] }
        == [.item4BadResolution]),
    ("activation trace",
      governed false [.plain, .invoke false, .plain, .stop, .plain]
        == [false, true, true, false, false]),
    ("rightness blocked by a skill without question or condition",
      !enters plainFit answerAndNext .rightnessAssessment),
    ("0.3.2: activation reply passes item 1", check text032 invokeOnly ack == []),
    ("0.3.2: purpose then answer is short at one",
      check text032 factual purposeThenAnswer == []),
    ("0.3.2: an answer without the purpose sentence is still flagged",
      check text032 factual answerOnly == [.item1NoPurposeOpening]),
    ("0.3.2: two sentences after the opening are too long at one",
      check text032 factual { emptyReply with sentences := [.purpose, .answer, .other] }
        == [.item5TooLong]) ]

/-- The phrases of `SKILL.md` that the 0.3.2 readings in `Findings.lean` model.
Each must occur exactly once in the shipped skill. -/
def phrases032 : List String :=
  [ "When comprehensibility or a validity claim is challenged",
    "a short, direct answer after item 1's opening sentence",
    "leave out item 1's opening sentence in that reply" ]

def skillPath : System.FilePath :=
  "../plugins/communicative-rationality/skills/communicative-rationality/SKILL.md"

def main : IO UInt32 := do
  let skill ← IO.FS.readFile skillPath
  let textCases := phrases032.map fun ph =>
    (s!"SKILL.md says: {ph}", (skill.splitOn ph).length == 2)
  let committedSkill ← IO.FS.readFile "generated/SKILL.md"
  let committedReport ← IO.FS.readFile "generated/REPORT.md"
  let genCases :=
    [ ("generated SKILL.md differs from the shipped one only on the expected lines",
        (lineDiff skill generatedSkill).map (·.1) == expectedDiffs.map (·.1)),
      ("generated/SKILL.md is up to date (run lake exe gen)", committedSkill == generatedSkill),
      ("generated/REPORT.md is up to date (run lake exe gen)", committedReport == report skill),
      ("every character of the generated text has a kind",
        (Kind.all.map charsOf).foldl (· + ·) 0 == generatedSkill.length) ]
  let committedCandidate ← IO.FS.readFile "generated/SKILL.candidate.md"
  let committedCandidateReport ← IO.FS.readFile "generated/CANDIDATE.md"
  let candidateCases :=
    [ ("generated/SKILL.candidate.md is up to date (run lake exe gen)",
        committedCandidate == candidateSkill),
      ("generated/CANDIDATE.md is up to date (run lake exe gen)",
        committedCandidateReport == candidateReport skill),
      ("every edit of the candidate matches exactly one piece",
        editMatchCounts.all (·.2 == 1)),
      ("the candidate's Principles section is shorter than the shipped one",
        wordCount (principlesOf candidateSkill) < wordCount (principlesOf skill)),
      ("the candidate keeps the Activation section as shipped (cut A does not hold for clauses)",
        activationOf candidateSkill == activationOf skill),
      ("the candidate drops item 6's \"and otherwise does not enter it\" (cut H)",
        (candidateSkill.splitOn "and otherwise does not enter it").length == 1),
      ("the candidate keeps item 4 as shipped",
        (candidateSkill.splitOn "Do not resolve disagreements through strategic persuasion or unsupported concession.").length == 2),
      ("every check of items 1, 2, 4 and 5 can be broken alone",
        [Violation.item1NoPurposeOpening, .item1ExplicitInferredMixed, .item1NoClarification,
          .item2TruthKindUnmarked, .item2TruthUnverified, .item2RightnessMissing,
          .item2RightnessNoAffectedParties, .item2RightnessNoD, .item2RightnessNoU,
          .item2RightnessNotProvisional, .item2RightnessNoMissingConsent,
          .item2SincerityUnperformedReport, .item2SincerityUndisclosed, .item4BadResolution,
          .item5TooLong].all fun v => check text032 (witness v).1 (witness v).2 == [v]) ]
  let committedClauses ← IO.FS.readFile "generated/CLAUSES.md"
  let clauseCases :=
    [ ("the clause document renders the shipped SKILL.md byte for byte", clauseRender == skill),
      ("generated/CLAUSES.md is up to date (run lake exe gen)", committedClauses == clauseReport skill),
      ("Source.lean with cut D renders the shipped SKILL.md", render coarseShipped == skill),
      ("the before column counts Source.lean's kinds on the shipped text",
        Kind.all.all fun k => charsWas k == coarseChars k),
      ("every character of the clause document has a kind",
        (Kind.all.map charsNow).foldl (· + ·) 0 == clauseRender.length),
      ("every clause is stated by some piece of the text",
        ClauseId.all.all fun c => !(clauseTexts c).isEmpty),
      ("only rule pieces state clauses",
        clauseDoc.all fun p => p.clauses.isEmpty || p.kind == .rule),
      ("every reason appears once and supports clauses the text states",
        ReasonId.all.all fun r =>
          (clauseDoc.filter (·.reason == some r)).length == 1 &&
            r.supports.all fun c => !(clauseTexts c).isEmpty),
      ("the reply that breaks nothing passes the clause checker", fineCheck witnessLimit {} {} == []),
      ("every checker clause changes a verdict when dropped", checkerClauses.all clauseMatters),
      ("the clause checker matches the coarse checker on the lifted cases",
        agreesWithCoarse factual purposeThenAnswer && agreesWithCoarse teamRule ruleReply &&
          agreesWithCoarse invokeOnly ack && agreesWithCoarse factual answerOnly) ]
  let committedReadable ← IO.FS.readFile "generated/SKILL.readable.md"
  let committedReadableReport ← IO.FS.readFile "generated/READABLE.md"
  let readableWords := sentenceWords readableSkill
  let readableCases :=
    [ ("generated/SKILL.readable.md is up to date (run lake exe gen)",
        committedReadable == readableSkill),
      ("generated/READABLE.md is up to date (run lake exe gen)",
        committedReadableReport == readableReport),
      ("the readable text states every clause exactly once",
        ClauseId.all.all (fun c => readableClauses.count c == 1) &&
          readableClauses.length == ClauseId.all.length),
      ("the readable text gives every reason once, next to a clause it supports",
        ReasonId.all.all (fun r => readableReasons.count r == 1) &&
          reasonNextToRule readableUnits),
      ("the readable text keeps exactly the clause document's unmodelled sentences",
        (clauseDoc.filter (·.kind == .unmodelled)).map (·.text) ==
          UnmodelledId.all.map UnmodelledId.source &&
        UnmodelledId.all.all fun u =>
          (readableUnits.filter fun x => x.unmodelled == some u).length == 1),
      (s!"no sentence of the readable text is over {readableMaxWords} words",
        readableWords.all (· ≤ readableMaxWords)),
      ("the readable text's sentences are shorter on average than generated/SKILL.md's",
        let a := sentenceWords generatedSkill
        (readableWords.foldl (· + ·) 0) * a.length < (a.foldl (· + ·) 0) * readableWords.length) ]
  let committedPatterned ← IO.FS.readFile "generated/SKILL.patterned.md"
  let committedPatternedReport ← IO.FS.readFile "generated/PATTERNED.md"
  let committedCheck ← IO.FS.readFile "generated/CHECK.md"
  let patternedWords := sentenceWords patternedSkill
  let patternedCases :=
    [ ("generated/SKILL.patterned.md is up to date (run lake exe gen)",
        committedPatterned == patternedSkill),
      ("generated/PATTERNED.md is up to date (run lake exe gen)",
        committedPatternedReport == patternedReport),
      ("generated/CHECK.md is up to date (run lake exe gen)", committedCheck == checkTable),
      ("the patterned text places every clause exactly once",
        ClauseId.all.all (fun c => placements.count c == 1)),
      ("every clause owns the modality words its role calls for", ClauseId.all.all modalityOk),
      ("every checked clause is said under exactly the triggers that guard it",
        checkerBody.all fun d => checkerTriggers.all fun c => triggerProbe c d == (pathConds d).contains c),
      ("no leaf of a clause contains a modality word", leavesWithModalWords.isEmpty),
      ("no sentence of the patterned text has a word that refers outside it",
        sentencesWithAnaphora.isEmpty),
      -- `sChecks` shares `sActions`' "only" in the shipped words ("Report only actions
      -- actually performed and checks that actually occurred"); `descSoundsLike`'s
      -- "only" means "merely".
      ("the clauses with a restricting \"only\" are those whose shipped words have one",
        (ClauseId.all.filter fun c => (clauseTexts c).any fun x => (lowerWords x).contains "only") ==
          ClauseId.all.filter fun c =>
            (onlyClauses.contains c && c != .sChecks) || c == .descSoundsLike),
      (s!"no sentence of the patterned text is over {patternedMaxWords} words",
        patternedWords.all (· ≤ patternedMaxWords)) ]
  let mut failed := 0
  let all := cases ++ textCases ++ genCases ++ candidateCases ++ clauseCases ++ readableCases ++
    patternedCases
  for (name, ok) in all do
    IO.println s!"{if ok then "ok  " else "FAIL"} {name}"
    unless ok do failed := failed + 1
  IO.println s!"{all.length - failed}/{all.length} passed"
  return (if failed == 0 then 0 else 1)
