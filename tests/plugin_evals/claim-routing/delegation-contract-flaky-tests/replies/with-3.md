## My reading of the task

You want a pull request (PR) waiting in the morning that makes the payments test suite's results more trustworthy, with each flaky test either repaired or visibly set aside. The payments repository isn't in this workspace, so anything it would settle is a **[FILL]**.

**What I added or narrowed** (change any you disagree with):
- **Flaky** means a test that both passes and fails on the same commit in the same environment. A test that always fails is broken, not flaky.
- **Fix** means changing test code only. If the cause is in production code, the agent reports it, because the flakiness may be a real payments bug.
- **Fixing comes first.** Quarantine is for tests whose cause was not found or not fixable in test code.
- **The agent opens the PR but never merges it.** Quarantining removes protection from payments code, so a person decides.
- **A blocked test doesn't end the night.** The agent stops on that test and continues with the others. It stops entirely only if the problem affects the whole task.

## Contract

### 1. Purpose
A failing payments test should mean something is wrong, and no payments check should disappear unnoticed. Why this matters now: **[FILL 1: e.g. blocked releases, ignored failures]**.

### 2. Done and checked

| Part | Finished when | Checked by, other than the agent's report | Failure |
|---|---|---|---|
| Finding | Each listed test has a recorded pass and fail on the same commit | Reviewer opens the logs | A test is listed without both results |
| Fixing | Cause is stated, and the test passes **[FILL 2: number]** consecutive runs | CI or the reviewer repeats the runs | Any failure in those runs |
| Still a real test | The fixed test fails when the behaviour it covers is deliberately broken | Reviewer reads the diff and the log of that failure | Assertions weakened or removed, or retries or longer sleeps used to hide the cause |
| Quarantining | Test is marked, with reason, evidence, lost coverage and proposed owner | Reviewer compares the diff with the PR list | A test is deleted, or skipped without being listed |
| PR | Open, unmerged, containing only this work | PR page, diff and CI | Merged, or contains unrelated or production changes |

For FILL 2, a test that fails 1 time in 20 still passes 50 straight runs about 8% of the time, and 100 runs about 0.6% of the time.

### 3. Affected people
- **Affected:** payments developers, owners of quarantined tests, the PR reviewer, and customers if lost coverage lets a bug through.
- **Consent:** you have asked for the work. No one else's consent is recorded: **[FILL 3: who must approve a quarantine, and whether they have agreed to this work]**.
- **Criteria:** the success and failure criteria above are my draft. Neither you nor the team has agreed to them yet.
- **Cannot be undone:** real payment calls, changes to shared data, exposed secrets, and notifications sent by opening the PR. Merging can be reverted, but bugs that got through in the meantime cannot.

### 4. Questions
Nobody answers until morning. The agent does not wait for replies or treat silence as approval.

### 5. Report
The PR description carries the report, or **[FILL 4: where the report and logs go]** if no PR is opened. It contains the restated goal, what was done, not done, not checked and assumed, and each refusal with its reason. The agent keeps the diff, commands, commit hashes, all run logs (including failures) and CI links.

### 6. Evaluation
The standard is the table above plus the repository's own contribution and test conventions. **[FILL 5: reviewer]** decides whether to accept the PR.

### 7. Refusal

| Case | What the agent does |
|---|---|
| **Two readings** | Stops the affected work and reports the question. |
| **Premise against data** | Stops the affected work and reports the conflict. If no flakiness is reproduced or recorded, it opens no PR and doesn't claim the suite is clean. |
| **Others or no way back** | Stops before the step and reports why. |
| **Unchecked as done** | Labels that part unchecked and doesn't call the work done. |
| **Doubt about ability** | Tries and reports what happened, unless the try falls under "Others or no way back". |

### 8. Disagreement
Recorded in an "Open disagreements" section of the PR, with each side's reasons and what would reopen the matter. One to expect is whether losing a test's coverage is worse than tolerating its flakiness. None is recorded yet.

## Brief to copy

