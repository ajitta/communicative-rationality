The payments repository isn't in this workspace: the directory is empty. I couldn't check its test setup, contribution rules or any existing quarantine convention, so the text tells the agent to find those itself.

**Fill in before sending:** the three blanks (repository, stop time, and where CI history can be read).

**My choices, which you can change:**
- **Production code is off limits.** In payments, a flaky test may be exposing a real race or double charge. If you want such fixes attempted, change "Change test code only".
- **Some tests aren't quarantined.** If a test is the only cover for money movement, it stays active and is reported. If you'd rather have a quiet build, delete that bullet.
- **The PR is a draft and nobody is asked to review it.** If you want it ready for review, change "draft".

## Text to hand over

> **Task: clean up flaky tests in the payments repository**
>
> Repository: **[URL or path]**. Work from the latest default branch. CI history: **[where to read it, or "not available"]**. Stop starting new work at **[time and time zone]**, and use what remains to finish the PR and report.
>
> **Purpose.** We want a red build to mean something is broken again. A test that passes because it now checks less is worse than a flaky one. Nobody can answer questions overnight, so where this text says to leave something, leave it, report it and carry on with the rest.
>
> **Before you start.** Read the repository's contributor and agent instructions, its CI configuration, and any existing convention for skipping or quarantining tests. Follow them. If they conflict with this text, take the more restrictive rule and report the conflict.
>
> **Find the flaky tests**
> - A test is flaky if it has both passed and failed on the same commit with the same configuration. Use CI history where you can, and repeated local runs, including random order and parallel runs if the test runner supports them.
> - A test that fails every time is broken, not flaky. Report it and leave it alone.
> - Before repeating any test, check what it connects to. Do repeated runs only against local or mocked services. If a test reaches a live or shared service, such as a payment provider's sandbox or a shared database, don't loop it. Report it.
> - Do not trigger repeated CI runs. Other people use those runners.
>
> **Fix or quarantine each one**
> - Fix it if you can name the cause and the fix removes it: for example uncontrolled time, shared state, order dependence, or an unawaited operation.
> - These do not count as fixes: retries, longer sleeps or timeouts, weaker or deleted assertions, or mocking out the behaviour under test.
> - To verify a fix, run the test under the conditions that made it fail. Run it at least 100 times, or five times the average number of runs per failure you saw before, whichever is more. For example, if it failed 1 run in 40, run it 200 times. It must pass every time. Then run the full suite.
> - If you can't find the cause or can't verify a fix, quarantine that single test, not its file or suite. Use the repository's existing mechanism, or otherwise the test framework's own skip marker. Put the reason and the observed failure rate beside it.
> - Make one commit per test, or per shared cause, so that each can be dropped separately.
>
> **Leave these alone and report them**
> - **The cause appears to be in production code**, such as a race, a missing lock or a non-idempotent operation. Don't fix it and don't quarantine the test. Put it at the top of your report with the evidence.
> - **The test is the only one covering** charges, refunds, payouts, balances, idempotency or authorization, and you can't fix it. Don't quarantine it. If you can't tell whether other tests cover the same behaviour, treat it as the only one.
> - **The fix would need** a change to CI configuration, dependencies, database migrations, or test helpers shared with other repositories.
> - **The work would need** credentials or access you weren't given.
>
> **Limits.** Change test code only. Push only to your own new branch. Don't merge, enable auto-merge, force-push, touch other people's branches or PRs, or create tickets. Don't put secrets or customer data in commits, logs or the PR.
>
> **Done means**
> - One draft PR against the default branch, with no reviewers requested by you. Its CI run has finished, and any failure is explained in the PR. Don't rerun CI to turn it green.
> - Every flaky test you found appears in the PR description as fixed, quarantined or left alone.
> - If nothing needs changing, don't open a PR. Just report. If you can't open one, leave the branch and say what blocked you.
>
> **Report, in the PR description and in your final message**
> 1. Suspected production bugs, and anything else that needs a decision.
> 2. A table with one row per test: full test name, evidence of flakiness (CI links or failures/runs, with commit), cause, outcome, commit, and failures/runs afterwards. For each quarantined test, add what is no longer checked.
> 3. What you didn't do or check, including parts of the suite you couldn't run and causes you suspect but didn't confirm.
> 4. What you decided on your own where this text or the repository didn't settle it.
>
> For each test, record the exact commands, commit, random seeds and raw output from before and after. Keep these outside the commits and say where they are.

## How to check it in the morning

Don't rely on the PR table alone. Check it against these:

1. **Files changed:** run `git diff --stat origin/<default>...<branch>`. Anything outside test code breaks the terms.
2. **Test counts:** compare total and skipped tests in the PR's CI run with the latest default-branch run. Skips should rise by exactly the number of quarantined tests, and the total shouldn't fall. If the mechanism excludes tests rather than skipping them, the total should fall by exactly that number.
3. **Disguised fixes:** search the diff for added `retry`, `sleep`, `timeout` and skip markers, and for removed assertions. Each needs an explanation you accept.
4. **Flakiness claims:** open the CI links for a few tests and confirm there was a pass and a failure on the same commit.
5. **Fixes:** pick two or three, starting with anything that touches money. Run the recorded command yourself on the default branch and then on the PR branch. The old version should fail at about the reported rate, and the new one shouldn't fail.
6. **Quarantines:** read each skipped test and decide whether you can merge without that check. Drop the commit if not.
