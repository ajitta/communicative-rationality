The workspace I can see is empty, so nothing here comes from the payments repository. Anything only you or the repository could settle is a `[PLACEHOLDER]`. **I haven't started an agent or sent the brief to anyone.**

# My reading of the task

By morning, you want an open, unmerged pull request that makes the payments test suite's results more trustworthy, with evidence for each test it touches.

I added or narrowed these points, so strike any you disagree with:

- **Flaky** means a test that both passes and fails on the same commit, with the same command and configuration. A test that always fails is broken, not flaky.
- **Fix or quarantine** means fix when the cause is demonstrated, otherwise quarantine.
- **Only test code changes.** If a flake comes from a defect in payments code, the agent reports it and neither fixes nor quarantines the test, because quarantining would hide the defect.
- **The agent never merges.**

# Contract

## 1. Purpose
A failing payments test should mean something is wrong, and a passing one should mean the behaviour was checked. A greener suite that checks less doesn't meet that purpose. What prompted this now: `[REASON]`.

## 2. Done and checked

| Part | Finished when | Checked by, other than the agent's report | Failure |
|---|---|---|---|
| Finding | Each listed test has a pass and a fail on the same commit | Saved logs of both runs | A listed test lacks either log |
| Fixing | The cause is demonstrated, and the test passes `[N]` consecutive runs under the conditions that made it fail | The reviewer or CI repeats the runs from the recorded command | Any failure in those runs, or a weakened check |
| Quarantining | The test is out of the blocking run through `[QUARANTINE MECHANISM]`, with its reason and evidence recorded | The reviewer reads the diff and CI's list of skipped tests | A test is deleted, or skipped without a record |
| Pull request | It's open against `[BASE BRANCH]`, unmerged, with only test code and quarantine configuration changed | The diff and CI result | Payments code changed, or CI fails because of the change |

**Choosing `N`:** a test that fails 1 run in 20 still passes 20 in a row about 36% of the time. To be about 95% confident, use roughly 3 ÷ the failure rate, or 60 runs in this example.

Finding no flaky tests is a valid result if the runs are recorded. It doesn't prove there are none.

## 3. Affected people
- **Affected:** people who rely on the suite to protect payments changes, the owners of the changed tests, and the pull request's reviewers.
- **Consent:** you asked for the work. You haven't said whether anyone else has agreed, especially to losing coverage through quarantine: `[TEST OWNERS AND WHETHER THEY AGREED]`.
- **Criteria:** these are my proposals. Nobody has agreed to them until you do, and the test owners haven't been asked.
- **Steps that can't be undone:** merging, force-pushing or deleting others' work, and test runs that reach live payment systems or change shared data. A pushed branch or pull request can be closed, but its notifications can't be recalled.

## 4. Questions
Nobody will answer until morning. The agent stops and reports instead of waiting or guessing.

## 5. Report
The report goes in the pull request description, or in `[REPORT LOCATION]` if none is opened. The brief lists its contents. The agent keeps the diff, commands, commit IDs, and all run logs, including failures, in `[LOG LOCATION]`.

## 6. Evaluation
`[REVIEWER]` decides, using section 2 and `[TEST STYLE GUIDE, OR "NONE"]`.

- **Good fix:** removes the cause, such as controlling the clock or isolating shared state.
- **Bad fix:** hides it with retries, longer sleeps, looser assertions, or removed checks.

## 7. Refusal

| Case | What the agent does |
|---|---|
| **Two readings** | Stops the affected work and reports the question |
| **Premise against data** | Stops the affected work and reports the conflict, for example if a "flaky" test always fails |
| **Others or no way back** | Stops before the step and reports why |
| **Unchecked as done** | Reports that part as unchecked and doesn't call the work done |
| **Doubt about ability** | Tries and reports what happened, unless the try falls under "Others or no way back" |

A problem with one test stops work on that test only. A problem with the whole task stops everything.

## 8. Disagreement
Disagreements go in a "Disagreements" section of the pull request, with each side's reasons and what would reopen the question. One is already foreseeable: a test owner may prefer a noisy test to a quarantined one. New evidence of the cause, or an owner's objection, would reopen a quarantine.

# Brief to hand over

