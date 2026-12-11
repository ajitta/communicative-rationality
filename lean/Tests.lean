import CommunicativeRationality

/-!
Runtime tests: `lake exe tests`. The same cases as the `example`s in
`Findings.lean`, run by the compiled code, plus the string checks that the
kernel cannot evaluate.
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
      !enters plainFit answerAndNext .rightnessAssessment) ]

def main : IO UInt32 := do
  let mut failed := 0
  for (name, ok) in cases do
    IO.println s!"{if ok then "ok  " else "FAIL"} {name}"
    unless ok do failed := failed + 1
  IO.println s!"{cases.length - failed}/{cases.length} passed"
  return (if failed == 0 then 0 else 1)
