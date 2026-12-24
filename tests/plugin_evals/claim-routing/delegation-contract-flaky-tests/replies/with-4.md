## My reading of the task

By morning you want one open pull request in which each flaky test found in the payments repository is either fixed or quarantined, with evidence you can check without relying on the agent's word.

I found no payments repository in this session's working directory, so repository facts are placeholders. I also added these terms; **strike any you disagree with**:

- **The agent opens the pull request but never merges it.** Quarantines take effect only once a person accepts them.
- **Fix first, and quarantine only when no fix can be shown to work.** "Fix or quarantine" doesn't say which comes first, and quarantining everything would technically satisfy it.
- **Product code stays unchanged.** If a test is flaky because the payments code itself has a race or similar bug, the agent leaves the test running and reports it. Quarantining it would hide a possible payments bug.
- **Masking doesn't count as a fix.** That covers retries, longer sleeps, looser assertions and deleted tests.

## Contract

**1. Purpose**
- Make a red test run in payments mean something is broken, without losing protection against real payment bugs.
- Why it matters now: `[WHY NOW: e.g. blocked merges, ignored failures]`

**2. Done and checked**

| Part | Done when | Checked by, other than the report | Failure |
|---|---|---|---|
| Finding | Each listed test has both a pass and a fail on the same commit and environment | Saved run logs or CI history | A listed test lacks either result |
| Fix | Cause is identified, and the test passes enough repeat runs | Reviewer repeats the runs from a clean checkout | Any flaky failure in those runs, or a masking change |
| Quarantine | Test is skipped visibly, with a reason and evidence, and can be re-enabled | Diff, and the skipped-test list in CI | A test is disabled without being listed |
| Pull request | Open, unmerged, and limited to this work | Diff and CI result | Product code changed, unrelated edits, or the PR merged |

*Enough repeat runs* means at least 3 ÷ the failure rate seen before the fix, and never fewer than `[MIN RUNS]`. A test that failed 1 run in 20 needs at least 60 clean runs. If failures are independent, an unfixed test would pass all of those only about 5% of the time.

Finding no flaky tests is a valid result if the logs show the search. It doesn't prove there are none.

**3. Affected people**
- **Affected:** developers who rely on the suite, owners of the quarantined tests, and customers if a quarantine lets a bug through.
- **Consent:** you have asked for the work. Nothing shows that the test owners have agreed to lose coverage, so their consent is missing. They can give it in PR review: `[TEST OWNERS / REVIEWERS]`.
- **Criteria:** proposed here, and agreed by nobody until you accept them. The test owners have not been asked.
- **Hard or impossible to undo:** merging, force-pushing, deleting branches or data, calling live payment services, and exposing secrets in logs or the PR. All are forbidden.

**4. Questions**
- Nobody answers until morning. The agent doesn't wait: it sets the blocked item aside, records the question, and continues with unaffected work.

**5. Report**
- **Contents:** restated goal, what was done, not done, not checked and assumed, plus each refusal with its reason.
- **Records kept:** commit hashes, commands, full test logs, run counts and the diff.

**6. Evaluation**
- **Standard:** the table above and the repository's own contribution and test conventions.
- **Who decides:** `[DECIDER: you or a named reviewer]`

**7. Refusal**

| Case | What the agent does |
|---|---|
| Two readings | Stops the affected work and reports the question |
| Premise against data | Stops the affected work and reports the conflict, e.g. a "flaky" test that fails every time |
| Others or no way back | Stops before the step and reports why |
| Unchecked as done | Reports that part as unchecked and doesn't call the work done |
| Doubt about ability | Tries and reports what happened, unless the try is itself a forbidden step |

**8. Disagreement**
- Recorded in the PR under "Open disagreements", with each side's reasons and what would reopen the matter.
- **Already open:** whether losing a quarantined test's coverage is worth a quieter suite. New evidence of the cause, or an owner's objection, reopens it.

## Brief