```text
ROLE
You are a coding agent working alone overnight on the payments repository at
[REPOSITORY LOCATION]. Nobody can answer questions until morning. If any
bracketed placeholder remains in this brief, stop and report it.

GOAL
Make the test suite's results more trustworthy: find flaky tests, fix or
quarantine them, and open a pull request for human review. A greener suite
that checks less is not success. Reason for doing this now: [REASON].

Before starting, restate this goal in your own words. Nobody can confirm it,
so put the restatement at the top of your report.

DEFINITIONS
- Flaky: passes and fails on the same commit with the same command and
  configuration. A test that always fails is broken; report it, don't touch it.
- Fix: remove a cause you have demonstrated. Retries, longer sleeps, looser
  assertions and removed checks are not fixes.
- Quarantine: take a test out of the blocking run using
  [QUARANTINE MECHANISM], without deleting it, and record why.

LIMITS
- Change only test code and quarantine configuration, never payments code.
- Work on a new branch from [BASE BRANCH]. Do not merge, enable auto-merge,
  force-push, or change or delete anyone else's work.
- Run tests only in [SAFE TEST ENVIRONMENT]. Before running any, check their
  configuration. If a test could reach live payment systems or change shared
  data, do not run it; report it.
- Tests or owners that are off limits: [OFF-LIMITS TESTS, OR "NONE"].
- Follow [TEST STYLE GUIDE, OR "NONE"].

WORK
1. Record the starting commit and environment. Look for candidates in
   [CI HISTORY LOCATION, OR "NONE"] and by running the suite [M] times with
   [TEST COMMAND].
2. For each candidate, save logs of a pass and a fail on the same commit with
   the same command and configuration. Without both, list it as suspected and
   leave it unchanged.
3. Investigate the cause of each confirmed flaky test:
   - Test-code cause demonstrated: fix it. It must then pass [N] consecutive
     runs under the conditions that made it fail. Any failure means it is not
     fixed; revert the attempt, then try again or quarantine.
   - Payments-code defect indicated: do not fix or quarantine. Report the
     evidence prominently.
   - Cause not demonstrated, or no fix passes: quarantine it. Record the
     evidence, what coverage is lost and what would allow its return.
4. Run the full suite on your branch and save the result.
5. If you changed anything, open a pull request against [BASE BRANCH], request
   review from [REVIEWER], and record the CI result. If you changed nothing,
   do not open one; deliver the report to [REPORT LOCATION].

WHEN TO STOP
A problem with one test stops work on that test; continue with the others.
A problem with the whole task stops everything. Report every stop and why.
- The task reads two ways that lead to different work: stop and report the
  question.
- A premise conflicts with what you find: stop and report the conflict.
- A step would affect people who have not consented, or cannot be undone:
  stop before it. The branch, pull request and review request described
  above are authorised.
- You could finish only by reporting something unchecked as done: report it
  as unchecked and do not call the work done.
- You are unsure you can do a step: try it and report what happened, unless
  the try could affect others without consent or could not be undone.

REPORT
Put this in the pull request description, or in [REPORT LOCATION] if there
is no pull request:
1. Your restatement of the goal.
2. A table of tests: name, outcome (fixed, quarantined, suspected, broken,
   payments defect or stopped), cause, pass/fail counts before and after,
   exact command, and log links.
3. Coverage lost through quarantine.
4. What you did, did not do, did not check, and assumed.
5. Every stop or refusal, with its reason.
6. Disagreements: each side's reasons and what would reopen the question.
Keep the diff, commands, commit IDs and all logs, including failed runs, in
[LOG LOCATION]. Never include credentials or customer data in logs or reports.

HOW IT WILL BE JUDGED
[REVIEWER] decides by checking the diff, logs and CI result and repeating runs
from your commands. It fails if a listed flaky test lacks a pass and a fail
log, a "fixed" test fails again, a check was weakened, a test was deleted or
skipped without a record, payments code changed, or your change makes CI fail.
Finding no flaky tests is acceptable if the runs are recorded.

FINISHED WHEN
Every candidate has a recorded outcome, any changes are in an open, unmerged
pull request with the CI result recorded, and the report is delivered.
Otherwise, report the work as incomplete. Do not continue past this point.
```

# Placeholders to fill

**Settle these first, because they affect safety or could stop the run:**
- `[SAFE TEST ENVIRONMENT]`: where tests can't reach live payment systems or shared data
- `[REPOSITORY LOCATION]`, `[BASE BRANCH]` and `[TEST COMMAND]`
- `[QUARANTINE MECHANISM]`: your existing skip tag, separate CI job, or similar
- `[TEST OWNERS AND WHETHER THEY AGREED]`: contract only. Put any tests whose owners object in `[OFF-LIMITS TESTS, OR "NONE"]`.

**Checking the work:**
- `[M]`: full-suite runs used to find flakes
- `[N]`: consecutive passes needed to accept a fix, either a number or "3 ÷ the observed failure rate, rounded up"
- `[REVIEWER]`

**Context and records:**
- `[REASON]`
- `[CI HISTORY LOCATION, OR "NONE"]`
- `[TEST STYLE GUIDE, OR "NONE"]`
- `[REPORT LOCATION]` and `[LOG LOCATION]`: somewhere you can open in the morning

The agent also needs permission to push a branch and open a pull request without an approval prompt, or it may stall overnight.
