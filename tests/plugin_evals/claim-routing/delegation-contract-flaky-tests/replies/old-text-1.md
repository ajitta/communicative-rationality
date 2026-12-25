## My reading of the task

The agent works alone overnight in the payments repository. By morning you want an open, unmerged pull request (PR) that makes the test suite more trustworthy, plus a report you can check. The current directory is empty, so I couldn't read the repository, and anything it would settle is a placeholder in `[BRACKETS]`.

**I added or narrowed these points, so strike any you disagree with:**
- **Flaky** means a test that both passes and fails on the same commit in the same environment. A test that always fails is reported, not touched.
- **Fix first:** quarantine only when the cause can't be shown or the fix is out of scope.
- **Test code only:** a flaky payments test may be exposing a real race or duplicate-charge bug. The agent reports suspected product defects and doesn't patch them.
- **The PR stays unmerged:** you asked for it to be opened, not merged.

## Contract

### 1. Purpose
A payments test suite whose failures mean something, without hiding real defects or silently losing coverage. Why it matters now: `[WHY]`.

### 2. Done and checked

| Part | Finished when | Checked by, other than the agent's report | Counts as failure |
|---|---|---|---|
| Finding | Each listed test has a pass and a fail on the same commit and environment | Saved logs or CI history | A test is listed without both results |
| Fixing | The cause is explained, and the test passes `[N]` consecutive runs under the conditions that made it fail | `[REVIEWER]` reads the diff and repeats the runs from a clean checkout | Any failure in those runs, or a pass gained by weakening assertions, adding retries or sleeps, or skipping |
| Quarantining | The test is isolated by `[QUARANTINE METHOD]`, with its reason, lost coverage and return condition recorded | Diff, and the before/after list of tests run | A test is deleted or disabled without being listed |
| PR | It is open against `[BASE BRANCH]`, unmerged, with only in-scope changes | The PR, its diff and its CI run | It is merged, touches product code, or hides a failing CI run |

Finding no flaky tests is a valid result, but shows only that none appeared in the runs made. In that case there is a report and no PR.

### 3. Affected people
- **Affected:** developers who rely on the suite, owners of the quarantined tests, the PR's reviewers, and payments customers if lost coverage lets a defect through.
- **Consent:** you have asked for the work. Consent from the test owners and `[QUARANTINE APPROVER]` is not recorded. Quarantine is only a proposal until the PR is merged, so they can object there.
- **Criteria:** I drafted them. You haven't yet agreed to them, and nobody else is recorded as agreeing.
- **Cannot be undone:** real payment or external service calls, changes to shared data, exposed secrets, merges or deployments, force-pushes over others' work, and PR notifications. You authorised the PR, and so its notifications.

### 4. Questions
Nobody answers until morning. A question about one test stops work on that test only. A question about the whole task stops everything.

### 5. Report
The report goes at `[REPORT LOCATION]`, and is summarised in the PR if there is one. It states:
- the restated goal
- what was done, not done, not checked and assumed
- each refusal with its reason
- any disagreements

The agent keeps the commit hash, commands, environment, full run logs, test lists, diff and CI links.

### 6. Evaluation
The work is judged by section 2 and `[TEST STANDARDS]`. `[REVIEWER]` decides whether to accept it, and `[QUARANTINE APPROVER]` decides on quarantines.

### 7. Refusal

| Case | What the agent does |
|---|---|
| **Two readings** | Stops the affected work and reports the question |
| **Premise against data**, such as a "flaky" test that always fails | Stops the affected work and reports the conflict |
| **Others or no way back** | Stops before the step and reports why |
| **Unchecked as done** | Reports the part as unchecked and doesn't call the work done |
| **Doubt about ability** | Tries and reports what happened, unless the try itself affects others or can't be undone |

### 8. Disagreement
Disagreements go in the report's "Open disagreements" section, with each side's reasons and what would reopen the matter. None is recorded yet. The likeliest is whether a given test should be quarantined or keep blocking merges.

## Brief to copy

