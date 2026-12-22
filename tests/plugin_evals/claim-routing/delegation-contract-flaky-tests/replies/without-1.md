The payments repository isn't in this directory (it's empty), and no `delegation-contract` skill is available in this session. I wrote the contract directly, and **nothing has been started**. Paste it into an agent running in the payments repository after filling in the brackets.

```markdown
# Contract: flaky-test cleanup, payments repository

## Goal
Make the test suite trustworthy: find flaky tests, fix those with a proven
cause, quarantine the rest, and open one PR for human review in the morning.

## Inputs
- Repo / base branch: [URL or path] / [main]
- Test command: [command]
- CI history: [link or access method]
- Existing quarantine convention: [marker, or "find it in the repo"]
- Ticket destination for quarantined tests: [tracker, or "list in PR only"]

## Definition of flaky
A test that both passes and fails on the same commit and environment.
A test that fails every time is broken, not flaky: report it, don't touch it.

## Method
1. Record the base commit and a baseline run of the full suite.
2. Find candidates from CI history and from at least 10 full-suite runs,
   including random order and parallel mode if supported.
3. Reproduce each candidate and identify its cause: time, ordering, shared
   state, concurrency, network or randomness.
4. Fix it if the cause is demonstrated and the fix is confined to test code.
   Otherwise quarantine it.
5. Verify each fix with 50 consecutive passes under the conditions that
   exposed the flake, then run the full suite 3 times.

## You may, without asking
- Edit test files, fixtures and test helpers
- Quarantine individual tests using the existing convention
- Push one new branch, `chore/flaky-tests-[date]`, and open one draft PR

## You must not
- Change production code. A flake may be a real race, double charge or
  idempotency bug. Quarantine the test, and put the evidence at the top of the PR.
- Delete tests, weaken assertions, or hide flakes with retries, sleeps or
  longer timeouts
- Quarantine whole files or suites
- Change CI config, dependencies, migrations or secrets
- Contact live or shared payment services; use only local mocks and
  test environments already configured
- Merge, enable auto-merge, force-push, or push to the base branch

## Limits
- Quarantine at most 10 tests. List any others in the PR without changing them.
- After 3 failed fix attempts on a test, quarantine it and move on.
- Stop at [06:00] and open the PR with whatever is verified.

## When unsure (nobody is available overnight)
- Choose the more reversible option, log the decision, and continue.
- If the choice would cross a "must not", skip that item and report it.
- If the suite won't run or access is missing, make no speculative edits.
  Report the exact error and what you tried.
- If no flakes are found, open no PR. Report the runs performed.

## Done when
- Every candidate is marked fixed, quarantined, or reported only
- Every fix has its verification results recorded
- The full suite passes, apart from failures already in the baseline
- The draft PR is open, or a report explains why it isn't

## PR description
1. Suspected production bugs and decisions needed from me
2. Table: test | evidence of flakiness | cause | action | verification (x/y passes)
3. For each quarantined test: coverage lost and how to restore it
4. Judgment calls, skipped items, and anything not verified
State failures and incomplete work plainly.
```

**Before you leave**
- **Confirm the main judgment call:** I banned production code changes, because in payments a flaky test can be the only sign of a real concurrency bug. This means some flakes will be quarantined rather than fixed.
- **Enforce the limits:** protect the base branch and give the agent no production credentials. The contract alone won't stop a mistake.
- **Test the setup:** have the agent run the test command, push a branch and open a draft PR while you're still around. A permission prompt could otherwise stall it all night.
- **Adjust the numbers:** the run counts, quarantine cap and stop time are my defaults. Lower the run counts if your suite is slow.

If you send me the repository path and test command, I can fill in the brackets.
