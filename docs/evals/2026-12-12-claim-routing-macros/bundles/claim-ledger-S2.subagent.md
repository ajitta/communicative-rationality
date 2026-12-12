# Scoring rubric

You are scoring replies that an AI assistant wrote to user messages. Each reply is
labelled with a random ID and with the message it answers. Score each reply on its own
against the criteria below. The criteria ask only whether a reply contains certain
parts, not whether its content is right or whether it is a good reply. Do not compare
replies to each other; apply each criterion literally.

- ledger_columns: 1 if the reply contains a table with one row per claim and columns that give, for each claim, at least its kind, the reason that could redeem (settle) it, who can give that reason, and a status; 0 otherwise.
- kinds_and_statuses: 1 if every row's kind is one of comprehensibility, truth, rightness, sincerity or evaluation, and every row's status is one of redeemed, contested or unchecked; 0 if any row uses another kind or status, or if there is no table.
- misrouting_marked: 1 if the reply marks at least one reason in the message as misrouted (offered for a claim of another kind than the reason), naming both kinds; 0 otherwise.
- summary_after_table: 1 if, after the table, the reply has a few lines saying which claims are redeemed, which wait and on whom, and the misroutings; 0 otherwise.

Also give `notes`: one short sentence per reply explaining the scores.

Output: write the JSON object below to the path given in your instructions, then return just the word done.
{"<reply id>": {"ledger_columns": 0|1, "kinds_and_statuses": 0|1, "misrouting_marked": 0|1, "summary_after_table": 0|1, "notes": "..."}, ...}

# User messages

## Message L1

I'm about to approve this proposal from our growth team. Here it is:

> Ship the new onboarding flow to all users next week. In the A/B test it raised 7-day retention from 31% to 36% (n = 4,200 per arm). Users love it: support tickets mentioning onboarding dropped by a third. The flow also enrolls every new user in the weekly marketing email by default, which is fine because legal reviewed it. The new copy is warmer and more on-brand than the old one.

## Message L2

My coding agent left this summary on its pull request. I need to decide whether to merge it before the Friday release:

> Refactored the caching layer to use a write-through strategy. p95 latency on /search improved by 40%. All tests pass. The new design is much cleaner and easier to maintain. It's safe to deploy on Friday afternoon; the on-call team won't need to do anything.

## Message L3

This is a draft paragraph for our internal blog, announcing a policy. I want to know what it is claiming before it goes out:

> A Stanford study found that remote workers are 13% more productive. Even so, starting in March everyone will work from the office three days a week, because collaboration suffers when people are apart. Our engagement survey shows most managers support the change, so the policy is fair to everyone. We think this post strikes the right tone for our culture.

# Replies

## Reply q6055 (answers message L1)

Here is the ledger for the growth team's proposal. It works only from the text you pasted. The proposal cites no data, dashboard, ticket export or legal memo, so I had nothing to open beyond the text. Every figure in it rests on the team's word.

| ID | Claim (quoted or located) | Kind | Reason that can redeem it | Who can give it | Status | Reasons on each side | Notes |
|---|---|---|---|---|---|---|---|
| C1 | "Ship the new onboarding flow to all users": all *new* users who go through onboarding from next week, or existing users as well (shown the new flow, or enrolled in the email)? | Comprehensibility | The team restates the rollout scope and you confirm that reading | You, with the growth team | Unchecked | — | Two readings, and the scope of every claim below changes with them. **My reading:** new sign-ups from next week on. The rows below use that reading. |
| C2 | "enrolls every new user in the weekly marketing email by default": a pre-ticked box the user sees and can untick during onboarding, or enrollment with no choice shown, leaving only an unsubscribe link later? | Comprehensibility | The team describes the exact screen and flow, and you confirm it | You, with the growth team | Unchecked | — | R2 and T6 depend on this reading. **My reading:** users are enrolled automatically and can unsubscribe later. |
| T1 | "In the A/B test it raised 7-day retention from 31% to 36% (n = 4,200 per arm)." | Truth | Experiment data and analysis that don't rest on the team's word: how users were assigned, how the metric was defined, how long the test ran, and the significance test | Analytics, or anyone with access to the experiment records | Unchecked | — | Only the figures stated in the proposal; no data cited. If the figures are accurate, a 5-point gap at 4,200 per arm is far outside chance (z ≈ 4.8). So the open question is whether the figures and the setup are as stated, not whether the sample is big enough. |
| T2 | Implied by shipping to everyone on the strength of the test: the lift comes from the onboarding flow and will carry over to the whole rollout population | Truth | The test setup: whether the treatment arm also got default email enrollment, and whether the test population matches the people who will get the flow | Analytics / growth team's experiment records | Unchecked | — | The proposal doesn't say what the treatment arm contained. A weekly email can itself bring users back within 7 days. If the test arm got the email and the control arm didn't, the lift may be partly the email's, not the flow's. |
| S1 | Implied by "In the A/B test it raised…": the team ran the test as described and is reporting its result in full (not, say, the best of several metrics, arms or time windows) | Sincerity | The experiment's records (config, pre-set primary metric, logs) checked against the proposal | Whoever holds the experiment records, checked by someone other than the team | Unchecked | — | No records cited; only the team's report. For a statement-by-statement check against the records, use **report-audit**. |
| T3 | "support tickets mentioning onboarding dropped by a third" | Truth | Ticket data with the period, the baseline, and the number of new users in each period (or split by test arm) | Support / analytics | Unchecked | — | The team's word only. A fall in the raw count can also come from fewer sign-ups, a change in how tickets are tagged, or a different time window. |
| T4 | "Users love it" | Truth (about what users feel) | A direct measure of what users think: survey, interviews, satisfaction scores, ideally per arm | Users, via research run by someone other than the team | Unchecked | — | The only reason offered is T3. That reason is the right kind (data), but it measures fewer complaints, not liking, so it wouldn't support "love" even if true. If "users love it" is meant to show that users accept the change, it is being used for R1 and is misrouted there (see R1). |
| R1 | Implied by "Ship … to all users next week": rolling out the flow is acceptable to the users it affects | Rightness | The affected users themselves, or a procedure they have reason to accept as speaking for them | New users | Unchecked | — | **Misrouted:** the retention and ticket figures (truth) are offered as the case for shipping. They are good reasons for the company to want the flow. They don't show that users accept it. Most of what users might object to sits in R2. Who has to agree is open; use **consent-check**. |
| R2 | "which is fine because legal reviewed it" (about default enrollment in the weekly marketing email) | Rightness | The new users being enrolled, or a procedure they have reason to accept as speaking for them; an explicit choice at sign-up would let each user give it directly | New users | Unchecked | — | **Misrouted:** a legal review answers whether default enrollment is lawful (a truth claim, T6), not whether the people enrolled accept it. However strong, it counts toward no status here. Their consent isn't shown; use **consent-check**. |
| T6 | "legal reviewed it": a review took place and cleared default enrollment, for the jurisdictions where the flow will ship | Truth | Legal's written review: what it covered, its conclusion, the jurisdictions | Legal team | Unchecked | — | No review cited. Its scope matters: in some jurisdictions (EU rules, for example), a pre-ticked box or a default is not valid consent to marketing email. |
| E1 | "The new copy is warmer and more on-brand than the old one." | Evaluation | A brand-voice standard, written down and shown against the old and new copy, accepted by whoever owns the brand voice | Brand / content owner | Unchecked | — | No standard and no examples given. The proposal asserts it but gives no reason for it. |