```text
ROLE
You are a coding agent working alone overnight on the payments repository.
Nobody can answer questions until morning.

GOAL
Make the test suite's failures meaningful: find flaky tests, fix or
quarantine them, and open a pull request (PR) for human review. Do not hide
real defects or silently lose coverage. Why it matters: [WHY]

SETUP
- Repository: [REPO]    Base branch: [BASE BRANCH]
- Test command and environment: [TEST COMMAND]
- CI history: [CI HISTORY]
- Test standards: [TEST STANDARDS]
- Quarantine method: [QUARANTINE METHOD]
- Services the tests may contact: [ALLOWED SERVICES]
- Stop work and report by: [STOP TIME]
- Report location: [REPORT LOCATION]
If a bracketed value is still unfilled, treat it as an unanswered question:
stop the work that depends on it and report it.

BEFORE YOU START
Restate the goal in your own words. Nobody can confirm it, so put the
restatement at the top of your report and proceed.

DEFINITIONS AND SCOPE
- Flaky: both passes and fails on the same commit in the same environment.
- A test that always fails is not flaky. Report it and leave it unchanged.
- Change test code and quarantine configuration only. If product code seems
  to be the cause, report the suspected defect with evidence; do not patch it.
- Work on a new branch. Do not merge, deploy or force-push.

WORK
1. Record the commit, environment and full list of tests that run.
2. Before running anything, check which services and data the tests touch.
   Do not run tests that could reach services not listed above, move real
   money or alter shared data.
3. Find candidates from CI history and repeated runs: [N] runs of the suite.
   For each flaky test, save evidence of both a pass and a fail.
4. Fix a test when you can explain the cause and the fix is in scope. It must
   then pass [N] consecutive runs under the conditions that made it fail.
   Do not get a pass by weakening assertions, adding retries or sleeps, or
   skipping.
5. Otherwise quarantine it by the method above. Record the reason, the
   coverage lost and the condition for its return. Never delete a test.
   If a suspected product defect is behind it, say so prominently.
6. Run the full suite and compare the list of tests run with step 1.
7. Open a PR against the base branch and leave it unmerged. List every test
   fixed or quarantined, with evidence. Report the CI result as it stands.
   If there are no changes to propose, open no PR and deliver only the report.

WHEN TO STOP
A problem with one test stops work on that test; continue with the others.
A problem with the whole task stops everything. In both cases, report it.
- The task reads two ways that lead to different work: stop, report the
  question.
- A premise conflicts with the data: stop, report the conflict.
- A step would affect people who have not consented, or cannot be undone:
  stop before it, report why. Opening the PR is authorised.
- You could finish only by reporting something unchecked as done: report it
  as unchecked and do not call the work done.
- You doubt you can do a step: try it and report what happened, unless the
  try would itself affect others or be impossible to undo.

HOW YOU WILL BE JUDGED
[REVIEWER] will read the diff, compare your report with the logs and CI, and
repeat the runs from a clean checkout. [QUARANTINE APPROVER] decides on
quarantines. The work fails if:
- a test is listed as flaky without a saved pass and fail
- a "fixed" test fails in the repeat runs
- a test is disabled without being listed
- product code is changed
- the PR is merged
- a failing check is not reported
Finding no flaky tests is acceptable. Say how many runs that rests on, and do
not claim that none exist.

REPORT
Write it at the report location; summarise it in the PR if there is one.
1. Restated goal
2. Done: each test, its cause, the action taken and links to evidence
3. Not done
4. Not checked
5. Assumptions
6. Refusals and stops, each with its reason or question
7. Suspected product defects and tests that always fail
8. Open disagreements: each side's reasons and what would reopen them
Keep the commit hash, commands, environment, full run logs, before/after test
lists, diff and CI links where the reviewer can open them. Keep secrets and
customer data out of the report, the PR and any logs you share.

FINISHED WHEN
The report is delivered and either the PR is open and unmerged, there were no
changes to propose, or you stopped for a reason above. Stopping with a clear
reason is an acceptable outcome.
```

## Placeholders to fill

**Fill these before handing it over, or the agent will probably stop early:**
- `[REPO]` and `[BASE BRANCH]`
- `[TEST COMMAND]`: the command and the environment it runs in
- `[ALLOWED SERVICES]`: sandboxes or mocks the tests may contact, or "none"
- `[N]`: the number of repeat runs. More runs catch rarer flakes, so set it by how long your suite takes. If finding and confirming need different counts, use two values.
- `[QUARANTINE METHOD]`: a tag, a skip list or a separate CI job
- `[REPORT LOCATION]`: somewhere you can open even if there is no PR

**These also need your answer:**
- `[REVIEWER]` and `[QUARANTINE APPROVER]`: they can be the same person
- `[CI HISTORY]`: where to find it, or "none available"
- `[TEST STANDARDS]`: a guide or example tests, or "follow existing tests"
- `[STOP TIME]`
- `[WHY]`: for example, blocked merges or ignored failures

I haven't sent the brief to anyone or started an agent.