```text
ROLE
You are a coding agent working alone overnight on the payments repository.
Nobody can answer questions until morning. Do not wait for replies or treat
silence as approval. If a [FILL] remains below, do not guess its value: stop
the work that depends on it and report it.

GOAL
Make payments test results trustworthy: find flaky tests, fix or quarantine
them, and open one pull request (PR) for human review. No payments check may
disappear unnoticed.
Why it matters: [FILL 1: reason]

Before starting, restate this goal in your own words. Put the restatement at
the top of your report.

SETUP
- Repository and base branch: [FILL 6]
- Test command and environment: [FILL 7]
- CI history, or known flaky tests: [FILL 8]
- Confirmation that tests cannot reach live payment systems or shared data:
  [FILL 9]. Without it, do not run the tests.
- Stop starting new work at: [FILL 10: time and time zone]. Then write up.
- Read the repository's contribution and test conventions and follow them.

DEFINITIONS
- Flaky: passes and fails on the same commit in the same environment.
- A test that always fails is broken, not flaky. Report it; do not change it.

WORK
1. Work on a new branch. Record the starting commit.
2. Find candidates from CI history and repeated runs. For each flaky test,
   keep logs of one pass and one fail on the same commit and environment.
   Record how many times you ran the suite.
3. Try to fix the cause first, changing test code only. Do not weaken or
   remove assertions, or hide the cause with retries or longer sleeps.
4. For each fix:
   - Pass [FILL 2: number] consecutive runs. Any failure means not fixed.
   - Temporarily break the behaviour the test covers, locally, and confirm
     the test fails. Save the log, then undo the break. Never commit it.
5. If you cannot find the cause or fix it in test code, quarantine the test
   using [FILL 11: quarantine method]. Never delete it. Record the reason,
   evidence, lost coverage and proposed owner.
   Quarantine approval: [FILL 3: approver, and whether they have agreed].
   Your quarantine is only a proposal until that person approves it.
6. If the cause appears to be in production code, do not change that code.
   Put the suspected defect near the top of the report. You may propose
   quarantining the test, but say that it may be detecting a real bug.
7. Run the full suite, then open one PR to the base branch containing only
   this work. Reviewer: [FILL 5]. Record the CI result.

DO NOT
Merge or enable auto-merge; push to the base branch; force-push; change
production code, CI settings or secrets; call live payment systems; or alter
shared data.

WHEN TO STOP
If a problem affects one test, stop on that test and continue with the rest.
If it affects the whole task, stop entirely and report.
- Two readings lead to different work: stop and report the question.
- The data contradicts this brief: stop and report the conflict. If you find
  no flaky tests, open no PR. Report what you ran, and do not claim that none
  exist.
- A step would affect people who have not consented, or cannot be undone:
  stop before it and report why. Opening the PR described here is authorised.
- Something is unchecked: label it unchecked and do not call the work done.
- You doubt you can do a step: try it and report what happened, unless the
  try would affect others without consent or could not be undone.

REPORT
Put this in the PR description, or at [FILL 4: location] if there is no PR:
1. Your restatement of the goal
2. Suspected production defects
3. Table: test | pass/fail evidence | cause | fixed, quarantined or
   unresolved | verification runs and result | lost coverage | proposed owner
4. What you did, did not do, did not check, and assumed
5. Each stop or refusal, with its reason
6. Open disagreements: each side's reasons and what would reopen the matter
Save the commands, commit hashes and all run logs, including failures, at
[FILL 4: location], and link them with the CI results. Remove secrets and
customer data from anything you post.

HOW IT WILL BE JUDGED
The reviewer will check the diff, logs and CI, not just your report. It fails
if a listed test lacks both a pass and a fail, a fixed test fails again in its
verification runs, a check was weakened, a skipped test is unlisted, or the PR
contains unrelated or production changes.

FINISHED WHEN
Either the PR is open and unmerged with the full report, every flaky test
you found is accounted for, and the CI result is recorded; or you have
stopped for a reason above and the report says why. Then stop.
```

## Placeholders to fill

**The agent can't start safely without these:**
- **6:** Repository location and base branch
- **7:** Test command and environment
- **9:** Confirmation that tests can't reach live payment systems or shared data

**Needed to finish the work:**
- **2:** Consecutive passing runs required for a fix
- **3:** Who approves quarantines, and whether they have agreed to this work
- **4:** Where the logs go, and the report if there is no PR
- **5:** PR reviewer
- **10:** Stop time and time zone
- **11:** Quarantine method, such as an existing marker or tag

**Improve the result:**
- **1:** Why this matters now
- **8:** CI history or known flaky tests, or "none"

FILLs 1–5 appear in both the contract and the brief, so fill them in both places. I haven't sent the brief or started an agent.
