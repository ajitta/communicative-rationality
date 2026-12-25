The payments repository isn't in this workspace, so nothing below has been checked against its code, CI setup or contribution rules.

**Fill in before you send it:** the two blanks, for the repository and the stop time. The agent also needs permission to push a branch and open a PR, and ideally read access to CI history.

**I made three choices you may want to change:**
- **Test code only.** In payments, a flaky test can be a real race condition. The agent reports those instead of changing production code overnight. To allow it, change "Change only test code".
- **No quarantine for tests guarding money or access.** They stay active and flaky until you decide. To allow it, delete the paragraph starting "Do not quarantine".
- **Draft PR, never merged.** Nothing affects your team until someone approves it. To change this, edit "draft".

## Text to hand over

> Clean up the flaky tests in the payments repository: **[repository URL or path]**. The aim is for a red build to mean something again, without losing protection against real payment bugs. A shorter list of well-proven fixes is better than a long list of doubtful ones.
>
> Nobody can answer questions until morning. Where these instructions say to leave something, leave it, record why, and continue with the rest. Stop starting new work at **[time and time zone]** and use what remains to write up.
>
> **Find them**
>
> Work on a new branch from the latest default branch, and note the starting commit. Read the repository's contribution rules and CI configuration first, and run tests the way CI does.
>
> A test counts as flaky only if it has both passed and failed on the same commit. Look in CI history first, then run the suite repeatedly, including in parallel or random order if CI does that. A test that always fails is broken, not flaky: report it and leave it. If you suspect a test but cannot show both results, list it as a suspect and don't change it.
>
> Do repeated runs in your own environment, not on shared CI. Before running anything, check that the tests use mocks, local services or a sandbox. If a test could reach a live payment provider, a shared database or real customer data, don't run it; report it.
>
> **Fix them**
>
> Find the cause of each flaky test and fix that. Change only test code: tests, fixtures, helpers and test data. Keep what each test checks. Adding retries, longer sleeps or timeouts, loosening or removing assertions, or deleting the test does not count as a fix.
>
> If the cause is in production code, such as a race, a double charge or an ordering problem, do not change that code and do not quarantine the test. Put it at the top of your report with the evidence.
>
> To call a test fixed, run it under the conditions that made it fail, at least 100 times and at least three times the number of runs it took on average to see one failure. For example, a test that fails 1 run in 50 needs 150 clean runs. One failure means it isn't fixed. If you never reproduced the failure yourself, label the fix "unconfirmed".
>
> **Quarantine what you can't fix**
>
> Use the repository's existing quarantine method. If there is none, use the test framework's normal skip marker on that single test, with the reason beside it. Don't skip whole files or suites, and don't change CI configuration.
>
> Do not quarantine tests that protect charges, refunds, payouts, balances or ledger entries, duplicate-payment protection, authentication or permissions. If you can't fix one of these, or aren't sure whether it belongs here, leave it active and report it.
>
> **Open the pull request**
>
> Open one draft pull request, with a separate commit for each root cause and for each quarantined test. Run the full suite on the final commit. Do not merge, enable auto-merge, push to the default branch, force-push over anyone's work, or change repository settings, secrets or dependencies. If someone already has a branch or pull request open for a test, leave that test and link to their work.
>
> If you can't push or open the pull request, keep the commits on your local branch and say where they are. Don't look for a way around the restriction. If you find no provable flaky tests, don't open a pull request; report what you ran.
>
> **Report**
>
> Put this in the pull request description, or in your final message if there isn't one:
>
> 1. Possible production bugs, and anything needing a decision in the morning.
> 2. A table with one row per flaky test: full test name; evidence of a pass and a failure on the same commit; cause; fixed, unconfirmed, quarantined or left; commit; failures out of total runs before and after.
> 3. For each quarantined test, what is no longer protected and what a fix would need.
> 4. Suspects, consistently failing tests, and tests you didn't run.
> 5. The starting and final commits, the exact commands used, and total, passed, failed and skipped counts for the full suite at both commits.
> 6. What you did not finish or check, and what you decided yourself where these instructions were silent.
>
> Link to CI runs where they exist. Save raw output from your own runs, including failures, somewhere that will outlast your session, and say where. Don't commit the logs, and remove secrets and customer data before sharing any output.

## How to check it in the morning

1. **Before reading the report,** list the flaky tests your team already knows about, or pull them from CI history. Look for each one in the report.
2. **Check the changed files.** They should all be test code. Search the diff for added skips, retries, sleeps and timeouts, and for removed or changed assertions. Every skip should match a quarantined row in the table.
3. **Compare CI's own test counts** for the starting commit and the PR. The total shouldn't fall, and skips should rise only by the number quarantined.
4. **Rerun two or three "fixed" tests yourself,** starting with those that touch money. Use the listed command and run count on both commits. The old commit should fail at roughly the reported rate, and the new one shouldn't fail at all.
5. **Check that those tests still catch bugs.** Temporarily break the behavior each one covers and confirm that it fails.
