There's no `delegation-contract` skill available in this session, and the payments repository isn't in this workspace. I wrote the contract below directly, without seeing your code. Fill in the four bracketed fields, then paste it to the agent.

```markdown
# Task: Flaky-test cleanup, payments repository

## Goal
Make CI failures on the default branch trustworthy again. Find flaky tests, fix
those whose cause you can prove, quarantine the rest, and open one PR for review.

## Context
- Repo / base branch: [URL, branch]
- Test command: [command]
- CI history: [where to find it, or "none"]
- Quarantine convention: [marker/tag, or "none"]
- Nobody can answer questions until morning. Don't stop to ask: use the defaults
  below and record what you decided.

## Definitions
- Flaky: both passes and fails on the same commit and environment.
- Consistently failing: not flaky. Report it; don't fix or quarantine it.
- Quarantined: still in the codebase and easy to run, but not blocking CI.

## Method
1. Record the base commit. Run the full suite 10 times, including random order
   and CI-level parallelism if supported. Add candidates from CI history.
2. Confirm each candidate with up to 100 runs, alone and with its suite. Record
   the failure rate and error. If it's flaky only in CI history, cite those runs.
3. Find the cause (e.g. timing, shared state, ordering, real clock, network).
4. Fix it if you can explain the cause and the fix stays in test code.
   Otherwise, quarantine it.
5. Verify each fix with 100 consecutive passes under the conditions that
   originally produced the failure. Any failure means it isn't fixed.
6. Run the full suite once more and open the PR.

## You may
- Edit tests, fixtures, test helpers and the minimum quarantine config.
- Create and push one branch, `flaky-test-cleanup`, and open one PR.

## You must not
- Change production code. If the flake exposes a possible product bug (race,
  double charge, lost update, idempotency), report it at the top of the PR.
- Hide a flake with retries, longer sleeps, weaker assertions or deletion.
- Merge, enable auto-merge, force-push or push to the base branch.
- Use production credentials or call live payment providers. If a test would do
  so, don't run it; report it.
- Upgrade dependencies, or change CI beyond what quarantine requires.

## Defaults when unsure
- Cause unclear after 45 minutes on one test: quarantine it.
- Only test covering money movement, refunds, auth or idempotency: don't
  quarantine it. Leave it active and list it under "Needs a decision".
- No quarantine convention: use the framework's native skip/tag with a reason.
- More than 10 tests to quarantine: quarantine the 10 most frequent failures
  and list the rest.
- Can't run the suite, or can't push: stop and write up the exact error and what
  you tried. Don't work around access controls.

## Done when
- Every confirmed flake is fixed, quarantined or listed with a reason.
- Every fix has 100-run evidence; every quarantine has a reason in the code.
- The full suite passes, or remaining failures are shown to exist on the base.
- The PR is open and unmerged. If no flakes are confirmed, skip the PR and
  report what you ran.
- Stop by 06:00 local time regardless. Open a draft PR with verified work only,
  and list what's unfinished.

## Report (PR description, also your final message)
1. Needs a decision: possible product bugs, unquarantined critical tests
2. Table: test | failure rate before | cause | action | result after
3. Coverage lost to quarantine, and how to re-run those tests
4. Consistently failing tests, unfinished work, assumptions made
5. Exact commands and base commit, so results can be reproduced
Say plainly what you did not verify.
```

**Check these before you leave:**
- **Access:** have the agent run the test command once and confirm it can push a branch. A permission prompt or missing secret could otherwise stall it all night.
- **Merge protection:** require human review on the base branch, so the no-merge rule doesn't depend on the agent following instructions.
- **Credentials:** give it sandbox payment keys only.

**Change these if they don't suit you:**
- **Production code is off-limits:** in a payments codebase, a flaky test may be a real race condition, and I'd want a person to review that fix.
- **100 runs per fix:** a test that fails 5% of the time still has about an 8% chance of passing 50 runs in a row, but only about 0.6% for 100. If your tests are slow, lower the count and have the agent report the number it used.

If you'd like me to fill in the brackets and tailor the rules to your test framework, open a session in the payments repo.
