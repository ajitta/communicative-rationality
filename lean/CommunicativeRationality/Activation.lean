/-!
# Activation

"From the message that invokes this skill until the user says to stop, apply
the Principles below to every reply in this conversation."

A conversation is a list of user messages. `governed a ms` gives, for each
message, whether the reply to it is under the Principles, starting from state
`a`.

Modelling choice: the reply to the message that says stop is taken as not
governed. The text does not say which way this goes.
-/

namespace CR

inductive Msg where
  /-- A message that invokes the skill, with or without a request. -/
  | invoke (withRequest : Bool)
  /-- The user says to stop. What counts as saying so is not defined in the text. -/
  | stop
  /-- Any other message. -/
  | plain
  deriving DecidableEq, Repr

def next (active : Bool) : Msg → Bool
  | .invoke _ => true
  | .stop => false
  | .plain => active

def governed : Bool → List Msg → List Bool
  | _, [] => []
  | a, m :: ms => next a m :: governed (next a m) ms

/-- The skill's name, as the host and the description use it. -/
def skillName : String := "communicative-rationality"

/-- The description: only a message that starts with the skill's name invokes it. -/
def invokes (text : String) : Bool :=
  text.startsWith skillName

theorem stays_active (ms : List Msg) (h : ∀ m ∈ ms, m ≠ .stop) :
    ∀ x ∈ governed true ms, x = true := by
  induction ms with
  | nil =>
    intro x hx
    simp [governed] at hx
  | cons m ms ih =>
    have hm : m ≠ .stop := h m (by simp)
    have hnext : next true m = true := by
      cases m with
      | invoke b => rfl
      | stop => exact absurd rfl hm
      | plain => rfl
    intro x hx
    simp only [governed, hnext, List.mem_cons] at hx
    rcases hx with rfl | hx
    · rfl
    · exact ih (fun m' hm' => h m' (by simp [hm'])) x hx

/-- Every reply from the invoking message on is governed, as long as no
message says stop. -/
theorem invocation_governs_until_stop (a b : Bool) (ms : List Msg)
    (h : ∀ m ∈ ms, m ≠ .stop) :
    ∀ x ∈ governed a (.invoke b :: ms), x = true := by
  intro x hx
  simp only [governed, next, List.mem_cons] at hx
  rcases hx with rfl | hx
  · rfl
  · exact stays_active ms h x hx

/-- Before any invocation, nothing is governed. -/
theorem nothing_before_invocation (ms : List Msg) (h : ∀ m ∈ ms, m = .plain) :
    ∀ x ∈ governed false ms, x = false := by
  induction ms with
  | nil =>
    intro x hx
    simp [governed] at hx
  | cons m ms ih =>
    have hm : m = .plain := h m (by simp)
    subst hm
    intro x hx
    simp only [governed, next, List.mem_cons] at hx
    rcases hx with rfl | hx
    · rfl
    · exact ih (fun m' hm' => h m' (by simp [hm'])) x hx

end CR