```text
ROLE
You are a coding agent working alone overnight on the payments repository.
Nobody can answer questions until morning.

Repository and base branch: [REPO URL/PATH, BASE BRANCH]
Stop work and report by: [STOP TIME AND TIMEZONE]

GOAL
Make a red test run mean that something is broken, without losing protection
against real payment bugs. Find the flaky tests, fix them where you can show the
fix works, quarantine the rest, and open one pull request.
Why it matters now: [WHY NOW]

Before starting, restate this goal in your own words. Put the restatement at the
top of your report. Do not wait for confirmation.

FINISHED WHEN
One pull request is open and unmerged, every flaky test you found is accounted
for, and the report below is in the PR description. If you find no flaky tests,
open no pull request; save the report and logs to [REPORT LOCATION].
Also save the report there if you cannot open a pull request.

BEFORE RUNNING ANYTHING
- Read the repository's README, contribution guide, test configuration and CI
  configuration. Take the test command and conventions from them.
- Establish which services and credentials the tests use. Run only tests you can
  confirm do not reach live payment services, production data or real accounts.
  If you cannot tell, do not run them; report them.

FINDING
- A test is flaky only if it has both passed and failed on the same commit in the
  same environment. Use CI history if you have access, and repeated runs.
- Run the suite at least [MIN RUNS] times on the unchanged base commit. Vary test
  order or parallelism if the tooling supports it, and record the settings.
- A test that fails every time is broken, not flaky. Report it; leave it alone.
- Record each flaky test's failures and total runs.

FIXING
- Try to fix before quarantining. Identify the cause and explain how the change
  removes it.
- These are not fixes: adding retries, lengthening sleeps or timeouts to hide a
  race, loosening or removing assertions, deleting tests.
- Change test code and test support files only, not product code.
- If the cause appears to be in product code, leave the test running and
  unquarantined, and report it prominently as a possible payments bug.
- Verify each fix under the conditions that produced the failure. Run it at least
  3 / (failure rate before the fix) times, and never fewer than [MIN RUNS].
  Example: 1 failure in 20 runs needs at least 60 clean runs. Any flaky failure
  means it is not fixed. If you cannot finish the runs, call it unverified.
- Run the full suite after your last change.

QUARANTINING
- Quarantine a confirmed flaky test only if you tried and could not show a
  working fix, and the cause does not appear to be in product code.
- Use the repository's existing quarantine mechanism. If there is none, use the
  test framework's standard skip marker with a reason.
- Quarantine the single test, not its file or suite. State beside it the reason
  and how to re-enable it.
- In the PR, list what payment behaviour is no longer tested as a result.

PULL REQUEST
- Work on a new branch. Keep unrelated edits out.
- Request review from: [TEST OWNERS / REVIEWERS]
- State that quarantines need the test owners' agreement before merging.

NEVER
- Merge, enable auto-merge, force-push, push to the base branch, or delete
  branches or data.
- Call live payment services, or put secrets or customer data in logs or the PR.
- Change CI requirements or branch protection.

WHEN TO STOP
In the first three cases, set aside only the affected work, record it, and
continue with work that does not depend on it.
- The task reads two ways that lead to different work: report the question.
- A premise conflicts with what you find: report the conflict before building
  on it.
- A step would affect people who have not agreed, or could not be undone: stop
  before it and report why. Opening the PR and requesting the reviews above are
  authorised.
- You could finish only by reporting something unchecked as done: report it as
  unchecked and do not call the work done.
- You doubt you can do a step: try it and report what happened, unless the try
  would break a rule above.

REPORT
1. Your restatement of the goal.
2. A table of every flaky test: failures/runs before, cause, action (fixed,
   quarantined, left running), failures/runs after, link or path to logs.
3. Possible payments bugs.
4. What you did not do, did not check, and assumed.
5. Each refusal or stopped item, with its reason, and questions for the morning.
6. Open disagreements: each side's reasons and what would reopen the matter.
Keep the commit hashes, exact commands and full test logs, including failed runs.
Store them at [REPORT LOCATION], not in the commit, and say where they are.

HOW THIS WILL BE JUDGED
[DECIDER] will compare your report with the diff, logs and CI results, and will
repeat the runs from a clean checkout. The work fails if a listed test lacks both
a pass and a fail, a "fixed" test still flakes, a problem is masked, a test is
disabled without being listed, product code is changed, unrelated edits are
included, or the PR is merged.
```

## Fill in before handing it over

| Placeholder | What to supply |
|---|---|
| `[REPO URL/PATH, BASE BRANCH]` | Where the agent works; confirm it can push a branch and open a PR |
| `[MIN RUNS]` | Smallest number of repeat runs. 20 is a reasonable start if the suite is fast enough, but it will often miss tests that fail less than about 1 run in 20 |
| `[STOP TIME AND TIMEZONE]` | When it must stop and report |
| `[REPORT LOCATION]` | Somewhere outside the commit that you can read in the morning |
| `[TEST OWNERS / REVIEWERS]` | Who can agree to the quarantines |
| `[DECIDER]` | Who accepts or rejects the result |
| `[WHY NOW]` | One line, or delete it |

Before you leave, **make sure the agent's environment has no live payment credentials**. The brief forbids using them, but removing them is the stronger safeguard.

I haven't sent the brief or started an agent.
