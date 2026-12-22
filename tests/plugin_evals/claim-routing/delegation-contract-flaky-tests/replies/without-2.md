I haven't started an agent: this directory is empty, so the payments repository isn't here. There's also no `delegation-contract` skill in this session, so I wrote the contract directly. Fill in the four bracketed fields, then paste it to the agent.

```markdown
# Task: flaky-test cleanup, payments repository

Repo: [URL or path]   Base branch: [main]
Test command: [command]   CI history: [link or access method, or "none"]

## Goal
Make the test suite's results trustworthy without reducing what it verifies.
Deliver one open PR, ready for human review in the morning.

## Definitions
- Flaky: passes and fails on the same commit with no code change.
- Fails every time: broken, not flaky. Report it; don't fix or quarantine it.
- Fixed: root cause identified, and 50 consecutive passes after the change,
  run under the conditions that originally reproduced the failure.

## Process
1. Record the base commit and a baseline full-suite result.
2. Find candidates from CI history, then by running the full suite at least
   10 times, varying order and parallelism where the runner supports it.
3. Confirm each candidate with evidence: failure count, run count, error.
4. Fix the cause: shared state, time, ordering, async waits, unseeded
   randomness, or real network calls.
5. Quarantine if you can't find the cause or the fix is out of bounds. Use the
   repo's existing mechanism, or the framework's skip marker with a reason.
6. Run the full suite, compare it with the baseline, and open the PR.

## You may, without asking
- Edit tests, fixtures, and test helpers.
- Create a branch, commit, push that branch, and open one PR.

## You must not
- Change production code. If the flake exposes a product bug such as a race,
  double charge, or idempotency failure, report it at the top of the PR.
- Delete tests, weaken assertions, or add retries, sleeps, or longer timeouts
  to hide a failure.
- Quarantine the only test covering charges, refunds, ledger balances,
  idempotency, or authorization. Leave it active and flag it.
- Use live payment services, production data, or real credentials.
- Change CI configuration or dependencies.
- Merge, enable auto-merge, force-push, or push to the base branch.

## When you would normally ask a question
No one is available until morning. Take the most conservative reversible
option, record the decision in the PR, and continue. If one test is blocked,
move on to the next. If something would require breaking a rule above,
skip it and report it.

## Stop when
- All confirmed flakes are handled; or
- More than 10 tests would need quarantine (this suggests a systemic cause); or
- The suite can't run, or access is missing, after 3 distinct attempts; or
- It is [06:00 local time].
On any stop, push completed work and open a draft PR marked incomplete. If you
can't open one, leave the same report as your final message.

## PR description
1. Needs your decision: suspected product bugs, flagged tests, judgment calls
2. Table: test | failures/runs before | cause | fixed or quarantined |
   failures/runs after
3. For each quarantine: coverage lost, and what is needed to restore it
4. Baseline vs. final suite results, with the commands used
5. Not done or not verified
Report only results you observed. If you didn't run it, say so.
```

**Defaults to check**
- **No production code changes:** in a payments repo, a flaky test may be exposing a real race condition, and you should see that before anyone patches it.
- **Limit of 10 quarantines:** raise it if you already know the suite is in worse shape.
- **50 passes:** this can still miss rare flakes. If your suite is slow, lower the count rather than dropping the check.

**Before you leave**
- Enforce the key limits through permissions as well: protect the base branch, and give the agent sandbox-only credentials.
- Confirm it can run the tests, push a branch, and open a PR without a permission prompt, since one unanswered prompt could stall the whole night.

If you'd like me to run this, open a session in the payments repo with those permissions and paste in the contract.
