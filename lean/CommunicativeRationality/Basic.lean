/-!
# Vocabulary of the skill

Types for what the skill's text talks about. The model follows the Principles
section of `SKILL.md` 0.3.2. Each definition names the item it comes from.
Where 0.3.1 differs, the difference is a `Reading` field or a pair of
definitions, so the findings about 0.3.1 stay checkable.
-/

namespace CR

/-- Item 2: the three validity claims. -/
inductive ValidityClaim where
  | truth
  | rightness
  | sincerity
  deriving DecidableEq, Repr

/-- Item 3: what can be challenged. Item 3 lists four, because it adds the
comprehensibility precondition of item 1 to the three claims of item 2. In 0.3.2
its heading says so: "When comprehensibility or a validity claim is
challenged". -/
inductive Challengeable where
  | comprehensibility
  | truth
  | rightness
  | sincerity
  deriving DecidableEq, Repr

def ValidityClaim.toChallengeable : ValidityClaim → Challengeable
  | .truth => .truth
  | .rightness => .rightness
  | .sincerity => .sincerity

/-- Item 3: the matching way to address a challenge. -/
inductive Redemption where
  | clarification
  | evidenceAndTheoreticalReasoning
  | practicalArgumentation
  | consistencyOfStatementsAndActions
  deriving DecidableEq, Repr

/-- Item 3, as a function. -/
def redeem : Challengeable → Redemption
  | .comprehensibility => .clarification
  | .truth => .evidenceAndTheoreticalReasoning
  | .rightness => .practicalArgumentation
  | .sincerity => .consistencyOfStatementsAndActions

/-- Kinds of sentence a reply can contain. The kinds are taken to be
exclusive: one sentence is one of them. -/
inductive SentenceKind where
  /-- Item 1: names what the user ultimately wants to achieve. -/
  | purpose
  /-- Item 1 rules this out as the opening: a restatement of the request. -/
  | paraphrase
  /-- Activation: says that the Principles are in effect. -/
  | activationNotice
  | answer
  | clarifyingQuestion
  | other
  deriving DecidableEq, Repr

/-- Item 2, truth: the distinctions a reply keeps "where the difference matters". -/
inductive StatementKind where
  | fact
  | interpretation
  | hypothesis
  | valueJudgment
  deriving DecidableEq, Repr

/-- Item 4: ways a disagreement can end. -/
inductive Resolution where
  | byBetterReasons
  | preservedExplicitly
  | strategicPersuasion
  | unsupportedConcession
  | droppedSilently
  deriving DecidableEq, Repr

end CR
