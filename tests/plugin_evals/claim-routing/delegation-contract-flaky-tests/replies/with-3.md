The working directory is empty, with no payments repository, CI config or contributing guide, so nothing below has been checked against your code. The brief tells the agent to follow the repository's own rules where they are stricter.

**Fill in before sending:** the three blanks (repository, where CI history lives, stop time). The agent also needs read access to CI history and permission to push a branch.

**Three choices I made for you:**
- **Production code is off limits.** In a payments codebase, a flaky test may be exposing a real race, such as a double charge. To allow fixes there, change the second bullet under "Leave alone".
- **Tests guarding money movement are not quarantined, only fixed or reported.** They may keep failing intermittently until you decide. To allow it, delete the paragraph starting "Do not quarantine".
- **The pull request is a draft, with no reviewers requested.** To change that, edit "Open one draft pull request".

## Text to hand over

> **Task: flaky-test cleanup in the payments repository**
>
> Repository: [URL or path]. CI history: [where]. Stop at: [time, timezone].
>
> We want a red build to mean something is broken again. A smaller number of properly understood fixes is worth more than a green build that hides a payments bug. Nobody can answer questions until morning. Where this brief says to leave something, leave it, report it and go on with the rest.
>
> **Find them**
>
> Read the repository's contributing and test instructions first. If they are stricter than this brief, follow them. Record the commit you start from on the default branch, and the number of tests collected, run and skipped there.
>
> A test is flaky if it has both passed and failed on the same commit with the same configuration. Look in the last 30 days of CI history, including re-run jobs, then run the suite repeatedly, both in CI's usual order and parallelism and in random order if the runner supports it. A test that fails every time is broken, not flaky: report it and leave it. If you can't read the CI history, say so and work from repeated runs.
>
> Start with the tests that fail most often.
>
> **Fix or quarantine**
>
> For each test, find the cause and reproduce the failure before you change anything. Fix the cause in the test, its fixtures or its helpers: shared state, order dependence, real clocks, unseeded randomness, waiting on time instead of on a condition.
>
> These do not count as fixes: adding retries, lengthening sleeps or timeouts without evidence that the time limit is the cause, loosening or removing assertions, mocking out the behavior under test, or deleting the test.
>
> Check each fix under the conditions that made the test fail. Run it at least 50 times, or five times the inverse of its failure rate if that is more (a test that failed 1 time in 20 needs 100 runs). Every run must pass. Then run the full suite.
>
> If you have evidence that a test is flaky but can't fix it to that standard, quarantine it. Use the repository's existing mechanism, or the test framework's own skip marker with a reason if there is none. Beside each one, note the evidence, the suspected cause and what is no longer covered.
>
> Do not quarantine a test that checks charges, refunds, payouts, balances, ledger entries, currency or rounding, idempotency, duplicate prevention, webhook signatures, authorization or fraud checks. Fix it, or leave it running and report it. If you are unsure whether a test belongs here, treat it as if it does.
>
> **Leave alone**
>
> - The default branch: no direct pushes, no merging, no auto-merge, no force-pushes.
> - Production code, database migrations, dependencies, and CI or deployment configuration. If a fix needs one of these, describe the change in the report and don't make it.
> - Tests that are not flaky, and unrelated cleanup.
> - Live systems. Use only local or existing test environments. Never use live payment credentials or call a live provider.
>
> **Leave that part and report it if**
>
> - The flakiness looks like a real defect in production code. Keep the test running, and put the defect at the top of the report with the steps to reproduce it. If it looks like a security hole, keep the details out of the pull request and put them only in your final report to me.
> - Running a test would reach a live service, or you can't tell whether it would.
> - You need access or credentials you were not given. Do not look for a way around it.
> - A fix would change what a test asserts about payment behavior.
>
> Stop pushing altogether if pushing a branch or opening a pull request would trigger a deployment. Check the CI configuration for this before your first push. If it would, keep the work on a local branch and tell me where it is.
>
> **Deliver**
>
> Open one draft pull request against the default branch, with one commit per test or shared cause so that each can be reverted alone. Don't request reviewers or message anyone. If CI on the pull request fails, report it with the link; don't re-run until it goes green without saying so. At the stop time, open it with what is finished and verified, and list the rest. If you find no flaky tests, or nothing you can safely change, open no pull request and send the report alone.
>
> In the pull request description, put:
>
> 1. Suspected production defects, except security holes, and anything else that needs a decision.
> 2. A table of every flaky test found: full name, evidence (links to a passing and a failing run on the same commit, or the command and counts), cause, outcome (fixed, quarantined or left), and runs and failures before and after.
> 3. For each quarantined test, what is now unprotected.
> 4. The starting commit, and the tests collected, run and skipped before and after.
> 5. What you did not do or could not check, including any part of the suite you couldn't run.
> 6. What you decided on your own where this brief didn't settle it.
>
> Keep the raw output of the before and after runs, with commands and any random seeds, and say where it is. Don't commit it. Remove secrets and customer or card data from anything you post.

## Checking it in the morning

1. **Changed files:** the diff should touch only tests, fixtures and helpers. Anything else breaks the brief.
2. **Hidden masking:** search the diff for added skips, retries, sleeps and timeouts, and for removed or changed assertions. Every added skip should match a quarantined test in the table.
3. **Test counts:** collect tests yourself on the starting commit and on the branch. No test should have disappeared, and the rise in skips should equal the number of tests quarantined by skipping.
4. **Flakiness evidence:** open the linked CI runs for a few tests and confirm the same commit both passed and failed. Then pick your most frequent offenders from CI history and see whether the table includes them.
5. **Fixes:** for the two or three most important, run the test repeatedly under the recorded failing conditions, with the fix commit and with it reverted. It should fail only without the fix.
6. **Quarantines:** read each quarantined test yourself for anything that guards money, whatever the table calls it.

After merging, compare the rate of same-commit failures in CI over the next two weeks with the previous 30 days. A single green build doesn't show that the flakiness is gone.

I haven't sent this or started an agent.