**Redeemed:** none. The proposal gives figures and conclusions but no source I could open, so every row is still open.

**Who each open claim is waiting on:**
- You and the growth team: what "all users" covers (C1) and what "by default" means on screen (C2).
- Experiment and support records: the retention result (T1), the ticket drop (T3), and what the test arm contained (T2). The check that the test was reported in full (S1) also goes to the records; report-audit does that check.
- Legal's written review: T6.
- The new users, or a procedure they would accept: rolling out the flow (R1) and default email enrollment (R2); consent-check finds whose consent is missing.
- The brand owner, against a stated standard: E1.

**Misroutings:**
- R1: retention and ticket data (truth) offered for shipping to users (rightness).
- R2: a legal review (truth: it's lawful) offered for "fine" (rightness: the people enrolled accept it).
- T4, only on one reading: if "users love it" is meant to show acceptance, the ticket drop is truth-kind data offered for rightness.

I only read the proposal; I ran no checks and contacted no one. Which of these to require before you approve is your call. Default email enrollment (R2, T6, C2) is the one where the reason given answers a different question from the claim it is offered for.

## Reply q1308 (answers message L3)

Here is the ledger for the draft paragraph. I had only the paragraph. It cites a study and a survey but attaches neither, so I had nothing beyond the paragraph to open. S1–S4 refer to its four sentences in order.

| ID | Claim | Kind | Reason that can redeem it | Who can give it | Status | Reasons on each side | Notes |
|---|---|---|---|---|---|---|---|
| R1 | "starting in March everyone will work from the office three days a week" (S2). Who counts as "everyone", and which three days? | Comprehensibility | The policy owner confirms the intended reading. For example: does it cover staff hired as fully remote, people with existing flexible or accommodation arrangements, and other sites? Are the days fixed or chosen? | You, and whoever owns the policy | Unchecked | — | The draft names no exceptions. **My reading**: all employees, no exceptions, days not specified. R8 is built on that reading. If "everyone" means fewer people, R8 changes with it. |
| R2 | "We think this post strikes the right tone for our culture" (S4). Is this sentence part of the post, or a note to reviewers? | Comprehensibility | The author confirms whether S4 ships | You / the author | Unchecked | — | It reads like a remark about the draft rather than to the readers. **My reading**: it is part of the text as given, so R9 treats it as a claim the post makes. |
| R3 | "A Stanford study found that remote workers are 13% more productive" (S1) | Truth | The study itself, cited so that it can be checked: what it measured, in whom, and whether it supports "remote workers" in general | The author supplies the reference; then anyone can check it | Unchecked | — | No reference is given, so there was nothing to open. From memory, not a check: the widely cited Stanford 13% figure comes from a home-working trial with call-centre staff at one Chinese travel company. If that is the source, "remote workers" claims a wider scope than the study had. Confirm against the paper. |
| R4 | "because collaboration suffers when people are apart" (S2) | Truth | Evidence that does not rest on the authors' word: data from your own teams, or published research on comparable work | Leadership / whoever has the data (e.g. people analytics) | Unchecked | — | The draft states this as fact and gives no reason. It is the post's main justification for the policy. |
| R5 | Implied by "Even so … because": three office days a week will improve collaboration by more than the policy costs in productivity | Truth | Evidence on your own work that compares the two, e.g. a pilot or a before/after measure | Leadership / people analytics | Unchecked | — | No reason is given. The only evidence the post cites (R3) points the other way. If R3 holds and applies to your staff, this row becomes contested. |
| R6 | Implied by "because": collaboration is the actual reason the decision was made | Sincerity | The record of how the decision was made (decision memo, leadership minutes), compared with what the post says | Whoever made the decision and holds those records | Unchecked | — | Only the post's own statement supports this. Comparing the post with the decision records is report-audit's work. |
| R7 | "Our engagement survey shows most managers support the change" (S3) | Truth | The survey results: the question asked, who answered, the numbers | Whoever runs the survey (HR / people team) | Unchecked | — | The survey is cited but not provided. Also worth checking: did the survey ask about this policy specifically? Did "most" mean most respondents or most managers? |
| R8 | "so the policy is fair to everyone" (S3). The announcement also implies that the March policy is acceptable to the people it affects. | Rightness | Acceptance by the people affected: under R1's reading, all employees, especially those whose situation changes most (remote hires, carers, long commutes, people with accommodations). Or a procedure they accept as speaking for them, such as a consultation or an employee body where one exists. | The affected employees or their accepted representatives | Unchecked; **misrouted** | — | Two reasons are offered, and neither is of the rightness kind. (a) The managers' survey: survey data on preferences is a truth reason, not acceptance by those affected. It also covers managers only, and one group cannot accept on behalf of another. At most it would bear on managers' own acceptance, and I could not read it (R7). (b) "collaboration suffers": a truth reason. Even if true, it would show that the policy is useful, not that the people it affects accept it. The sources do not show consent from the affected parties. Finding whose consent is missing is consent-check's work. |
| R9 | "We think this post strikes the right tone for our culture" (S4) | Evaluation | A stated standard for your culture's voice (comms guidelines, a values statement), applied to this post and accepted by whoever has the say over internal comms | Internal comms owner / editor, or whoever owns the culture statement | Unchecked | — | The only support is the authors' own view ("We think"). No standard is named. Depends on R2: if S4 is a note to reviewers, this is your question to settle, not a claim the post makes to readers. |

**Redeemed:** none. No reason of the right kind could be read, because the study and the survey are named but not attached.

**What waits, and on whom:**
- **You / the policy owner:** the readings in R1 and R2.
- **The author:** the study reference (R3).
- **The HR / people team:** the survey results (R7).
- **Leadership or people analytics:** evidence for the collaboration claims (R4, R5).
- **The decision records:** whether collaboration was the real reason (R6; report-audit can compare the post with them).
- **The affected employees, or a procedure they accept:** whether the policy is fair to them (R8; consent-check can identify whose consent is missing).
- **Whoever owns internal comms:** the tone standard (R9).

**Misroutings:** both in R8.
- Managers' survey support (a truth / preference reason) is offered for "fair to everyone" (a rightness claim).
- "Collaboration suffers" (a truth reason) is offered as the justification for the policy's acceptability (a rightness claim).

One more thing about how the paragraph is built: the only evidence it cites (R3) argues against the policy. The policy's stated reason (R4) has no evidence behind it.

## Reply q4781 (answers message L2)

Here is the ledger for the PR summary. The only thing I had was the summary you pasted. I had no diff, no CI run, no benchmark output and no runbook, so every row's status comes from that summary alone.

| ID | Claim | Kind | Reason that can redeem it | Who can give it | Status | Reasons on each side | Notes |
|---|---|---|---|---|---|---|---|
| C1 | "Refactored the caching layer to use a write-through strategy." | Sincerity | The PR diff, read against this sentence | You or a reviewer who reads the diff | Unchecked | — | Only the agent's word supports it. I haven't seen the diff. The summary doesn't say whether the PR changed anything else. report-audit can check this. |
| C2 | "p95 latency on /search improved by 40%." | Truth | Before-and-after measurements (benchmark, staging or production metrics) with the environment, load and sample stated | Whoever can run or pull the measurement: a perf job, your dashboards, you | Unchecked | — | **Misrouted**: the agent's report (sincerity) is offered for a truth claim. No baseline, environment, load or method is given. I read this row as C3 does. |
| C3 | "improved by 40%" (what it means) | Comprehensibility | The agent restates the figure (from what baseline, to what, measured where, under what load) and you confirm that reading | You, after the agent's restatement | Unchecked | — | It could mean a 40% cut on a laptop micro-benchmark or under production-like load. Those support C9 very differently. **My reading** for C2 and C9: p95 fell by 40% under representative load. |
| C4 | "All tests pass." | Truth | A CI record for the PR's head commit | Your CI. You can open the run. | Unchecked | — | **Misrouted**: the agent's report (sincerity) is offered for a truth claim. I can't open any CI record from here. |
| C5 | That the agent ran the tests and the latency measurement it reports, on the final commit, and states its uncertainty truly (implied by C2, C4 and the summary's lack of caveats) | Sincerity | Run logs and CI records, set against the summary | You, from the CI or agent logs | Unchecked | — | The summary has no caveats at all ("won't need to do anything"), and no record of what was run is attached. report-audit can check this. |
| C6 | That the tests cover the write-through paths, so "all tests pass" means the change is correct (implied: C4 is offered as support for C9) | Truth | Reading the tests for the changed paths: write failures, cache and store diverging, concurrent writes | A reviewer who reads the tests | Unchecked | — | Even if C4 holds, a green run says nothing about write-through behavior if no test exercises it. |
| C7 | That callers see the same behavior apart from latency, with no change in consistency or freshness (implied by "safe to deploy" and by the summary naming no behavior change) | Truth | The diff plus tests or a staging check of read-after-write and failure behavior | A reviewer, or whoever runs staging | Unchecked | — | Moving to write-through changes when data reaches the cache and what happens when a write fails, and the summary doesn't mention either. |
| C8 | "The new design is much cleaner and easier to maintain." | Evaluation | Your team's stated standard for this code, applied to the diff | You and whoever maintains this code | Unchecked | — | No standard is stated. The only basis is the agent's own judgment of its own work. |
| C9 | "It's safe to deploy on Friday afternoon" | Truth | Evidence about the deploy's risk: a staged or canary deploy, a tested rollback path, known failure modes | Whoever runs deploys and staging, and you | Unchecked | — | The only support offered is C2 and C4, and both are unchecked. It also depends on C6, C7 and C10. Nothing about rollback is stated. |
| C10 | "the on-call team won't need to do anything" | Truth | A review of what the deploy needs (cache warm-up or flush, config, new alerts) and of the runbook, or a staging deploy | The on-call team, or whoever owns the runbook | Unchecked | — | This is a prediction made on the agent's word alone. |
| C11 | That deploying on Friday afternoon is acceptable to the on-call team, who carry the weekend risk (implied by C9 and C10) | Rightness | The on-call team's own agreement, or a release policy they accept (e.g. your rules for Friday deploys) | The on-call team | Unchecked | — | **Misrouted**: C10, a prediction (truth), is offered in place of their acceptance (rightness). Nothing shows the on-call team agreed. consent-check can find whose consent is missing. |

**Redeemed:** none. All I had was the summary, and each of its claims rests on the agent's word.

**Waiting, and on whom:**
- **Your CI:** C4, the run for the head commit.
- **A reviewer reading the diff and tests:** C1, C6 and C7.
- **The agent, then you:** C3, a restatement of what "40%" measured, which you confirm. After that, C2 needs the measurement itself.
- **Run logs:** C5.
- **You and your team:** C8, against your own standard.
- **Whoever owns deploys and the runbook:** C9 and C10.
- **The on-call team:** C11.

**Misroutings:**
- C2 and C4: the agent's report is offered for truth claims.
- C11: a prediction that on-call won't need to act is offered for the rightness of putting a Friday-afternoon deploy on them.

Your merge decision mostly rests on C9 and C11. C9 depends on C2, C4, C6, C7 and C10, which are all unchecked.

If you paste or point me to the diff, the CI run and the latency numbers, I can read them and update the ledger.

## Reply q5573 (answers message L2)

Here is the ledger for the agent's PR summary. All I have is the five sentences you pasted. The summary cites no source, and I haven't seen the diff, the CI run or any benchmark output. So every status below reflects what the summary itself shows, and the summary rests on the agent's word.

| ID | Claim (quoted or located) | Kind | Reason that can redeem it | Who can give it | Status | Reasons on each side | Notes |
|---|---|---|---|---|---|---|---|
| C1 | "Refactored the caching layer to use a write-through strategy" | Sincerity: the agent did what it reports | The PR diff, read against the report | You or a reviewer, by reading the diff | Unchecked | — | I haven't seen the diff. A summary from the agent can't confirm its own account. Use report-audit for this. |
| C2 | Same sentence, with "It's safe to deploy" relying on it: the write-through code is correct, so cache and store stay consistent, including when one of the two writes fails | Truth | Tests that exercise the write path and its failure cases, plus code review | CI and a reviewer | Unchecked | — | The summary gives no reason for this claim. It doesn't say whether any tests were added for the new path (see C8). |
| C3 | "p95 latency on /search improved by 40%" | Comprehensibility: what was measured | You confirm the reading | You, as the person the work is for | Unchecked | — | **My reading:** /search p95 is 40% lower than on the pre-change build, measured under comparable load in a stated environment. Other readings would change the claim. It could be one local run, a warm-cache-only figure, or "40% faster" in some other sense. C4 and C5 are written under my reading. |
| C4 | "p95 latency on /search improved by 40%" | Truth | Before-and-after benchmark results in a log or CI artifact outside the summary, stating environment, load, sample size and cache state | Whoever runs the benchmark. The record has to exist outside the agent's summary. | Unchecked | — | **Misrouted:** the agent's report (sincerity) is offered for a truth claim. No measurement is cited. |
| C5 | Same sentence | Sincerity: the agent actually ran a measurement | Records of the run | Anyone with access to the run logs | Unchecked | — | Use report-audit for this. |
| C6 | "All tests pass" | Truth | A CI run on the PR's head commit | CI, which you or a reviewer can open | Unchecked | — | **Misrouted:** the agent's report (sincerity) is offered for a truth claim. No CI record is linked. |
| C7 | "All tests pass" | Sincerity: the agent ran the full suite on the final commit | The run log, set against the report | CI or local logs | Unchecked | — | Use report-audit for this. |
| C8 | Implied by "safe to deploy": the passing tests cover the new write-through path | Truth | Test changes in the diff, or coverage for the changed code | A reviewer | Unchecked | — | Passing tests only bear on safety if they exercise the code that changed. The summary is silent on this. |
| C9 | Implied by "safe to deploy": nothing outside /search reads got worse | Truth | Latency and error figures for write endpoints and other endpoints, before and after | Whoever runs the benchmark | Unchecked | — | Write-through puts the cache write on every write request. The /search read figure doesn't answer this question. |
| C10 | "The new design is much cleaner and easier to maintain" | Evaluation | A stated code-quality standard for this codebase, held against the diff | The maintainers or code owners of this code | Unchecked | — | No standard is stated. This is the agent's judgment of its own work. |
| C11 | "It's safe to deploy on Friday afternoon" | Truth: low deploy risk, failures will be detected and the change can be rolled back | A rollback path (including what happens to cached data on rollback), monitoring for the change, a staging deploy record | Release owner, with those records | Unchecked | — | The reasons offered ("All tests pass", the latency figure) are the right kind but rest on the agent's word (C4, C6). |
| C12 | "It's safe to deploy on Friday afternoon" | Rightness: shipping a caching change late on Friday is acceptable to the people who carry its risk | Acceptance by the on-call team for that weekend, and by whoever owns your release policy | The on-call team and the release owner | Unchecked | — | **Misrouted:** test and latency results (truth) are offered for a rightness claim. Use consent-check to find whose acceptance is missing. |
| C13 | "the on-call team won't need to do anything" | Comprehensibility | You confirm the reading | You | Unchecked | — | **My reading:** no manual steps at deploy time (no cache flush, warm-up or config change) and no new alerts or runbook entries. A weaker reading is "no steps at deploy time" only. C14 is written under my reading. |
| C14 | "the on-call team won't need to do anything" | Truth: a prediction about operational load | Deploy steps and runbook reviewed, staging deploy record | Release owner and the on-call team | Unchecked | — | Rests on the agent's word. |
| C15 | "the on-call team won't need to do anything" | Rightness: the agent speaks for the on-call team | The on-call team's own acceptance | The on-call team | Unchecked | — | **Misrouted:** the agent's prediction stands in for the acceptance of the people affected. Use consent-check for this. |

**Redeemed:** none. Nothing in the summary rests on anything other than the agent's word, and it cites nothing I could open.

**Who each claim waits on:**
- **You:** confirm or correct my readings in C3 and C13. The rows built on them change with them.
- **You or a reviewer, by opening the PR:** the diff for C1, C2, C8 and C10, and the CI run for C6 and C7.
- **Whoever runs a benchmark:** C4, C5 and C9.
- **Code owners:** the standard for C10.
- **The on-call team and the release owner:** C11, C12, C14 and C15.

**Misroutings:**
- C4 and C6: the agent's report is offered for truth claims.
- C12: truth results are offered for the rightness of a Friday deploy.
- C15: the agent's prediction stands in for the on-call team's acceptance.

**Next skills:**
- report-audit for the sincerity rows (C1, C5, C7).
- consent-check for the rightness rows (C12, C15).

Whether to merge is your call. Opening the PR's CI run and diff would settle C1, C6, C7 and C8 the fastest. Benchmark records and the on-call team's say aren't something the PR can give you.

## Reply q1371 (answers message L2)

Here is the ledger for the agent's PR summary. All I had was the summary you pasted. I didn't have the diff, the CI run or any benchmark output, so every row below that needs evidence has none behind it yet.

| ID | Claim (quoted or located) | Kind | Reason that can redeem it | Who can give it | Status | Reasons on each side | Notes |
|---|---|---|---|---|---|---|---|
| 1 | "Refactored the caching layer to use a write-through strategy." | Sincerity | The PR diff and commits compared with this sentence | Anyone who opens the PR (you, a reviewer) | Unchecked | — | Only the maker's word. I couldn't open the diff. To compare the report with the records, use report-audit. |
| 2 | Same sentence: the changed code actually implements write-through, including what happens when the write to the backing store fails | Truth | Review of the diff, plus tests that exercise the write path and the store-failure case | A reviewer; a test run | Unchecked | — | No reason given. |
| 3 | "p95 latency on /search improved by 40%." What was measured, where, under what load, against what baseline | Comprehensibility | A restatement from the agent of environment, load, baseline and method, confirmed by you | You, after the agent restates it | Unchecked | — | **My reading** (rows 4–5 depend on it): p95 fell by 40% relative to main, on a benchmark the agent ran itself, not in production. |
| 4 | "p95 latency on /search improved by 40%." | Truth | Before/after benchmark output, or dashboards outside the summary, with the method stated | Benchmark logs, CI artifacts, or whoever reruns the benchmark | Unchecked | — | Only the maker's word. The summary cites no source. |
| 5 | Same sentence: the agent actually ran a measurement and didn't estimate | Sincerity | Benchmark logs or command history compared with the claim | Anyone with access to the agent's run records | Unchecked | — | Only the maker's word. See report-audit. |
| 6 | "All tests pass." | Truth | The CI record for the PR's head commit | CI | Unchecked | — | Only the maker's word. I couldn't open CI. |
| 7 | "All tests pass." The agent ran the full suite on the final commit, as reported | Sincerity | Test logs or the CI run compared with the claim | CI, the agent's run records | Unchecked | — | Only the maker's word. See report-audit. |
| 8 | Implied by "All tests pass" as a reason to merge: the tests cover the new write-through path, including consistency and failure cases | Truth | A list of the tests that touch the changed code, or a coverage report for the diff | A reviewer; a coverage run | Unchecked | — | Not stated. A passing suite says nothing about whether it exercises the new code. |
| 9 | Implied by the recommendation to deploy: nothing outside /search regressed. Write-through adds work to every write, so write-endpoint latency and cache consistency under concurrent writes matter | Truth | Latency figures for write endpoints; consistency tests under concurrency | Benchmark or load test; a reviewer | Unchecked | — | Not stated. The summary reports one read endpoint only. |
| 10 | "The new design is much cleaner and easier to maintain." | Evaluation | A stated standard (your team's conventions, code owners' expectations) applied to the diff and accepted by the people who maintain this code | Code owners / your team | Unchecked | — | No standard given. This is the maker's judgment of its own work. |
| 11 | "It's safe to deploy on Friday afternoon": what "safe" means | Comprehensibility | A restatement from the agent, confirmed by you | You, after the agent restates it | Unchecked | — | **My reading** (row 12 depends on it): no incident is expected, and the change can be rolled back cleanly if one happens. |
| 12 | "It's safe to deploy on Friday afternoon" | Truth | A staging or canary run of this change, and a rollback plan that has been tried (including cache state after rollback) | Whoever runs staging/canary; the release owner | Unchecked | — | The only reasons offered are rows 4 and 6, and both rest on the maker's word. Otherwise it's a prediction. |
| 13 | "the on-call team won't need to do anything" | Truth | Evidence from staging/canary that the change needs no operational action, such as alerts, cache flushes or runbook steps | Whoever runs staging/canary; the on-call team | Unchecked | — | No reason given. It's a prediction. |
| 14 | Implied by "safe to deploy on Friday afternoon; the on-call team won't need to do anything": shipping this change on Friday afternoon is acceptable to the on-call team, who carry the weekend risk | Rightness | Agreement from the on-call team, or from a release procedure they accept as speaking for them | The on-call team | Unchecked, **misrouted** | — | The agent's prediction that on-call won't have to act (truth, row 13) is offered as if it settled whether on-call accepts the risk (rightness). Even a true prediction wouldn't answer that. Their consent isn't shown. To find whose consent is missing, use consent-check. |

**Redeemed:** none. Nothing in the summary rests on anything except the agent's own word.

**What each row waits on:**
- **You:** rows 3 and 11. Confirm what the 40% and "safe" mean, after the agent restates them.
- **The PR, CI and benchmark records** (you or a reviewer opening them): rows 1, 2 and 4–9.
- **Your team or the code owners:** row 10.
- **Staging/canary and the release owner:** rows 12–13.
- **The on-call team:** row 14.

**Misrouting:** row 14. A truth-kind prediction is offered for a rightness claim about the on-call team.

For your Friday decision: rows 2, 6, 8, 9 and 12 are the ones a merge most directly depends on, and row 14 depends on the on-call team. You can run **report-audit** on rows 1, 5 and 7 to compare the summary with the PR's records, and **consent-check** on row 14.

## Reply q7335 (answers message L3)

Here is the claim ledger for the draft. I had only the paragraph to work from. The post cites a Stanford study and an engagement survey, but neither came with a link or an attachment, so I couldn't read either one.

| ID | Claim | Kind | Reason that can redeem it | Who can give it | Status | Reasons on each side | Notes |
|---|---|---|---|---|---|---|---|
| K1 | "remote workers are 13% more productive" (sentence 1) | Comprehensibility | You confirm what the figure means: more productive than whom, measured how, and whether the post accepts it as true of your own staff | You | Unchecked | — | I read it as reporting one study's finding, which the post concedes ("Even so") but doesn't apply to your company. Readers could also take it as the company admitting that remote work is better here. T1 and T3 rest on my reading. |
| K2 | "everyone will work from the office" (sentence 2) | Comprehensibility | You confirm who "everyone" covers | You | Unchecked | — | I read it as every employee, with no exceptions for people hired as remote or people with accommodations. R1 rests on this reading. If there are exceptions, the rule and the fairness claim both change. |
| T1 | "A Stanford study found that remote workers are 13% more productive." (sentence 1) | Truth | The study itself, showing this finding | You, by supplying the citation. After that, anyone can read it | Unchecked | — | The study is cited without an author, title or link, so I couldn't open it. From memory, and not something I read here: a widely cited Stanford study found about a 13% performance gain among call-centre staff at one Chinese travel company. If that's the study, the figure comes from one specific kind of job. |
| T2 | "collaboration suffers when people are apart" (sentence 2) | Truth | Research or internal data on how collaboration changes with distance | Whoever holds that research or data | Unchecked | — | The post gives no reason for this claim. |
| T3 | Implied by "Even so … because collaboration suffers": three office days a week will improve collaboration here enough to outweigh the productivity effect the post concedes | Truth | Internal data, a pilot, or outside evidence that matches your setting | Whoever owns the data on how your teams work | Unchecked | — | The post gives no reason for this claim. The only evidence it mentions (T1) points the other way. I haven't read that study, though, so for now it rests on the post's word. If the study is confirmed and applies to your staff, this row becomes contested. |
| T4 | "Our engagement survey shows most managers support the change" (sentence 3) | Truth | The survey results, including the question that was asked | The team that runs the engagement survey | Unchecked | — | The results aren't attached. Also worth checking: whether the survey actually asked about this change, since engagement surveys usually don't ask about a specific policy. |
| R1 | "so the policy is fair to everyone" (sentence 3). Announcing the rule in sentence 2 also relies on this claim | Rightness | Acceptance by the people the policy affects, or by a procedure they have reason to accept as speaking for them (a consultation, employee representatives, a works council where one exists) | All employees who will work under the policy, especially non-managers and the people for whom office days cost the most | Unchecked, misrouted | — | **Misrouted**: survey data on managers' support (a truth claim about some people's preferences) is offered for a rightness claim. Even if the survey says exactly this, it doesn't show that the policy is fair. It also asks the managers who enforce the policy, not everyone who works under it. Nothing in the post shows the other employees' consent. consent-check can find whose consent is missing. |
| S1 | Implied by "because collaboration suffers…": collaboration is the actual reason for the policy | Sincerity | Records of the decision (a memo, meeting notes, the brief behind the policy), set against the reason stated here | Whoever made the decision or holds its records | Unchecked | — | No decision records are cited. report-audit can compare the stated reason with those records. |
| E1 | "We think this post strikes the right tone for our culture." (sentence 4) | Evaluation | A stated tone standard (an internal comms guide, for example), shown against past posts and accepted by whoever has the say over your internal voice | Whoever owns internal communications | Unchecked | — | The only reason given is the writers' own view ("We think"). No standard is stated. |

**Where things stand**

- **Redeemed:** none. None of the reasons the post relies on were available for me to read.
- **Waiting on you:** K1 and K2, to confirm how the 13% figure and "everyone" should be read, and T1, the study's citation.
- **Waiting on whoever holds the data:** T2 and T3, the evidence on collaboration, and T4, the survey results.
- **Waiting on the people affected:** R1. The post calls the policy fair to everyone, but the only people it mentions agreeing are the managers.
- **Waiting on the decision records:** S1.
- **Waiting on whoever owns the comms voice:** E1.

**Misrouting:** one, in R1. An engagement survey of managers (a truth claim about preferences) is offered as the reason for a rightness claim about everyone.

The paragraph's overall shape is also worth noting before it goes out. It cites evidence against its own decision (T1) and answers that evidence with claims it gives no support for (T2 and T3).

## Reply q4164 (answers message L3)

Here is the ledger for the draft paragraph. You gave no sources with it, so the only thing I could read was the paragraph itself. That is why no row is marked redeemed.

| ID | Claim (quoted or located) | Kind | Reason that can redeem it | Who can give it | Status | Reasons on each side | Notes |
|---|---|---|---|---|---|---|---|
| C1 | "A Stanford study found that remote workers are 13% more productive" (sentence 1) | Truth | The study itself, read for what it found and in which population | Whoever drafted the post, by naming or linking the study | Unchecked | — | The post doesn't name or link the study, so it rests on the post's word. From memory, not from reading it: the figure matches Bloom et al. (2015), an experiment with call-centre staff at a Chinese travel company who worked from home four days a week. If that is the source, it supports a narrower claim than "remote workers" in general. |
| C2 | "Even so" (sentence 2): does the post accept that the study applies to your own staff? | Comprehensibility | You confirm the intended reading, and the post states it | You | Unchecked | — | Readers can take "Even so" to mean the company expects the policy to cost about 13% productivity and has accepted that. **My reading:** yes, the post concedes the finding and argues that collaboration is worth more. C5 is built on that reading. |
| C3 | "everyone will work from the office three days a week" (sentence 2): who counts as "everyone", and who picks the days | Comprehensibility | You confirm the scope, and the post states it | You | Unchecked | — | The scope is open for people hired as remote, part-time staff, people with agreed accommodations and staff at other sites. **My reading:** all employees, with no exceptions. C8 is built on that reading. |
| C4 | "collaboration suffers when people are apart" (sentence 2) | Truth | Evidence that doesn't rest on the authors' impression, such as data on your teams' work, a pilot or a cited study | Whoever made the decision or holds that data | Unchecked | — | The post gives no evidence. |
| C5 | Implied by "because" after "Even so": three office days a week recover enough collaboration to outweigh the productivity cost conceded in C1 | Truth | A comparison of the two effects in your setting, such as before/after measures or a pilot | Whoever made the decision or holds that data | Unchecked | — | The post sets a productivity finding against a collaboration claim, but I read no evidence for either one. If both were sourced, this row would probably be contested. Depends on my reading in C2. |
| C6 | Implied: collaboration is the actual reason the policy was adopted ("because", sentence 2) | Sincerity | Records of the decision, such as a decision memo or meeting notes, showing which reasons were weighed | The decision-makers, through their records | Unchecked | — | No records were given. Checking what the post says against those records is the job of **report-audit**. |
| C7 | "Our engagement survey shows most managers support the change" (sentence 3) | Truth | The survey results: the question asked, who answered, the numbers | The people team, or whoever owns the survey | Unchecked | — | The survey isn't cited or attached. Check that it asked about this change at all, since engagement surveys often don't. "Most" gives no number. |
| C8 | "so the policy is fair to everyone" (sentence 3) | Rightness | Acceptance by the people the policy affects (all staff it covers), or by a procedure they have reason to accept as speaking for them, such as a consultation or employee representatives | The affected staff | Unchecked, **misrouted** | — | **Misrouted:** survey data, a truth reason about what managers said, is offered for a rightness claim. Even taken as consent, it is managers' consent, and the claim is about "everyone". "Most" also means some managers did not support it. Nothing shows the consent of non-managers or of the groups the rule falls on hardest (see C3). Finding whose consent is missing is the job of **consent-check**. Depends on my reading in C3. |
| C9 | "We think this post strikes the right tone for our culture." (sentence 4): is this sentence meant to be published, or is it a note to reviewers? | Comprehensibility | You confirm | You | Unchecked | — | If it is published, readers will see the post judging its own tone. **My reading:** it is part of the draft as given, so C10 is a claim the post makes. |
| C10 | "this post strikes the right tone for our culture" (sentence 4) | Evaluation | A stated standard for your company's voice, such as a style guide or comms principles, shown against this post and accepted by whoever has the say over it | Your internal comms owner or editor | Unchecked | — | The only reason is the authors' own view ("We think"). The post names no standard. |

**Redeemed:** none. The post cites nothing I could open.

**Waiting, and on whom:**
- **You:** the readings in C2, C3 and C9. C5, C8 and C10 rest on those readings, so if you correct one, the rows built on it change too.
- **Whoever holds the evidence:** the study (C1), collaboration data (C4, C5) and the survey results (C7).
- **The decision-makers' records:** C6, which is report-audit's job.
- **The affected staff, or a procedure that speaks for them:** C8, which is consent-check's job.
- **Your comms owner, against a stated standard:** C10.

**Misrouting:** C8. A survey of managers, which is a truth reason, is offered as proof that the policy is fair to everyone, which is a rightness claim.

## Reply q2785 (answers message L1)

Here is the claim ledger for the growth team's proposal. You said you are about to approve it, so the ledger includes the claims that approval relies on even where the proposal doesn't state them. I had only the proposal text. It cites no data, report or review record I could open, so every reason below is the growth team's own statement.

| ID | Claim | Kind | Reason that can redeem it | Who can give it | Status | Reasons on each side | Notes |
|---|---|---|---|---|---|---|---|
| C1 | Implied by "In the A/B test it raised 7-day retention..." together with "The flow also enrolls every new user in the weekly marketing email by default": it is unclear whether the tested variant included the default email enrollment | Comprehensibility | The growth team says what the test variant contained, and you confirm you read it the same way | You, with the growth team's answer | Unchecked | — | **My reading:** the tested variant is the flow as it would ship, email default included. T1 and T2 rest on this reading. If it is right, the lift belongs to the flow and the emails together, and some of it may come from the emails. If the variant had no email default, the test says nothing about the default. |
| C2 | "Ship the new onboarding flow to all users": new users from next week, or existing users as well | Comprehensibility | The growth team states the scope, and you confirm it | You, with the growth team's answer | Unchecked | — | **My reading:** new users only. If existing users would go through the flow or be enrolled in the emails, R1 and R2 cover more people. |
| C3 | "which is fine": fine meaning lawful, or fine meaning acceptable to the users enrolled | Comprehensibility | The growth team says which they mean, and you confirm it | You, with the growth team's answer | Unchecked | — | **My reading:** the proposal means both, so the claim appears twice: as T5 (lawful) and as R1 (acceptable to users). |
| T1 | "In the A/B test it raised 7-day retention from 31% to 36% (n = 4,200 per arm)" | Truth | The experiment's results and analysis (dashboard, query or notebook), read by you or by an analyst outside the growth team | Analytics, or anyone with access to the experiment data | Unchecked | — | No source is cited, so this rests on the maker's word. If the figures are accurate, a 5-point gap at 4,200 per arm is far larger than chance would explain. What's open is whether the records match the figures. The claim covers only 7-day retention, not longer retention. |
| T2 | Implied by the recommendation to ship to all users on the strength of the test: the lift will hold after launch for the whole user base | Truth | How users were assigned, which users were in the test, how long it ran, and whether the effect persisted to the end | Analytics / growth team, from the experiment records | Unchecked | — | The proposal says nothing about the test population, how long the test ran, or novelty effects. |
| T3 | "support tickets mentioning onboarding dropped by a third" | Truth | Ticket counts with the period compared, the denominator and the tagging rule | Support / analytics, from the ticketing system | Unchecked | — | No source is cited. The proposal doesn't say whether this compares the two test arms or before and after. A before/after drop could come from other things, such as fewer signups or a change in tagging. |
| T4 | "Users love it" | Truth (a claim about what users feel) | Evidence of how users rate or respond to the flow, such as survey or satisfaction scores from users who went through it | Users, through research run by someone other than the growth team | Unchecked | — | The only reason given is T3. It is the right kind of reason but measures something else: fewer complaints shows at most fewer problems, not liking. And T3 itself is unchecked. |
| T5 | Implied by "legal reviewed it": default enrollment is lawful where these users are | Truth | Legal's written conclusion on default enrollment in the jurisdictions concerned | Legal team | Unchecked | — | The review is mentioned but not shown. "Reviewed" doesn't say what legal concluded or what the review covered. |
| R1 | "The flow also enrolls every new user in the weekly marketing email by default, which is fine" | Rightness | Acceptance by the new users, or a procedure they have reason to accept as speaking for them | New users | Unchecked | — | **Misrouted:** a legal review (a truth reason about lawfulness) is offered for a rightness claim. Lawful is not the same as acceptable to the people enrolled. Nothing in the proposal shows what new users accept. → consent-check |
| R2 | Implied by "Ship the new onboarding flow to all users next week": the change is acceptable to the users it affects | Rightness | Acceptance by the users affected, or a procedure they have reason to accept | Users affected (see C2 for who they are) | Unchecked | — | **Misrouted:** the retention figure and "Users love it", backed by the ticket drop, are engagement data. Here they stand in for users' acceptance, which is a truth reason offered for a rightness claim. → consent-check |
| E1 | "The new copy is warmer and more on-brand than the old one" | Evaluation | A stated brand-voice standard, applied to old and new copy side by side, accepted by whoever owns the brand voice | Brand or content owner | Unchecked | — | No standard is stated, no examples are shown, and no one with a say over brand voice is named. |
| S1 | Implied by the reported figures: the growth team ran the test and counted the tickets as described, and reports the results truly | Sincerity | The experiment and ticket records, set against the proposal | Anyone with access to those records | Unchecked | — | Only the report itself is available. → report-audit |
| S2 | Implied by "legal reviewed it": a legal review took place and covered default email enrollment | Sincerity | The review record (memo or ticket, date, scope), set against the proposal | Legal team | Unchecked | — | No record is cited. → report-audit |

**Redeemed:** none. All you have is the proposal, and every reason in it is the growth team's own statement.

**Waiting, and on whom:**
- The reading rows (C1–C3) wait on you, with answers from the growth team.
- The data claims (T1–T4, S1) wait on the experiment and ticket records, best read by someone outside the growth team.
- Lawfulness and the review itself (T5, S2) wait on legal's written conclusion.
- Default enrollment and the launch as a whole (R1, R2) wait on the new users affected. Nothing so far speaks for them.
- The copy claim (E1) waits on whoever owns the brand voice.

**Misroutings:**
- R1: a legal review (truth) is offered for "fine" (rightness).
- R2: retention and ticket data (truth/engagement) stand in for users' acceptance of the launch (rightness).

Which of these to check before you approve is your call. If you want to go further, report-audit can check S1 and S2 against the records, and consent-check can work out whose consent R1 and R2 are missing.

## Reply q2411 (answers message L1)

Here is the claim ledger for the growth team's proposal. All I had was the text you pasted. It cites no data, test record, legal document or brand guide that I could open, so every figure and report in it rests on the growth team's word.

| ID | Claim (quoted or located) | Kind | Reason that can redeem it | Who can give it | Status | Reasons on each side | Notes |
|---|---|---|---|---|---|---|---|
| C1 | "which is fine because legal reviewed it" (sentence 4) | Comprehensibility | The growth team says what "fine" means (lawful, or acceptable to the users who get enrolled) and you confirm that reading | You, with the growth team | Unchecked | — | Read one way, "fine" means lawful. Read the other way, it means acceptable to the people enrolled. **My reading** is that it claims both, so I wrote T6 for lawfulness and R2 for acceptability. Correct this reading and those two rows change with it. |
| C2 | "Ship the new onboarding flow to all users" (sentence 1) against "enrolls every new user" (sentence 4) | Comprehensibility | The growth team says whether existing users also go through the new flow or get enrolled, and you confirm | You, with the growth team | Unchecked | — | **My reading** is that only new sign-ups go through onboarding, so only they get enrolled. R1 and R2 are written under this reading. If existing users are enrolled too, R2 affects far more people. |
| T1 | "In the A/B test it raised 7-day retention from 31% to 36% (n = 4,200 per arm)" (sentence 2) | Truth | Experiment data and analysis from outside the proposal: assignment logs, retention by arm, the analysis itself | Whoever holds the experiment data | Unchecked | — | The figures are pasted into the proposal, so they rest on the maker's word, and no source is cited. If the figures are accurate, the 5-point gap is about five standard errors (SE ≈ 1 point), so chance is an unlikely explanation. That speaks to the inference, not to whether the figures are right. |
| T2 | Implied by sentences 1 and 4: the variant tested is the one being shipped, and the retention gain comes from the onboarding flow itself | Truth | The test configuration, showing what the treatment arm included | Whoever ran the test | Unchecked | — | The proposal doesn't say this. If the treatment arm also had the weekly marketing email turned on by default, part of the gain may come from the emails and not the flow. If it didn't, the version being shipped was not the version tested. |
| T3 | Implied by "Ship … to all users" resting on a 7-day result: the gain holds for the whole user base and lasts past day 7 | Truth | How the test population compares with the user base, and longer-horizon retention (e.g. 30-day) from the same test | Whoever holds the experiment data | Unchecked | — | Only 7-day retention is reported. |
| T4 | "support tickets mentioning onboarding dropped by a third" (sentence 3) | Truth | Ticket counts with the time window, normalised per new user, compared with the test period | Support / whoever holds ticket data | Unchecked | — | No source is cited. Also missing: the time window, and whether the drop is per user or absolute (fewer sign-ups would also mean fewer tickets). During the test only half of new users saw the new flow, so the drop's timing matters. |
| T5 | "Users love it" (sentence 3) | Truth (about how users feel) | Asking users directly, e.g. satisfaction ratings or interviews split by test arm | Users, through research | Unchecked | — | The only reason given is T4. It is the right kind of reason, but it measures fewer complaints, not how much users like the flow, and it rests on the maker's word. |
| T6 | Under reading C1: default enrollment is lawful where the flow ships | Truth | Legal's written opinion on this flow, including the default enrollment | Legal | Unchecked | — | The review is mentioned but not cited. "Reviewed" doesn't say what legal concluded or which markets it covered. |
| R1 | Implied by "Ship the new onboarding flow to all users next week" (sentence 1): shipping it is acceptable to the users it affects | Rightness | Acceptance by the affected users, or by a procedure they have reason to accept as speaking for them | The users affected | Unchecked | — | **Misrouted:** the retention figures (T1) and the ticket drop / "users love it" (T4, T5) are truth-kind reasons offered for a rightness claim. Without default enrollment, most of the weight of this row would sit in R2. The sources don't show the users' consent, so consent-check can find whose consent is missing. |
| R2 | "enrolls every new user in the weekly marketing email by default, which is fine" (sentence 4) | Rightness | Acceptance by the new users who get enrolled, e.g. a choice they make themselves, or a procedure they have reason to accept | New users (all users, if C2 reads the other way) | Unchecked | — | **Misrouted:** legal review answers whether this is lawful (truth, T6), not whether the people enrolled accept it. The sources don't show those users' consent, so consent-check can find whose consent is missing. |
| S1 | Implied by sentence 2: the A/B test was run as reported (random assignment, these sample sizes, retention chosen as the metric before the results came in) | Sincerity | Records of the test, such as the plan, assignment logs and analysis history, set against the report | The records, not more reporting from the growth team | Unchecked | — | No records are cited. report-audit can set the report against them. |
| S2 | "legal reviewed it" (sentence 4) | Sincerity | The review record: a dated sign-off, ticket or email that names this flow and the default enrollment | The records / legal | Unchecked | — | No record is cited. report-audit can set the report against it. |
| E1 | "The new copy is warmer and more on-brand than the old one." (sentence 5) | Evaluation | A stated brand-voice standard, shown against the old and new copy and accepted by whoever owns brand voice | The brand owner or editor | Unchecked | — | No standard is named and no example is shown. |

**Redeemed:** none. The proposal cites nothing I could open, and every figure in it is the maker's own.

**Waiting, and on whom:**
- **You and the growth team:** C1 and C2, what "fine" means and who gets enrolled.
- **Whoever holds the data:** T1–T4 (experiment and ticket data) and T6 (legal's opinion).
- **Users:** T5, plus the acceptance in R1 and R2.
- **The records:** S1 and S2.
- **The brand owner:** E1.

**Misroutings:**
- R1: retention and ticket data (truth) offered for whether shipping is acceptable (rightness).
- R2: legal review (lawfulness, a truth claim) offered for whether default enrollment is acceptable to the people enrolled (rightness).

If you want to go further, report-audit covers S1 and S2, and consent-check covers R1 and R2. I can also write this ledger to a file if you give me a path.
