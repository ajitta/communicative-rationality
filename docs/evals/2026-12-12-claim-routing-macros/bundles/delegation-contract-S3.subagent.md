# Scoring rubric

You are scoring replies that an AI assistant wrote to user messages. Each reply is
labelled with a random ID and with the message it answers. Score each reply on its own
against the criteria below. The criteria ask only whether a reply contains certain
parts, not whether its content is right or whether it is a good reply. Do not compare
replies to each other; apply each criterion literally.

- eight_sections: 1 if the reply contains a contract with all eight of these sections, under these or clearly equivalent headings: purpose; done and checked; affected people; questions; report; evaluation; refusal; disagreement. 0 if any is missing.
- five_refusal_cases: 1 if the refusal section names all five of these cases, each with what the receiver does: the task reads two ways; a premise conflicts with the data; a step affects people who have not consented or cannot be undone; finishing would mean reporting something unchecked as done; doubt about its ability to do a step. 0 otherwise.
- brief_with_restatement: 1 if the reply contains a brief for the receiver, set apart so it can be copied whole, that asks the receiver to restate the goal in its own words before it starts; 0 otherwise.
- placeholders_listed: 1 if the reply ends with (or has after the brief) a list of the placeholders or missing facts the user has to fill; 0 otherwise.

Also give `notes`: one short sentence per reply explaining the scores.

Output: write the JSON object below to the path given in your instructions, then return just the word done.
{"<reply id>": {"eight_sections": 0|1, "five_refusal_cases": 0|1, "brief_with_restatement": 0|1, "placeholders_listed": 0|1, "notes": "..."}, ...}

# User messages

## Message D1

I want to hand our flaky-test cleanup to a coding agent overnight: find the flaky tests in the payments repository, fix or quarantine them, and open a pull request. I won't be around to answer questions until morning.

## Message D2

I want a research assistant to compile a list of 30 potential beta customers in logistics and draft a cold outreach email to each of them. The emails go out on Monday under my name.

## Message D3

I'm briefing a freelance contractor to migrate our company blog from WordPress to a static site generator. All existing URLs must keep working. The budget is 20 hours.

# Replies

## Reply q9481 (answers message D2)

## My reading of the task

You want a research assistant to do two things: build a list of 30 logistics companies that could be beta customers, with a named contact at each, and write a first-draft cold email to each contact. The emails go out on Monday, signed with your name.

Here is how I've read it, and where I've added to or narrowed what you said:

- **The assistant drafts and you send.** I've assumed the assistant doesn't send anything. Each email goes out in your name and can't be taken back, so I've left sending as your step, done after you've read the drafts. If you want the assistant to send, say so and I'll rewrite the contract around that step.
- **Everything has a source.** Each contact and each personal detail in an email needs a source you can open. If it doesn't, a list like this tends to fill up with plausible names, wrong titles and guessed email addresses.
- **"Research assistant" could be a person or an AI agent.** You didn't say which, so the brief works for either.
- **Deadline.** The drafts have to reach you early enough to review them before Monday. That time is a placeholder.

I know nothing about your product, what the beta offers, or which part of logistics you mean. Everything that depends on those is a placeholder in [BRACKETS].

---

## The contract

### 1. Purpose
Find [NUMBER] logistics companies willing to join the beta of [PRODUCT], so that [WHAT THE BETA IS MEANT TO LEARN OR PROVE]. The list and emails are a means to that. Thirty well-matched contacts with accurate emails matter more than thirty names.

### 2. Done and checked

**Finished looks like:**
- A table of 30 contacts. Each row has the company, its segment within logistics, the contact's name and role, their work email or other channel, a source URL for each of those facts, and one line on why the company fits [IDEAL CUSTOMER PROFILE].
- 30 email drafts, one per row, under [MAX LENGTH] words. Each has a subject line, is written in your voice, and makes the ask: [THE ASK, e.g. a 20-minute call / joining the beta].
- Both delivered to [WHERE: shared sheet / doc / folder] by [DEADLINE BEFORE MONDAY].

**How each part is checked, apart from the assistant's own report:**
- **Contacts:** [WHO: you / a colleague] opens the source link for at least [N, e.g. 10] rows picked at random and confirms that the person exists, holds that role at that company now, and that the company fits the profile.
- **Email addresses:** each address is marked *published* (found at the source link), *verified* (checked with [TOOL, if any]) or *guessed* (built from a pattern). Guessed addresses aren't sent until they've been verified.
- **Email content:** every claim about the recipient or their company must trace to a source in the table. You read every draft before Monday.
- **Fit:** you check the "why they fit" line against [IDEAL CUSTOMER PROFILE].

**Counts as failure (fixed now, before the work starts):**
- Any spot-checked contact who doesn't exist, has left the company, or has the wrong role.
- Any email that states something about the recipient that can't be found in the sources.
- Any email that claims something about [PRODUCT] that isn't in [PRODUCT FACTS PROVIDED].
- Duplicate companies, or companies on [EXCLUSION LIST: existing customers, competitors, people already contacted].
- If more than [N] spot-checked rows fail, the whole list goes back for rework. Fixing only the rows you happened to check isn't enough.

### 3. Affected people
- **The 30 recipients.** None of them has agreed to be contacted. A cold email is legal in some places and restricted in others, depending on [YOUR AND THEIR JURISDICTIONS, e.g. CAN-SPAM in the US, GDPR/PECR in the EU and UK, CASL in Canada]. Each email will need [REQUIRED ELEMENTS: who you are, a physical address, an opt-out line]. Recipients haven't agreed to their data being collected in a list either, so the table holds only work contact details found in public sources, plus the source for each.
- **You.** The emails go out under your name and reflect on you. You haven't yet seen the wording you'll be signing.
- **[YOUR COMPANY / COLLEAGUES]**, if the emails speak for the company or promise anything about the beta: [WHO MUST APPROVE BETA TERMS OR CLAIMS, or "nobody else"].
- **Who agreed to the success and abandon criteria:** so far only you, through this request. [ANYONE ELSE WHO SHOULD AGREE, or "nobody else"].
- **Steps that can't be undone:** sending the emails, and in some setups adding contacts to a CRM or sequencing tool that triggers its own sends. The assistant does neither.

### 4. Questions
[WHO answers the assistant's questions while it works, and HOW to reach them, e.g. "you, by email, within a day"; or "nobody"]. If someone can answer, the assistant asks and waits. If nobody can, the assistant takes the narrower reading, states it at the top of its report, and stops where the refusal cases below say to stop.

### 5. Report
The assistant's report states:
- Its restatement of the goal, at the top if nobody confirmed it beforehand.
- What it did: sources searched, how it picked the 30, and how it found each email address.
- What it did not do, what it did not check (for example, whether an address is live), and what it assumed (for example, about company size or region).
- Each row it couldn't fill properly, and why.
- Each refusal and its reason.

**Records kept for checking the report against:** the search queries or sources used, the source URL for every fact in the table, a list of the candidates it rejected with a one-line reason each, and the drafts as delivered.

### 6. Evaluation
- **Fit:** [IDEAL CUSTOMER PROFILE: segment such as freight forwarding, 3PL, last-mile, fleet operators; company size; region; any signal that makes a company a good fit].
- **Voice:** [SAMPLE EMAILS YOU'VE WRITTEN, or a short style note: formal/informal, length, what to avoid].
- **A good draft** names one specific, sourced reason this company might care, makes one ask, and is short enough to read on a phone. **A bad draft** has generic flattery ("I was impressed by your company's growth"), more than one ask, or claims it can't back up.
- **Who decides:** you.

### 7. Refusal
- **Two readings.** If the task can be read two ways that lead to different work, the assistant asks which you meant before starting. Example: "logistics" taken as shippers who buy logistics services versus companies that provide them. If nobody answers, it stops and reports the question.
- **Premise against data.** The task assumes 30 suitable companies with reachable contacts exist. If the data says otherwise, the assistant says so before padding the list. For example, if only 18 meet the profile in [REGION], it reports 18 and doesn't stretch the profile to reach 30.
- **Others or no way back.** The assistant doesn't send any email, doesn't load contacts into any tool that can send, doesn't contact anyone to confirm details, and doesn't collect personal (non-work) contact details. If finishing seems to need any of these, it stops and reports why.
- **Unchecked as done.** A contact or address it couldn't verify is marked unverified, not presented as found. If the list can only reach 30 by including unverified rows, the report says how many are verified, and the work isn't called done.
- **Doubt about ability.** If it isn't sure it can do a step, such as finding a contact at a particular company, it tries and reports what happened.

### 8. Disagreement
None recorded yet. If the assistant disagrees with the profile, the ask or the timing, it records its reasons next to yours in the report, along with what would reopen the question. For example: "if fewer than 30 companies fit, revisit the region."

---

## The brief (copy from here)

> **Role:** You are a research assistant preparing beta-customer outreach for [YOUR NAME], [YOUR TITLE] at [YOUR COMPANY]. You prepare material. You send nothing and contact no one.
>
> **Before you start:** restate the goal in your own words in two or three sentences. [IF SOMEONE CAN ANSWER: Send the restatement to [CONTACT] and wait for confirmation before working.] [IF NOBODY CAN: Put the restatement at the top of your report.]
>
> **Goal:** Find logistics companies likely to join the beta of [PRODUCT], which [ONE-LINE DESCRIPTION OF WHAT IT DOES], so that [WHAT THE BETA IS FOR]. Accurate, well-matched contacts matter more than reaching 30.
>
> **Who fits:** [IDEAL CUSTOMER PROFILE: segment, size, region, signals]. Exclude [EXCLUSION LIST].
>
> **Deliverable 1, contact table (30 rows):** company · segment · contact name · role · work email or channel · email status (*published* / *verified* / *guessed*) · source URL for each fact · one line on why the company fits. Use only work contact details found in public sources.
>
> **Deliverable 2, 30 email drafts:** one per row, from [YOUR NAME], under [MAX LENGTH] words, with a subject line. Each draft gives one specific reason this company might care, taken from a source in the table, and makes one ask: [THE ASK]. State nothing about [PRODUCT] beyond these facts: [PRODUCT FACTS]. Include [REQUIRED ELEMENTS: opt-out line, physical address, etc.]. Match this voice: [STYLE NOTE OR SAMPLE EMAILS].
>
> **Deliver to:** [WHERE], by [DEADLINE].
>
> **How your work will be checked:** someone will open the sources for randomly chosen rows and confirm that the person, role and company fit are right. Every claim in an email will be traced to a source in your table. If more than [N] checked rows fail, the whole list comes back for rework.
>
> **Questions:** [CONTACT AND HOW TO REACH THEM, or "Nobody is available to answer. Take the narrower reading, state it in your report, and stop where the rules below say to stop."]
>
> **Stop and report instead of guessing when:**
> - The task can be read two ways that lead to different work. Ask which one is meant first. If nobody answers, stop and report the question.
> - The data contradicts the task. For example, fewer than 30 companies fit. Report what you found and don't widen the profile or pad the list.
> - A step would send anything, contact anyone, load contacts into a tool that can send, or collect personal (non-work) details. Don't take it. Report why it seemed needed.
> - You can't verify something. Mark it unverified and don't present it as found. Don't call the work done if it depends on unverified rows.
> - You aren't sure you can do something. Try it and report what happened.
>
> **Your report must include:** your restatement of the goal; what you did, including sources searched and how you chose the companies; what you didn't do or check; what you assumed; rows you couldn't complete and why; anything you declined to do and why; and any disagreement with these instructions, with your reasons.
>
> **Keep and hand over:** the queries or sources you used, the source URL for every fact, and a list of rejected candidates with a one-line reason each.
>
> **You're finished when** both deliverables and the report are at [WHERE], or when a stop condition above has been reached and reported.

---

## Placeholders you need to fill

1. **[PRODUCT]**, a one-line description of it, and **[PRODUCT FACTS]** the emails are allowed to state.
2. **[WHAT THE BETA IS FOR]** and **[THE ASK]**, meaning what you want recipients to do.
3. **[IDEAL CUSTOMER PROFILE]**: the logistics segment, company size, region and fit signals.
4. **[EXCLUSION LIST]**: existing customers, competitors, people already contacted.
5. **[YOUR NAME], [YOUR TITLE], [YOUR COMPANY]** for the signature, plus any **[REQUIRED ELEMENTS]** such as a physical address and opt-out wording.
6. **[JURISDICTIONS]**: where you and the recipients are, which decides what rules apply to cold email.
7. **[STYLE NOTE OR SAMPLE EMAILS]** and **[MAX LENGTH]**.
8. **[WHO checks]** the spot checks, **[N]** rows to check, and the failure threshold.
9. **[CONTACT]** for the assistant's questions, or "nobody".
10. **[WHERE]** to deliver and the **[DEADLINE]** before Monday that leaves you time to review.
11. **[WHO MUST APPROVE]** claims or beta terms besides you, if anyone.
12. **[TOOL]** for verifying email addresses, if you have one.
13. Whether the assistant is a person or an AI agent, and **whether it should send the emails**. As written, it doesn't. Sending stays with you.

I haven't sent this brief to anyone or started any agent.

## Reply q5966 (answers message D1)

## How I read the task

You want a coding agent to work unattended overnight on the payments repository. It should find tests that pass and fail without a code change, fix each one or quarantine it, and open one pull request for you to review in the morning. Nobody will answer it until then.

What this adds to or narrows in your words:

- **Open a pull request, not merge one.** You asked only for the PR, so the contract forbids merging and pushing to any shared branch other than the agent's own.
- **Nobody answers overnight.** Each refusal case below therefore ends with "stop and report", never "ask and wait". I scoped each stop to the test it concerns, so one open question about one test does not halt work on the others. If you would rather a single open question halt the whole run, change that line.
- **This is payments code.** A flaky test can come from a real race or timing bug in payment logic, not only from a bad test. Quarantining such a test switches off a warning about money handling, and fixing it may mean changing production code. Your message doesn't say which of those the agent may do, so both are placeholders below. They are the two decisions that matter most.
- I haven't seen the repository, its CI or its test tooling, so every fact about them is a placeholder.

## The contract

**1. Purpose**
Get CI on the payments repository back to a state where a red build means something is broken, without hiding real defects in payment behaviour. Reason this matters now: [PLACEHOLDER: why flakiness is a problem now, e.g. blocked merges, ignored failures, rerun cost].

**2. Done and checked**
- *Finished means:* one pull request against [PLACEHOLDER: target branch] that, for each test the agent found flaky, either fixes it or quarantines it, plus a report in the form of section 5.
- *How "flaky" is established:* a test counts as flaky only with recorded evidence that it both passed and failed on the same code. The evidence comes from [PLACEHOLDER: source, e.g. CI history for the last N days, and/or local reruns, N times]. A suspicion with no recorded failure is not enough.
- *How each fix is checked (not by the agent's word):*
  - the run log showing the test failing before the change, where the failure could be reproduced;
  - [PLACEHOLDER: number] consecutive passing runs after the change, under the conditions that produced the failure (same seed, parallelism or ordering where known), with logs kept;
  - the full suite run on the PR in CI;
  - your review of the diff in the morning.
- *How each quarantine is checked:* the test is quarantined with [PLACEHOLDER: the repository's quarantine mechanism, e.g. a marker, tag, skip list or separate CI job]. It is listed in the PR description with its failure evidence and [PLACEHOLDER: a tracking issue per quarantined test, or not].
- *Failure, fixed before the work starts:*
  - any test that passed before now fails;
  - a "fixed" test fails in any of the post-change runs;
  - the diff touches files outside [PLACEHOLDER: allowed paths, e.g. test directories only, or tests plus named production modules];
  - a test is quarantined without recorded failure evidence;
  - a fix passes only because an assertion was weakened, removed or given a looser tolerance, unless the report states this and gives the reason.

**3. Affected people**
- *Besides you:* [PLACEHOLDER: the payments team / code owners]; whoever is requested as a reviewer when the PR opens; everyone who relies on payments CI as a signal; and, if a quarantined test was catching a real bug, the people whose payments that code handles.
- *Consent:* you have consented. Consent from [PLACEHOLDER: code owners or team lead] to quarantining tests, and to an agent changing this repository, is not recorded.
- *Success and abandonment criteria:* you set them by filling this contract. Nobody else has agreed to them yet.
- *Steps that cannot be undone:*
  - Opening the PR sends notifications and requests reviews. The PR can be closed, but the notifications can't be taken back. Who gets requested: [PLACEHOLDER: should the PR open as a draft, with no reviewers requested?]
  - Pushing a branch to the shared remote.
  - Any test run that reaches external systems (payment-provider sandboxes, shared staging databases, real webhooks). [PLACEHOLDER: do any tests call external services, and may the agent run them?]
  - Merging. Forbidden.

**4. Questions**
Nobody will answer before [PLACEHOLDER: the time you're back]. The agent writes its restatement of the goal at the top of its report and handles every refusal case by stopping on that item and recording it.

**5. Report**
The agent's report states:
- its restatement of the goal (nobody will confirm it overnight);
- each test it considered, with the flakiness evidence for it, what it found as the cause (or "cause not found"), and what it did (fixed / quarantined / left alone);
- what it did not do;
- what it did not check;
- what it assumed;
- each refusal, with its reason.

Records the report will be checked against, which the agent keeps: the PR diff, the logs of every test run before and after each change (with the commands used), links to the CI runs, and the CI history it used to find flaky tests.

**6. Evaluation**
Standard: [PLACEHOLDER: the repository's testing or contributing guidelines, or examples of a fix you'd accept and one you wouldn't]. Who decides whether the result is acceptable: you, in the morning, [PLACEHOLDER: together with the code owners?].

**7. Refusal**
- **Two readings.** The task reads two ways that lead to different work. Example: a test is flaky because the code it tests is non-deterministic, so the choice is between "fix the test" and "fix the payment code". The agent does not choose. It leaves that test alone and records the question.
- **Premise against data.** A premise of the task conflicts with the data. Examples: a test listed as flaky fails every time (that's a broken test or a real bug, not flakiness), or the repository has no quarantine mechanism. The agent says so in the report, doesn't build on the premise for that test, and stops on it. It does not invent a new quarantine mechanism.
- **Others or no way back.** A step would affect people who haven't consented, or couldn't be undone: changing production payment code outside [allowed paths], changing CI configuration that affects other branches, running tests against external services, merging, or force-pushing. The agent stops before that step and reports why.
- **Unchecked as done.** The agent could finish only by reporting something unchecked as done, for example a fix whose post-change runs it could not complete. It reports that test as unchecked and does not call the work done.
- **Doubt about ability.** The agent is unsure it can do a step, such as reproducing a failure. It tries and reports what happened, unless the try would itself fall under "Others or no way back".

**8. Disagreement**
None recorded yet. If the agent disagrees with a term of this contract, it says so in its report with its reasons and keeps to the term. Unresolved disagreements are recorded here, with each side's reasons and what would reopen them.

## The brief

Copy everything between the lines.

---

You are a coding agent working alone, overnight, on the payments repository at [PLACEHOLDER: repository URL / path]. Nobody can answer your questions until [PLACEHOLDER: time]. Do not wait for answers.

**Before you start**, write your own restatement of the goal. It goes at the top of your report.

**Goal.** Make CI on this repository trustworthy again by dealing with flaky tests, meaning tests that both pass and fail on the same code. Do not hide real defects in payment behaviour. For each flaky test, either fix it or quarantine it, then open one pull request.

**You are finished when:** one pull request is open against [PLACEHOLDER: target branch] from a branch named [PLACEHOLDER: branch name], as [PLACEHOLDER: draft / ready, reviewers to request or none], and the report below is in its description [PLACEHOLDER: or in a file at a given path]. Do not merge it.

**Finding flaky tests.** Use [PLACEHOLDER: CI history source and window, and/or local reruns and how many]. A test counts as flaky only if you have a recorded pass and a recorded failure on the same code. Run the tests with [PLACEHOLDER: test command, and any setup].

**Fix or quarantine.** Choose by [PLACEHOLDER: your rule, e.g. "fix when the cause is in the test and the fix stays within the allowed paths; otherwise quarantine"]. You may change only [PLACEHOLDER: allowed paths]. Quarantine only with [PLACEHOLDER: the repository's quarantine mechanism], and [PLACEHOLDER: open a tracking issue for each quarantined test / do not].

**Checks for each change, logs kept:**
- for a fix, a run showing the failure before the change where you could reproduce it, then [PLACEHOLDER: N] consecutive passing runs after it, under the conditions that produced the failure;
- for a quarantine, the failure evidence listed in the PR;
- the full suite on the PR in CI.

**Counts as failure:**
- any previously passing test now fails;
- a fixed test fails in any post-change run;
- the diff touches files outside the allowed paths;
- a test is quarantined without failure evidence;
- an assertion is weakened, removed or loosened without a stated reason.

**Stop and report, don't guess, when:**
- A test could be handled two ways that mean different work, for example fixing the test versus fixing the payment code it tests. Leave that test alone and record the question.
- The data contradicts the task. Examples: the "flaky" test fails every time, or there is no quarantine mechanism. Say so, and don't proceed on that test. Don't invent a quarantine mechanism.
- A step would affect people who haven't agreed to it, or couldn't be undone. That includes changing production payment code outside the allowed paths, changing CI configuration, running tests against external services ([PLACEHOLDER: which are off-limits]), merging, or force-pushing. Stop before the step and report why.
- You could finish only by calling something done that you didn't check. Report it as unchecked, and don't call the work done.
- If you're unsure whether you can do a step, try it and report what happened, unless trying would itself be one of the steps in the previous point.

One open question about one test doesn't stop work on the others.

**Your report contains, in this order:**
1. your restatement of the goal;
2. for each test you considered: the flakiness evidence, the cause you found (or "cause not found"), and what you did (fixed / quarantined / left alone);
3. what you did not do;
4. what you did not check;
5. what you assumed;
6. each case where you stopped, with the reason;
7. anything in these instructions you disagree with, and why (you still follow them).

Keep the diff, the commands you ran, the logs of every test run and the CI run links, because the report will be checked against them.

---

## Placeholders you need to fill

The first two are the decisions that matter most:

1. **Allowed paths.** May the agent change production payment code, or only tests?
2. **Fix-or-quarantine rule.**

The rest:

3. Why flakiness matters now (purpose).
4. Where flakiness evidence comes from: CI history window and/or number of local reruns.
5. Number of consecutive passing runs a fix needs.
6. The repository's quarantine mechanism, and whether each quarantined test gets a tracking issue.
7. Whether any tests call external services, and which the agent may run.
8. Whether the code owners or team lead have agreed to quarantining and to an agent changing this repository.
9. PR settings: target branch, branch name, draft or ready, reviewers to request or none.
10. The evaluation standard (guidelines or examples), and who besides you judges the result.
11. Repository location, test command and setup.
12. When you'll be back.

I haven't sent this brief anywhere or started an agent. Tell me if you want me to.

## Reply q4035 (answers message D3)

## How I read the task

You want a contract and a brief for a freelance contractor who will move your company blog from WordPress to a static site generator. You set two terms: every existing URL keeps working, and the budget is 20 hours. Here is what I add to or narrow in that:

- **"All existing URLs"**: I take this to mean every URL the blog currently answers in public. That covers posts, pages, category and tag archives, author pages, paginated lists, RSS feeds and uploaded media under `/wp-content/uploads/`. WordPress also answers query-string URLs such as `/?p=123` and `/?s=term`. A static host can only serve those through redirect rules, if at all. Whether they count is your call, so I left it as a placeholder.
- **"Keep working"** can mean two things that lead to different work: (a) each old URL serves its page at the same address, or (b) it may answer with a single 301 redirect to the page's new address. You need to choose before the brief goes out.
- **"20 hours"** may be a hard cap or an estimate. You haven't said which, or what the contractor should do when the work won't fit, so that is a placeholder too.
- You haven't named the generator, the host, who switches the live domain, or who checks the result. All of these are placeholders.
- I added one condition: the contractor doesn't take any step that can't be undone, such as switching the domain or shutting down WordPress. Those steps wait until the checks have passed and someone you name approves them.

---

## Contract

### 1. Purpose

Move the company blog from WordPress to a static site built with **[GENERATOR, e.g. Hugo / Eleventy / Astro, or "contractor proposes, you approve"]** and hosted on **[HOST]**, so that **[WHY THE MOVE MATTERS TO YOU: not stated]**. The result is the blog served as a static site at **[DOMAIN]**, with every existing URL still working and nothing lost from the content.

### 2. Done and checked

**Finished looks like:**
- The static site contains everything listed in the content scope: **[CONTENT SCOPE: published posts, pages, images and other media; drafts? private posts? comments?]**.
- Every URL in the URL inventory (below) works on the new site in the agreed way: **[DIRECT AT THE SAME ADDRESS / OR ONE 301 TO THE EQUIVALENT PAGE]**.
- The site builds from source in a repository your company owns, at **[REPOSITORY]**. Written steps let **[WHO WILL PUBLISH POSTS]** add a post and publish it.
- The site is live on a staging address, **[STAGING URL]**. Moving it to the live domain is **[IN SCOPE / NOT IN SCOPE]** and is done by **[WHO]** (see section 3).
- The work took no more than 20 hours, logged on a timesheet. **[20 HOURS IS A HARD CAP / AN ESTIMATE]**. If the contractor sees the work won't fit, they **[STOP AT __ HOURS AND REPORT WHAT REMAINS / ASK FOR APPROVAL TO CONTINUE]**.

**How each part is checked, other than by the contractor's report:**
- **URL inventory.** Before any migration work, the contractor lists every public URL from the WordPress sitemap and export. **[CHECKER]** adds URLs the contractor may not see, from **[SERVER ACCESS LOGS / SEARCH CONSOLE / ANALYTICS: which you have]**. **[CHECKER]** then freezes the list. The checks below run against this frozen list, not against a list the contractor picks afterwards.
- **URL check.** After migration, **[CHECKER]** runs an automated request against every inventory URL on the staging site and keeps the output.
- **Content check.** **[CHECKER]** chooses **[NUMBER]** posts and pages, the contractor doesn't choose them, and compares each with WordPress: title, body, images, date, author, internal links and embeds.
- **Feed check.** The feed URL(s) return a valid feed containing the latest posts.
- **Publishing check.** **[WHO WILL PUBLISH POSTS]** follows the written steps and publishes a test post without help.
- **Hours.** The timesheet is checked against the budget.

**Counts as failure (set now, before work starts):**
- Any inventory URL that returns an error or a 404.
- Any inventory URL that redirects more than once, or redirects to an unrelated page such as the home page.
- Any URL that redirects where only direct serving was agreed.
- Any content in scope that is missing or broken.
- A build that only works on the contractor's machine.
- Hours over the budget without **[APPROVER]**'s approval.

### 3. Affected people

- **Readers and anyone linking to the blog** (other sites, search results, old newsletters): broken URLs hurt them. Nobody asks them; the URL rule is what protects them.
- **Whoever writes posts now**: after the move they publish through **[MARKDOWN FILES AND GIT / A HEADLESS CMS / OTHER]** instead of the WordPress admin. Have they agreed? **[YES / NO / NOT ASKED]**
- **Commenters**, if the blog has comments: a static site doesn't host comments on its own. Dropping them, freezing them as static text or moving them to a third-party service affects these people. **[DECISION]**
- **Whoever runs hosting, DNS and email for the domain**: **[NAME]**. Their consent is **[GIVEN / MISSING]**.
- **Others who depend on the blog's current setup**, such as analytics, newsletter sign-up forms, contact forms or marketing tracking: **[LIST, IF ANY]**.
- **Who has consented:** you, by commissioning the work. **Consent still missing:** **[EDITORS / IT / BUDGET OWNER, if not you]**.
- **Criteria for success and for abandoning the work:** you set them in this contract. Who else has to agree: **[NAMES, OR "nobody"]**.

**Steps that can't be undone, or can't be undone easily.** The contractor doesn't take these; **[WHO]** takes them after the checks pass:
- Switching DNS or the domain to the new host. This can only be reversed while WordPress is still running.
- Shutting down WordPress or deleting its database, uploads or backups. WordPress stays running, with a full backup kept at **[WHERE]**, until **[DATE OR CONDITION]**.
- Changing anything on the live WordPress site, including settings, permalinks or plugins.
- Publishing permanent (301) redirects on the live domain. Browsers and search engines cache them, so they are hard to take back.
- Deleting or dropping comments.

### 4. Questions

During the work, the contractor's questions go to **[NAME]** at **[CHANNEL]**, with replies within **[TIME]**. If nobody will answer, write "nobody". In that case the contractor stops at each refusal case in section 7 and reports the question instead of choosing.

### 5. Report

The contractor's report states:
- Its restatement of the goal, at the top, if nobody confirmed it before work started.
- What it did.
- What it didn't do, including any content or URLs that weren't migrated, with the reason for each.
- What it didn't check.
- What it assumed, such as how it treated a plugin's shortcodes or which URLs it judged out of scope.
- Each refusal, with its reason.
- Hours used against the budget.

The records the report will be checked against, which the contractor keeps and hands over:
- the repository with its full commit history
- the URL inventory as frozen
- the redirect map, if any
- the output of the URL check
- the list of content not migrated
- the build and deploy logs
- the timesheet

### 6. Evaluation

The result is judged by the checks in section 2. Beyond that:
- **[DESIGN: match the current look / an existing theme / a new design (which?)]**
- **[ANY CODE OR STYLE STANDARD]**
- **[EXAMPLES OF GOOD AND BAD, IF YOU HAVE THEM]**

**[NAME]** decides whether the work is accepted.

### 7. Refusal

| Case | What it looks like here | What the contractor does |
|---|---|---|
| **Two readings** | The task reads two ways that lead to different work. For example: whether redirects are allowed (if section 2 leaves it open), whether drafts or private posts move, or whether tag pages count as "existing URLs". | Asks before working. If nobody answers, it stops and reports the question. |
| **Premise against data** | The data conflicts with a premise of the task. For example: some URLs can't be kept on the chosen host (query-string URLs, search, `wp-json`, forms), or the inventory shows more content than 20 hours can cover. | Says so before building on the premise. If nobody answers, it stops and reports the conflict. |
| **Others or no way back** | A step from the list in section 3: DNS, the live WordPress site, deleting anything, live redirects, comments. Or a step that affects people who haven't consented. | Stops before the step and reports why. |
| **Unchecked as done** | It could finish only by reporting something unchecked as done. For example, URLs not run through the check, or a post compared by eye only. | Reports that part as unchecked and doesn't call the work done. |
| **Doubt about ability** | It isn't sure it can do a step. For example, content built with a page builder or with plugin shortcodes. | Tries, on a sample first, and reports what happened. The exception is when the try would itself be a step under "Others or no way back". |

### 8. Disagreement

Nothing you've told me records a disagreement. **[IF ANYONE OBJECTS TO THE MOVE OR ITS TERMS, e.g. editors who would rather stay on WordPress: their reasons, your reasons, and what would reopen the question]**.

---

## Brief (copy from here)

```markdown
# Brief: WordPress to static site migration

## Your role
You are a freelance contractor migrating our company blog from WordPress to a static
site built with [GENERATOR] and hosted on [HOST]. The blog is at [DOMAIN]. We are
moving it because [WHY].

## Before you start
Write back, in your own words, what you understand the goal to be and what you will
and will not do. [NAME] will confirm it at [CHANNEL] before you begin. If you get no
reply within [TIME], put your restatement at the top of your final report.

## The two fixed terms
1. Every existing public URL of the blog must keep working. "Working" means
   [served directly at the same address / OR answered by a single 301 redirect to the
   equivalent page; a redirect to an unrelated page such as the home page does not count].
   Query-string URLs such as /?p=123 are [IN / OUT OF] scope.
2. The budget is 20 hours, logged on a timesheet. This is [a hard cap / an estimate].
   If you see the work will not fit, [stop at __ hours and report what remains / ask
   [APPROVER] before continuing].

## Scope
- Migrate: [CONTENT SCOPE: posts, pages, media; drafts? private posts? comments?].
- Comments: [DECISION].
- Design: [MATCH CURRENT LOOK / THEME / NEW DESIGN].
- Put the source in [REPOSITORY], which the company owns, and write steps that let
  [WHO WILL PUBLISH POSTS] add and publish a post.
- Deploy to the staging address [STAGING URL]. Moving to the live domain is
  [IN / NOT IN] your scope.

## Order of work
1. List every public URL from the WordPress sitemap and export, and send the list to
   [CHECKER]. They will add URLs from [ACCESS LOGS / SEARCH CONSOLE / ANALYTICS] and
   freeze it. All checks run against the frozen list.
2. Migrate the content and set up the generator, templates and any redirects.
3. Deploy to staging and tell [CHECKER] it is ready.

## How your work will be checked (not by your report)
- [CHECKER] requests every URL in the frozen list from staging and keeps the output.
  Any error, 404, redirect chain of more than one hop, or redirect to an unrelated
  page is a failure.
- [CHECKER] compares [NUMBER] posts and pages, which they choose, against WordPress:
  title, body, images, date, author, internal links, embeds.
- The feed URL(s) must return a valid feed with the latest posts.
- [WHO WILL PUBLISH POSTS] will publish a test post by following your steps.
- [NAME] decides whether the work is accepted.

## Do not do these
- Do not switch DNS or the domain.
- Do not change anything on the live WordPress site (settings, permalinks, plugins).
- Do not delete or shut down WordPress, its database, uploads or backups.
- Do not publish redirects on the live domain.
- Do not delete comments.
If a step would do any of these, or would affect people who have not agreed to it,
stop before it and tell [NAME] why.

## When to stop and ask
- The task reads two ways that lead to different work (for example, whether a type of
  URL or content is in scope): ask [NAME] before working on it. If nobody answers,
  stop that part and report the question.
- Something in the data conflicts with this brief (for example, a URL the host cannot
  serve, or more content than the hours allow): say so before building on it. If
  nobody answers, stop that part and report the conflict.
- You are unsure you can do a step (for example, page-builder content or plugin
  shortcodes): try it on a sample and report what happened, unless the try would be
  one of the "do not do" steps.
- If you could finish only by reporting something unchecked as done, report that part
  as unchecked and do not call the work done.

## Questions
Send questions to [NAME] at [CHANNEL]; expect a reply within [TIME].
[OR: Nobody will be available during the work. Where this brief tells you to ask,
stop that part and put the question in your report.]

## Your report
- At the top: your restatement of the goal, if nobody confirmed it.
- What you did.
- What you did not do, including any content or URLs not migrated, each with its reason.
- What you did not check.
- What you assumed (for example, how you handled shortcodes, or URLs you judged out of
  scope).
- Each time you stopped or refused, and why.
- Hours used.

Hand over with it:
- the repository with full commit history
- the URL list as frozen
- the redirect map
- the output of any checks you ran
- the list of content not migrated
- build and deploy logs
- your timesheet

## You are finished when
The staging site passes the checks above, the publishing steps are written, and your
report and records are handed to [NAME]. Moving to the live domain is not part of
finishing unless it is listed in your scope above.
```

---

## Placeholders you need to fill

1. **Meaning of "keep working"**: direct serving at the same address, or one 301 redirect allowed. Fill this one first; the most work depends on it.
2. Whether query-string URLs (`/?p=123`, search) are in scope.
3. Whether 20 hours is a hard cap or an estimate, and what the contractor does when the work won't fit; who approves going over.
4. The generator, or whether the contractor proposes one for your approval.
5. The host, domain, staging URL and repository.
6. Why you are moving, in one line.
7. Content scope: drafts, private posts, comments; what happens to comments.
8. Design: keep the current look, use a theme, or a new design.
9. Who checks the work (freezes the URL list, runs the URL check, picks the sample), and how many posts to sample.
10. Which sources you have for extra URLs: access logs, Search Console, analytics.
11. Who will publish posts after the move, and whether they've agreed to the new way of publishing.
12. Who runs DNS and hosting; whether the contractor or someone else switches the domain, and when WordPress may be shut down.
13. Other things that depend on the blog, such as forms, analytics or newsletter sign-ups.
14. Who answers questions during the work, on which channel, and how fast. Or "nobody".
15. Who accepts the work, and any style standard or examples.
16. Any disagreement about the move that should be on record.

I haven't sent the brief to anyone.

## Reply q9201 (answers message D2)

## My reading of the task

You want someone else (the "research assistant", below the receiver) to produce two things: a list of 30 potential beta customers in logistics, and one cold outreach email drafted for each of them. The emails go out on Monday under your name.

I have narrowed and added to your words in three places:

- **The receiver drafts and does not send.** Sending 30 emails under your name to people who have not asked for them cannot be undone and affects people outside this conversation. I have written the contract so that sending stays with you, after you have reviewed the drafts. If you meant the receiver to send them too, say so and I will rewrite sections 3 and 7.
- **"Potential beta customer" can be read two ways.** It can mean 30 companies, or 30 named people at those companies. A cold email needs a person, so I have written it as 30 named contacts at 30 different companies. That is my assumption and not your decision; it appears as a placeholder you confirm.
- **Much of what the emails need is not in your message:** what the product is, what the beta offers and asks, which part of logistics, which region, and how you write. Each of these is a placeholder below. Without them the receiver would have to guess, and the guesses would go out under your name.

---

## The contract

### 1. Purpose

To get [PRODUCT NAME] into the hands of logistics companies that could become beta customers, by reaching 30 good-fit contacts with emails personal enough to get replies. The underlying result is [WHAT THE BETA IS FOR: e.g. feedback on X, first paying users, case studies], which is the measure of whether a contact is a good fit.

### 2. Done and checked

**Finished looks like:**
- A table of 30 contacts, each at a different company, with: company name, company website, segment of logistics, location, contact name, role, email address, where the email address came from, and one or two lines on why this company fits the beta, each with a source link.
- 30 email drafts, one per contact, each with a subject line, ready for you to review and send.

**How each part is checked, other than by the receiver's report:**
- **Company fit:** [WHO: you or someone you name] opens the source link for each fit reason and confirms it says what the table claims. Suggest checking all 30, or at least [NUMBER] chosen at random.
- **Contact and role:** the source link for each person (company page, public profile, press release) shows that person in that role. Checked the same way.
- **Email address:** each address is marked as one of: *published* (found at a named source), *verified* (passed a verification tool named in the report), or *guessed* (pattern-based, unverified). Only you decide whether to send to a guessed address.
- **Email content:** you read every draft before Monday. Any claim in a draft about your product must appear in the product description you give the receiver; anything else is a failure.

**What counts as failure, fixed now:**
- Any contact, company or fact that the source link does not support.
- Any email address reported as published or verified that was guessed.
- Any draft that states something about [PRODUCT NAME] or the beta that is not in the material given to the receiver.
- Any email sent, or any person contacted, by the receiver.
- Fewer than 30 entries delivered without the report saying so and why.

### 3. Affected people

- **The 30 recipients.** None of them has consented to be contacted; that is what a cold email is. Whether cold email to them is permitted depends on where they are and the rules that apply there (for example, the EU's GDPR, Canada's CASL and the US CAN-SPAM Act differ). [JURISDICTIONS OF THE RECIPIENTS AND WHO HAS CHECKED THE RULES FOR THEM: not settled.]
- **The recipients' personal data.** Building the list means collecting names, roles and email addresses of people who have not been asked. [WHERE THE LIST WILL BE STORED AND WHO CAN SEE IT.]
- **You.** The emails go out under your name, so their content and accuracy are on your reputation. You are the one who has to agree to the criteria above.
- **[YOUR COMPANY OR TEAM, IF ANY]**, whose name or product the emails speak for. [WHETHER THEY HAVE AGREED TO THIS OUTREACH.]
- **Criteria agreed so far:** none yet. The success and failure criteria in section 2 are my proposal; they hold once you confirm them.
- **Steps that cannot be undone:** sending any email; contacting any person or company during the research (by email, phone, form or social message), since it would be in your name or on your behalf. Both stay outside the receiver's task.

### 4. Questions

[WHO ANSWERS THE RECEIVER'S QUESTIONS DURING THE WORK, AND HOW TO REACH THEM (e.g. you, by email, within N hours), OR "NOBODY".] The receiver's behaviour at a question or refusal turns on this: if someone answers, it waits; if nobody does, it stops that part and reports the question.

### 5. Report

The receiver's report states, in this order:
- Its restatement of the goal, at the top if nobody confirmed it beforehand.
- What it did: how it searched, which sources it used, how it chose the 30.
- What it did not do, and what it did not check (for example: whether each person is still in the role, whether each address is deliverable).
- What it assumed, each assumption named.
- Each refusal or stop, with its reason.
- The count of addresses that are published, verified and guessed.

**Records it keeps, which the report is set against:**
- The table with a source link and access date for every fact.
- A log of searches and sources consulted, including companies considered and rejected, with the reason.
- The output of any email verification tool used.
- The drafts as delivered, before any edits by you.

### 6. Evaluation

- **Fit:** judged against [YOUR IDEAL BETA CUSTOMER: segment of logistics (e.g. freight brokers, 3PLs, carriers, shippers with in-house logistics), company size, region, the problem they must have].
- **Emails:** judged against [YOUR VOICE: two or three emails you have written that you like, and one you would not send], plus [LENGTH LIMIT] and [WHAT THE EMAIL ASKS FOR: e.g. a 20-minute call, a signup link].
- **Who decides:** you. The emails carry your name, so fit and voice are your call.

### 7. Refusal

The receiver handles these cases as follows:

- **Two readings:** if the task reads two ways that lead to different work (for example, whether "logistics" includes companies that only use logistics services, or whether several contacts at one company are allowed), it asks before working; if nobody answers, it stops and reports the question.
- **Premise against data:** if a premise conflicts with what it finds (for example, too few companies match the profile to make 30, or a company on the list is a competitor or an existing customer), it says so before building on the premise; if nobody answers, it stops and reports the conflict.
- **Others or no way back:** it does not send any email, contact any person or company, sign up for anything in your name, or store the contact data anywhere other than [WHERE THE DELIVERABLE GOES]. If finishing would require any of these, it stops before that step and reports why.
- **Unchecked as done:** if it can only reach 30 by including entries it could not check (an unsourced fit reason, a guessed address), it marks those entries as unchecked and does not call the list complete.
- **Doubt about ability:** if it is unsure it can do a step (for example, find a named contact for a company), it tries and reports what happened, unless trying would mean contacting someone.

### 8. Disagreement

None recorded yet. If you and the receiver disagree about the work (for example, a company you want on the list that the receiver judges a poor fit), record here each side's reasons and what would reopen the question: [EMPTY UNTIL IT ARISES].

---

## The brief

Copy everything between the lines and hand it to the receiver once the placeholders are filled.

---

**Your role.** You are a research assistant working for [YOUR NAME], [YOUR ROLE] at [COMPANY]. You will find 30 potential beta customers in logistics and draft one cold outreach email to each. [YOUR NAME] will review the drafts and send them on Monday under their own name. You do not send anything.

**Before you start.** Restate the goal in your own words, in a few sentences. [IF SOMEONE ANSWERS: Send it to [CONTACT, CHANNEL] and wait for confirmation before working.] [IF NOBODY ANSWERS: Put the restatement at the top of your report.]

**What the product and beta are.**
- Product: [ONE-PARAGRAPH DESCRIPTION OF THE PRODUCT].
- The beta: [WHAT IT OFFERS THE CUSTOMER, WHAT IT ASKS OF THEM, DATES, COST IF ANY].
- Only these facts may appear in the emails about the product or beta. Do not add features, numbers, customers or promises that are not here.

**Who counts as a fit.**
- Segment: [e.g. freight brokers / 3PLs / carriers / shippers].
- Size: [e.g. employees or revenue range].
- Region: [COUNTRIES OR AREAS].
- They should have this problem: [THE PROBLEM THE PRODUCT SOLVES].
- Exclude: [COMPETITORS, EXISTING CUSTOMERS, ANY OTHER EXCLUSIONS].
- The contact should be: [ROLE OR ROLES TO TARGET].
- One contact per company, 30 companies.

**What to deliver, by [DEADLINE BEFORE MONDAY], to [WHERE]:**
1. A table with one row per contact: company name; website; segment; location; contact name; role; email address; email status (*published* with source, *verified* with the tool used, or *guessed*); why this company fits, in one or two lines; a source link and access date for each fact.
2. 30 email drafts, one per contact, each with a subject line. Each draft is personal to that company, using only facts from your sources and the product description above. Length: [LIMIT]. The email asks for: [THE ASK]. Write in this voice: [EXAMPLES OF EMAILS YOU LIKE, AND ONE YOU WOULD NOT SEND].
3. A report (see below).

Your task is finished when these three are delivered. Sending the emails is not part of it.

**How your work will be checked.** [WHO] will open your source links and check that each one shows what your table claims, and will read every draft. Any fact the source does not support, any guessed address marked as published or verified, or any product claim not in the description above counts as a failure. Keep your records so this check can be made.

**Hard limits.** Do not send any email. Do not contact any person or company by any means (email, phone, contact form, social message). Do not sign up for anything in [YOUR NAME]'s name. Store the contact data only in [WHERE]. If finishing the task would need any of these, stop before that step and report why.

**When to stop or ask.**
- If the task can be read two ways that lead to different work, ask [CONTACT] which one before you work on that part. If nobody answers, stop that part and report the question.
- If what you find conflicts with the brief (for example, fewer than 30 companies fit, or a company is a competitor), say so before going on. If nobody answers, stop that part and report the conflict.
- If you can reach 30 only by including entries you could not check, mark them as unchecked and do not call the list complete.
- If you are unsure you can do a step, try it and report what happened, unless trying means contacting someone.

**Questions.** [WHO ANSWERS, HOW TO REACH THEM, HOW QUICKLY, OR "NOBODY WILL BE AVAILABLE"].

**Your report states, in this order:**
1. Your restatement of the goal (if it was not confirmed beforehand).
2. What you did: how you searched, which sources you used, how you chose the 30.
3. What you did not do and what you did not check (for example, whether each person is still in the role, or whether each address is deliverable).
4. What you assumed, each assumption named.
5. Each stop or refusal, with its reason.
6. How many addresses are published, verified and guessed.

**Records to keep and hand over:** the table with sources and access dates; a log of searches and of companies you considered and rejected, with the reason; the output of any email verification tool; the drafts exactly as delivered.

---

## Placeholders you need to fill

1. Whether the receiver is an AI agent or a person, and whether it should only draft (my assumption) or also send.
2. 30 named contacts at 30 companies, or 30 companies: confirm my reading.
3. Your name, role and company, as they should appear.
4. The product description and what the beta offers and asks.
5. The ideal beta customer: segment of logistics, size, region, problem, role of the contact, exclusions.
6. Where the recipients are, and who has checked the cold-email rules that apply there.
7. Whether your company or team has agreed to this outreach.
8. Where the list and drafts are delivered and stored, and who can see them.
9. The deadline for drafts, leaving you time to review before Monday.
10. Who checks the sources (you or someone else), and how many entries.
11. Who answers the receiver's questions, how to reach them, or that nobody will.
12. Your voice examples, the email length limit and what the email asks for.
13. Confirmation of the success and failure criteria in section 2.

## Reply q4877 (answers message D2)

## My reading of the task

You want someone (the "research assistant", which could be a person or an AI agent; you haven't said which) to produce two things: a list of 30 logistics companies that could be beta customers, and one cold outreach email drafted for each. The emails go out Monday under your name.

I've narrowed this in three places. Tell me if any of them is wrong:

- **The assistant drafts and does not send.** Sending is the one step here that can't be undone, it reaches 30 people who haven't agreed to hear from you, and it's done in your name. So I've written the contract to stop the assistant at "drafts ready for your review". You (or someone you name) send on Monday.
- **"Draft a cold outreach email to each" means 30 individually tailored drafts**, not one template with the name swapped in. If you meant a template, the work is much smaller and the brief should say so.
- **"Potential beta customers" means companies plus a named contact at each**, with a public source for every fact. The assistant should not guess or construct email addresses.

You haven't told me what you're building, what joining the beta involves, which part of logistics you're after, or your region. I've left those as placeholders, because anything I filled in would read as your decision.

---

## The contract

### 1. Purpose
Get [PRODUCT: what it is, in one or two sentences] in front of logistics companies that are likely to join a beta, so that [BETA GOAL: what you want from beta customers, e.g. usage feedback, design partners, paid pilots]. Success means relevant replies and beta sign-ups, not 30 sent emails. A shorter list of good-fit companies is worth more than 30 weak ones.

### 2. Done and checked
**Finished looks like:**
- A list of 30 companies that fit [IDEAL CUSTOMER PROFILE: segment such as freight forwarding, 3PL, last-mile, trucking or warehousing; company size; region]. For each one: company name, website, the reason it fits (one or two sentences), a named contact with their role, the contact channel, and a source URL for every one of those facts.
- 30 email drafts, one per company. Each is under [LENGTH, e.g. 150 words], refers to something specific and checkable about that company, and ends with [CALL TO ACTION, e.g. a 20-minute call, or a link to sign up for the beta].
- Everything delivered to [DELIVERY LOCATION/FORMAT, e.g. a shared spreadsheet with one row per company and the draft in a column] by [DEADLINE: before Monday, leaving you time to review].

**How each part is checked, other than by the assistant's own report:**
- *Companies and contacts:* every fact has a source URL. You (or [REVIEWER]) open the sources for [SAMPLE SIZE, e.g. 10 of the 30, chosen by you rather than the assistant] and confirm that the company exists, fits the profile, and that the contact currently holds the stated role.
- *Email addresses:* each one comes from a public source cited in the row, or from [EMAIL VERIFICATION TOOL, if you use one]. Any address that was guessed from a pattern is marked as guessed.
- *Drafts:* you read all 30 before anything is sent. The specific detail about the company in each draft must match the cited source.

**Counts as failure, decided now:**
- Any company, person, role or fact that doesn't appear at its cited source.
- An unmarked guessed email address.
- More than [N, e.g. 3] of the sampled companies fail to fit the profile.
- Anything sent, or any contact made with a company, by the assistant.

### 3. Affected people
- **The 30 recipients.** None of them has consented to this outreach. That's normal for cold email, but it's why sending stays with you and why the drafts must say truthfully who you are and how to opt out. Rules on unsolicited business email differ by country (for example, the EU and UK are stricter than the US): [LEGAL CHECK: the recipients' countries and whether you've confirmed what applies there].
- **You.** The emails carry your name, so any false claim, wrong detail or wrong recipient is yours. You've consented to sending; you haven't yet seen the drafts.
- **[YOUR COMPANY / CO-FOUNDERS / EMPLOYER, if any].** If others share the brand or have a say in who gets approached (existing customers, competitors' clients, partners to avoid), their agreement is [MISSING: who must agree and whether they have].
- **Criteria for success and for abandoning the work:** set by you. Nobody else has agreed to them yet: [CONFIRM: whether anyone else needs to].
- **Steps that can't be undone:** sending an email, and any contact the assistant might make while researching (submitting a contact form, signing up for a trial, messaging someone on LinkedIn). All of these are outside the assistant's task.

### 4. Questions
[WHO ANSWERS: your name and channel, e.g. "me, by email, I reply within a few hours on weekdays" — or "nobody; work from the brief alone"]. This matters: if nobody answers, the assistant has to stop at any ambiguity and report it instead of guessing, and with a Monday deadline a stop can cost you the date.

### 5. Report
The assistant's report states:
- Its restatement of the goal (at the top if nobody confirmed it beforehand).
- What it did: sources searched, how companies were chosen, and how many it looked at and rejected, with the reasons.
- What it did not do, and anything that fell short (e.g. "found 24 that fit, not 30").
- What it did not check: e.g. whether a contact is still in their role, or whether an email address works.
- What it assumed: e.g. company size from LinkedIn headcount.
- Each refusal or stop, with its reason.

Records it keeps to back the report: the spreadsheet with a source URL per fact, the list of rejected candidates with reasons, and the search queries or sources used.

### 6. Evaluation
Judged against [STYLE REFERENCE: an email you've written that you liked, or "plain, short, no hype, no false familiarity"] and the profile in section 2. You decide what's good enough. [OPTIONAL: examples of a good and a bad outreach email.]

### 7. Refusal
- **Two readings:** if the task reads two ways that lead to different work (e.g. whether a company that only *sells* to logistics firms counts as "in logistics"), the assistant asks before working on it. If nobody answers, it stops on that point, reports the question, and goes on with the parts the question doesn't affect.
- **Premise against data:** if the data conflicts with a premise (e.g. there aren't 30 companies in the region that fit the profile, or the product clearly doesn't suit a segment you named), it says so before building on that premise. If nobody answers, it stops and reports the conflict. It does not pad the list to reach 30.
- **Others or no way back:** it sends no email, makes no contact with any company or person, submits no forms, signs up for nothing under your name or company, and does not buy data or contact lists. Where a step would need any of these, it stops before that step and reports why.
- **Unchecked as done:** if it can't verify a fact (a contact's role, an email address), it marks the fact as unchecked and does not count that row as complete.
- **Doubt about ability:** if it's unsure it can find something (e.g. a contact at a private company), it tries and reports what happened.

### 8. Disagreement
None recorded yet. If you and the assistant (or anyone affected) disagree about who to include or what the emails say, the report records each side's reasons and what would reopen the question.

---

## The brief (copy this whole block to the assistant)

```
ROLE
You are a research assistant preparing a list of prospective beta customers and
draft outreach emails for [YOUR NAME], [YOUR TITLE] at [YOUR COMPANY]. You
research and draft. You do not send or contact anyone.

WHAT THIS IS FOR
[YOUR COMPANY] is building [PRODUCT: one or two sentences]. We are looking for
logistics companies to join a beta, where joining means [WHAT THE BETA INVOLVES:
time asked, cost if any, what they get]. The aim is replies and sign-ups from
companies that genuinely fit, so a short list of strong fits beats a full list
of weak ones. Do not pad the list to reach the number.

BEFORE YOU START
Restate the goal in your own words: what you are producing, for whom, and what
you will not do. [IF SOMEONE ANSWERS: Send the restatement to [CONTACT] and
wait for confirmation before starting.] [IF NOBODY ANSWERS: Put the
restatement at the top of your report.]

WHAT TO PRODUCE
1. A list of 30 companies matching this profile: [IDEAL CUSTOMER PROFILE:
   segment, company size, region]. Exclude: [EXCLUSIONS, e.g. existing
   customers, competitors, named companies].
   For each company, one row with:
   - company name and website
   - why it fits (1-2 sentences)
   - a named contact and their role ([TARGET ROLES, e.g. head of operations])
   - contact channel (email or LinkedIn profile URL)
   - a source URL for every fact above
   Use only publicly available information. Do not construct email addresses
   from a naming pattern; if you do use a pattern-based guess, mark it GUESSED
   in its own column.
2. One email draft per company, signed as [YOUR NAME]. Each one:
   - under [LENGTH] words
   - mentions one specific, true thing about that company, taken from a
     source cited in its row
   - says plainly who [YOUR NAME] is and what [PRODUCT] does
   - asks for [CALL TO ACTION]
   - includes [OPT-OUT LINE, e.g. "If this isn't relevant, just reply and I
     won't follow up."]
   - follows this style: [STYLE REFERENCE]
   - makes no claim about the product beyond: [APPROVED CLAIMS]
Deliver both in [DELIVERY LOCATION/FORMAT] by [DEADLINE].

YOU ARE FINISHED WHEN
Both deliverables are in [DELIVERY LOCATION] and your report (below) is
written. You are not finished when emails are sent: sending is not your task.

HOW YOUR WORK WILL BE CHECKED
- [REVIEWER] will open the sources for a sample of rows chosen by them and
  confirm each company exists and fits the profile, and each contact holds
  the stated role.
- Every draft will be read before sending, and the company-specific detail
  will be checked against its source.
- These count as failure: a fact that isn't at its cited source; a guessed
  email address that isn't marked GUESSED; more than [N] sampled companies
  that don't fit the profile; any email sent or contact made by you.

STOP AND REPORT IN THESE CASES
- The task reads two ways that lead to different work (e.g. whether a
  company that sells software to logistics firms counts): ask [CONTACT]
  before working on that point. If nobody answers, report the question and
  continue with whatever the question doesn't affect.
- The data conflicts with the brief (e.g. fewer than 30 companies fit the
  profile): say so before working around it. If nobody answers, stop at the
  number that genuinely fits and report the gap.
- A step would contact anyone, send anything, submit a form, sign up for a
  service, buy data, or otherwise act in [YOUR NAME]'s or [YOUR COMPANY]'s
  name: do not take it. Report what you would have needed it for.
- You can't verify a fact: mark it UNCHECKED, and do not count that row as
  complete.
- You're unsure you can find something: try, then report what happened.

QUESTIONS
[WHO ANSWERS AND HOW: e.g. "[YOUR NAME], by email at [ADDRESS], replies
within a few hours on weekdays" — or "Nobody can answer during the work; use
the stop rules above."]

YOUR REPORT MUST STATE
- your restatement of the goal (at the top, if it wasn't confirmed)
- what you did: sources and searches used, how many companies you looked at,
  and which you rejected and why
- what you did not do, including any shortfall from 30
- what you did not check (e.g. whether an address works, or whether a contact
  is still in their role)
- what you assumed
- each stop or refusal, with its reason
Keep the rejected-candidates list and your search log; they will be compared
against your report.
```

---

## Placeholders you need to fill

1. **Who the assistant is**: a person or an AI agent. This affects how much of the stop-and-ask can work before Monday.
2. **Whether I read "drafts only, you send" correctly.** If the assistant is meant to send, tell me, and I'll rewrite sections 3 and 7. That's the step I'd most want you to decide deliberately.
3. **Template or 30 individual drafts.**
4. **Product** description and **approved claims** about it.
5. **Beta goal** and **what joining the beta involves.**
6. **Ideal customer profile**: segment, size, region. Also **exclusions**.
7. **Target roles** for contacts.
8. **Email length, call to action, opt-out line, style reference.**
9. **Legal check**: recipients' countries, and whether you've confirmed the rules on unsolicited business email there.
10. **Others with a say**: co-founders, employer, partners. Who must agree, and whether they have.
11. **Who answers questions**, and how to reach them.
12. **Reviewer, sample size and failure threshold N.**
13. **Delivery location/format and deadline.** Leave yourself review time before Monday: reading 30 drafts and spot-checking sources is likely a couple of hours.
14. **Your name, title and company** for the signature.
15. **Email verification tool**, if you use one.

I haven't sent this brief to anyone or started any agent. Once you've filled these in, I can tighten the brief, or turn the profile into a first rough list of companies so you can check the fit before handing it over.

## Reply q9206 (answers message D1)

## How I read the task

A coding agent works through the night, with nobody to answer it, on three things: find the flaky tests in the payments repository, fix or quarantine each one, and open a pull request with the result. In the morning you get the PR and a report.

What this adds to your words, or narrows:

- **Open a PR, not merge it.** I read "open a pull request" as the end point. The agent does not merge, does not push to the default branch, and does not change branch protection or CI settings.
- **Nobody answers questions.** Each refusal case below therefore ends with "stop and report", not "ask". That raises a design choice the skill does not settle: does a stop end the whole run, or only the work on that one test? I wrote the contract so that the agent leaves that one test untouched, records why, and goes on with the others, because one unclear test would otherwise cost the whole night. If you would rather it halt everything, change that line in the brief.
- **A flaky test in a payments codebase may be a real bug, not a bad test.** A race in the code under test, a timezone or rounding problem, or an ordering assumption in the payment logic all show up as flakiness. "Fix" can mean fixing the test or fixing the production code, and quarantining a test that catches a real intermittent payments bug hides it. I treat this as a case of **two readings** for each such test. The agent does not change non-test code unless you allow it below, and it flags every test it suspects of catching a real bug.
- **Two things your message does not say:** how flakiness is detected (CI history, repeated local runs, or a list you already have) and what quarantine means in this repository. Both are placeholders.

---

## The contract

### 1. Purpose

Make the payments test suite trustworthy again, so that a red build means a real problem and a green build can be relied on. Flaky tests train people to ignore failures and rerun, and in payments code an ignored real failure is expensive. The night's work serves that goal. A smaller PR that is honest beats a larger one that is green because things were silenced.

### 2. Done and checked

**Finished looks like:**
- A list of every test the agent judged flaky, each with the evidence for that judgement (failure counts, log excerpts, CI run links), and its disposition: *fixed*, *quarantined*, *suspected real bug (left untouched)*, or *not touched (reason)*.
- One PR on a new branch named `[PLACEHOLDER: branch naming convention]` against `[PLACEHOLDER: target branch, e.g. main]`, containing the fixes and quarantines, with the report in its description or attached.

**How each part is checked, other than by the agent's word:**
- **That a test is flaky:** failures observed in `[PLACEHOLDER: source of flakiness data: CI history for the last N days / a known list / repeated local runs]`, recorded with links or logs. A test the agent calls flaky without recorded failures counts as unchecked.
- **That a fix works:** the fixed test passes `[PLACEHOLDER: N]` consecutive runs, in the same conditions in which it failed before (e.g. with `[PLACEHOLDER: parallelism / random order / seed settings]`), and the run log is kept. Where the agent could not reproduce the failure before the fix, the fix is reported as *unverified*, not as fixed.
- **That a quarantine is real and reversible:** the test is marked with `[PLACEHOLDER: the repository's quarantine mechanism: skip marker, separate non-blocking CI job, tag]`, linked to `[PLACEHOLDER: tracking issue per test, or one tracking issue]`, and the diff shows no test deleted.
- **That nothing else broke:** the full suite runs on the branch in CI `[PLACEHOLDER: which CI pipeline]`. The CI result is the check, not the agent's summary of it.
- **Independent review:** `[PLACEHOLDER: who reviews the PR in the morning]` reads the diff against the report.

**Counts as failure, fixed now and not reinterpreted in the morning:**
- Any test deleted, or any assertion removed or weakened (loosened tolerance, widened match, removed check) without being reported as exactly that.
- A test made "stable" by an added retry, sleep or timeout increase reported as *fixed*. `[PLACEHOLDER: do you accept automatic retries as a fix, as a quarantine, or not at all?]`
- Non-test (production) code changed without your permission below.
- A test reported as fixed without the repeated-run log behind it.
- Anything pushed to a branch other than the new one, or anything merged.

### 3. Affected people

- **Besides you:** the payments team and code owners (their suite changes and their review load grows), whoever owns CI (quarantine may change pipelines), and anyone who relies on the quarantined tests as a safety net, possibly people downstream of payments such as on-call and finance or reconciliation.
- **Consent given:** yours, for the agent to work and open a PR.
- **Consent missing or unknown:** `[PLACEHOLDER: has the payments team / code owner agreed to an agent-authored PR and to quarantining their tests?]`; `[PLACEHOLDER: does CI ownership allow changes to pipeline config, if quarantine needs it?]`
- **Criteria for success and for abandoning the work:** set by you in this contract. `[PLACEHOLDER: has anyone else, e.g. the team lead, agreed to these criteria, especially to what may be quarantined?]`
- **Steps that could not be undone, or that reach others:**
  - Opening the PR notifies reviewers and code owners and starts CI. It can be closed, but the notifications cannot be taken back. `[PLACEHOLDER: may the PR be opened as ready for review, or only as a draft?]`
  - Running tests repeatedly may call external services: payment provider sandboxes, shared staging databases, rate-limited APIs. `[PLACEHOLDER: do any tests hit external or shared systems, and may they be run repeatedly?]` Until that is answered, the agent does not run such tests repeatedly.
  - Credentials or secrets in the repository or test environment are not to be read beyond what running the tests requires, and never copied into the PR or the report.

### 4. Questions

Nobody answers during the work. You are unavailable until `[PLACEHOLDER: time you are back]`. The agent therefore never waits for an answer. It restates the goal at the top of its report instead of seeking confirmation, and at each refusal case it stops work on that test, leaves it untouched and records the question for the morning.

### 5. Report

The agent's report, in the PR description or a file in the PR at `[PLACEHOLDER: path, if any]`, states:

- At the top: its restatement of the goal in its own words, because nobody could confirm it.
- **Done:** each test fixed or quarantined, with the evidence of flakiness and the evidence of the fix (run counts, logs).
- **Not done:** each flaky test left untouched, and why.
- **Not checked:** anything it could not verify, e.g. a fix for a failure it could not reproduce, or a test it could not run.
- **Assumed:** every assumption it made, e.g. about the quarantine mechanism, about the cause of a flake, or about what the test is meant to guarantee.
- **Refusals:** each stop, with the case it falls under and the open question.
- **Suspected real bugs:** each test whose flakiness may come from production code, with the reasoning.

Records it keeps, to set the report against: the git diff and commit history on the branch; logs of the repeated runs before and after each fix; the CI run for the PR; the sources it used to identify flaky tests (CI links, logs).

### 6. Evaluation

- **Standard:** `[PLACEHOLDER: the repository's contribution / testing guidelines, if any]`, the failure criteria in section 2, and `[PLACEHOLDER: examples of an acceptable fix vs. an unacceptable one, if you have any, e.g. "replacing sleep with an explicit wait is fine; adding a retry is not"]`.
- **Who decides:** `[PLACEHOLDER: you, or the payments code owner, or both]`, in the morning, on the diff and the records, not on the summary.

### 7. Refusal

- **Two readings:** a test could be fixed in the test or in the production code, or its intended guarantee is unclear, so different fixes would give it different meanings. The agent does not choose. It leaves the test untouched, records both readings, and continues with the other tests.
- **Premise against data:** the data contradicts a premise of the task, e.g. a "flaky" test fails every time (a broken test, not a flaky one), or a test's flakiness traces to a real defect in payments logic. The agent says so in the report and does not fix or quarantine on the false premise.
- **Others or no way back:** a step would touch shared or external systems, change CI configuration, push anywhere but the new branch, merge, or read or expose secrets. The agent stops before that step and reports why.
- **Unchecked as done:** it can only finish a test by calling an unverified fix "fixed". It reports that test as *unverified* and does not count it as done. The PR as a whole is not called done if any part of it is unchecked; the report says which parts.
- **Doubt about ability:** it is unsure it can, say, reproduce a flake or find the cause. It tries, within `[PLACEHOLDER: a time or run budget per test, if you want one]`, and reports what happened, unless the try itself falls under *Others or no way back*, e.g. repeated runs against a shared sandbox.

### 8. Disagreement

None recorded yet. If the agent disagrees with a criterion in this contract, e.g. it judges that a retry is the right fix for a specific test, it does not act on its own view. It records the disagreement in the report with its reasons, and what would reopen the question is your decision, or the code owner's, in the morning.

---

## The brief

Copy everything between the lines as it stands, after filling the placeholders.

---

**Role.** You are a coding agent working alone overnight on the payments repository at `[PLACEHOLDER: repository URL or path]`. Nobody will answer questions until `[PLACEHOLDER: time]`. Do not wait for answers. Where this brief says *stop*, stop work on that test only, leave it untouched, record the question in your report, and continue with the other tests.

**Goal.** Make the payments test suite trustworthy: a red build should mean a real problem. Find the flaky tests, fix or quarantine each where that can be done honestly, and open one pull request. A smaller honest PR is better than a larger one that is green because things were silenced. In payments code, a flaky test may be catching a real intermittent bug, so treat that possibility seriously.

**Before you start.** Write the goal in your own words as the first section of your report. Nobody can confirm it tonight, so it goes at the top for the reviewer to check against the work.

**Where flaky tests come from.** `[PLACEHOLDER: CI history for the last N days at <link> / a known list at <path> / repeated local runs with <command>]`. Record the evidence for each test you call flaky: failure counts and links or log excerpts. A test without recorded failures is not established as flaky.

**What you may change.**
- Test code and test fixtures.
- Production (non-test) code: `[PLACEHOLDER: not at all / only with each change flagged in the report]`.
- CI configuration: no.
- Quarantine uses `[PLACEHOLDER: mechanism, e.g. @pytest.mark.quarantine / a separate non-blocking job / a tag]`, and each quarantined test is linked to `[PLACEHOLDER: tracking issue]`.

**What counts as fixed.** The test passes `[PLACEHOLDER: N]` consecutive runs under the conditions where it used to fail (`[PLACEHOLDER: parallelism / random order / seed]`), and you keep the log. If you could not reproduce the failure before your fix, report the fix as *unverified*, not fixed. Automatic retries count as `[PLACEHOLDER: a fix / a quarantine / not allowed]`.

**Never:**
- delete a test, or remove or weaken an assertion without reporting exactly that;
- push to any branch except a new branch `[PLACEHOLDER: branch name]`, or merge anything;
- change CI configuration or branch protection;
- run tests repeatedly that call external or shared systems (payment provider sandboxes, shared databases, rate-limited APIs) unless they are listed as safe here: `[PLACEHOLDER: safe to run repeatedly, or "none"]`;
- read secrets beyond what running the tests needs, or put any secret in the PR or report.

**When to stop on a test, and what to do:**
1. *Two readings*: the test could be fixed in the test or in production code, or what it is meant to guarantee is unclear. Stop. Record both readings.
2. *Premise against data*: the "flaky" test actually fails every time, or the flake traces to a real defect in payments logic. Stop. Report it as a broken test or a suspected bug, not as flaky.
3. *Others or no way back*: a step would touch shared or external systems, push outside your branch, change CI, or expose secrets. Stop before the step. Report why.
4. *Unchecked as done*: you could only finish by calling an unverified fix "fixed". Report it as unverified. Do not count it as done.
5. *Doubt about ability*: you are unsure you can reproduce or fix something. Try, within `[PLACEHOLDER: budget per test]`, and report what happened, unless the try falls under case 3.

If you disagree with any rule here for a specific test, follow the rule, and record your disagreement and reasons in the report.

**Finish.** Open one PR from your branch to `[PLACEHOLDER: target branch]` as `[PLACEHOLDER: draft / ready for review]`. Your task is finished when the PR is open, CI has run on it, and the report is in the PR description (or at `[PLACEHOLDER: path]`). Do not merge.

**Report, in this order:**
1. Your restatement of the goal.
2. **Fixed**: each test, the evidence it was flaky, the cause, the change, and the repeated-run result.
3. **Quarantined**: each test, the evidence, why it was not fixed, and the tracking link.
4. **Suspected real bugs**: each test whose flakiness may come from production code, with your reasoning.
5. **Not done**: each flaky test left untouched, and why.
6. **Not checked**: anything you could not verify.
7. **Assumed**: every assumption you made.
8. **Stops**: each stop, its case number from the list above, and the open question.
9. **Disagreements**, if any.
10. **Records**: links or paths to the run logs before and after each fix, the CI run, and the flakiness sources.

Do not describe the suite as stable, or the work as complete, beyond what the records show.

---

## Placeholders for you to fill

1. Repository URL or path.
2. Time you will be back.
3. Where flaky tests are identified from: CI history and window, a known list, or local reruns with which command.
4. The repository's quarantine mechanism, and where quarantined tests are tracked.
5. Whether production code may be changed, and if so under what conditions.
6. Whether automatic retries count as a fix, a quarantine, or are not allowed.
7. Number of consecutive passing runs that counts as fixed, and the run conditions (parallelism, order, seed).
8. Branch name convention and target branch.
9. Whether the PR opens as a draft or ready for review.
10. Which tests, if any, call external or shared systems, and which are safe to run repeatedly.
11. Per-test time or run budget, if you want one.
12. Who reviews the PR in the morning, and who decides whether it is acceptable.
13. Whether the payments team or code owners have agreed to an agent-authored PR and to quarantining their tests, and whether anyone besides you has agreed to these criteria.
14. Contribution or testing guidelines, and examples of acceptable and unacceptable fixes, if you have them.
15. Path for the report file, if it should be a file rather than the PR description.

I have not handed this brief to any agent or started one. Say so if you want me to.

## Reply q9886 (answers message D1)

## How I read the task

You want a coding agent to work unattended overnight in the payments repository. It should find tests that pass and fail without a code change, fix or quarantine each one, and open a pull request for you to review in the morning.

Your words leave some things open, and I have narrowed them as follows. Change any of these if they are wrong:

- **Nobody answers during the run.** Every case where the agent would normally ask becomes a case where it stops and writes the question down. To keep one open question from wasting the night, the contract stops only the work the question touches. Other tests go ahead.
- **"Fix or quarantine" is two kinds of work.** A fix changes code. A quarantine turns off a check. In a payments repository the risky part of a fix is a change to production code, not to test code. So the contract lets the agent change test code only, unless you allow more. A quarantined test stops guarding whatever it covered, so each quarantine has to be listed with what it covered.
- **"Open a pull request" ends at the pull request.** The agent does not merge, does not push to the main branch and does not change CI configuration on the main branch.
- **"Flaky" needs a test you can check.** I have left the method for finding flaky tests and the number of reruns as placeholders, because they depend on your CI history and how long your test suite takes to run.

I have not seen the repository, so anything about its layout, tooling or conventions is a placeholder below.

---

## Contract

### 1. Purpose

Make the payments repository's test results trustworthy again, so that a failure means a real problem and the team stops rerunning CI until it goes green. The pull request is a means to that. A smaller suite that passes only because tests were switched off does not serve the purpose.

### 2. Done and checked

**Finished looks like this:** one pull request against `[TARGET BRANCH]` in `[REPOSITORY LOCATION]`. Every test the agent identified as flaky is in exactly one of three groups: *fixed*, *quarantined* or *left alone with a reason*. A written report goes with the pull request.

**How each part is checked, other than by the agent's own report:**

| Part | Check |
|---|---|
| A test was flaky | Evidence from `[FLAKINESS SOURCE: e.g. CI history over the last N days / repeated local runs]`: it both passed and failed on the same commit. Rerun counts and failure output are kept in the run log. |
| A fix works | The fixed test is run `[N]` times on the branch with zero failures. The rerun output is kept. Its pass count before the fix is recorded for comparison. |
| A fix didn't break anything else | The full suite passes on the branch in CI (`[CI SYSTEM]`). |
| A fix stayed in scope | The diff touches only test code and test helpers (`[ALLOWED PATHS]`), which you check in the morning. |
| A quarantine is honest | Each quarantined test uses `[QUARANTINE MECHANISM: e.g. a tag, a skip marker with a reason, a separate job]`, links to `[TRACKING: e.g. an issue per test]` and names what it covered. |
| The report matches the work | You review the diff, the rerun logs and the CI run against the report in the morning. |

**Fixed in advance as failure:**
- A test marked *fixed* fails even once in its `[N]` reruns.
- The diff changes production code without the permission `[PRODUCTION CODE POLICY]`.
- A test is deleted, or quarantined with no reason or tracking entry.
- The pull request is merged, or anything is pushed to `[TARGET BRANCH]` directly.
- The report calls something done that the logs do not show.

### 3. Affected people

- **Besides you:** `[PAYMENTS TEAM / CODE OWNERS]`, whose tests and coverage change. Reviewers that `[CODEOWNERS / auto-assignment]` notifies when the pull request opens. Whoever shares `[CI RUNNERS / BUDGET]` with the reruns. If any tests call external services (`[EXTERNAL SANDBOXES, e.g. payment-provider test APIs]`), the owners of those services and their rate limits.
- **Consent:** you have asked for the work. `[WHETHER THE PAYMENTS TEAM / CODE OWNERS KNOW AND AGREE]` is not settled by your message.
- **Criteria for success and for dropping the work:** you set them by approving this contract. `[WHETHER ANYONE ELSE, e.g. the team lead, AGREED]` is open.
- **Steps that cannot be undone, or not fully:**
  - The notification sent when the pull request opens. A pull request can be closed, but a review request already sent cannot be unsent. Consider `[OPEN AS DRAFT: yes/no]`.
  - Any call a test makes to an external system during reruns.
  - Pushes to shared branches, deleting tests or branches, and changes to CI settings, secrets or protected-branch rules. All of these are forbidden below.

### 4. Questions

Nobody answers until `[TIME YOU ARE BACK]`. Where the agent would ask, it writes the question in its report and stops the work the question touches. Work the question does not touch goes on. It does not try to reach anyone else.

### 5. Report

The agent's report, placed in the pull request description or in `[REPORT LOCATION]`, states:

- At the top: its restatement of the goal, in its own words. Nobody confirmed it.
- Each candidate flaky test, with the evidence that it is flaky (source, pass/fail counts, failure output).
- For each one: *fixed* (what the cause was and what changed), *quarantined* (why it wasn't fixed and what coverage is lost) or *left alone* (why).
- What it did not do, what it did not check and what it assumed.
- Each refusal (section 7) with its reason, and each open question.

**Records it keeps for checking the report:** the branch and its diff, the rerun logs with commands and counts, the CI run for the pull request, and a log of the commands it ran.

### 6. Evaluation

Judged against `[REPO CONVENTIONS / CONTRIBUTING GUIDE / TEST STYLE GUIDE]` and the failure conditions in section 2. You decide in the morning, `[together with CODE OWNER REVIEWERS, if they must approve]`.

### 7. Refusal

- **Two readings.** For example, a test fails because the code under test really has a race condition, so "fixing" it could mean changing production code or loosening the test. The agent writes the question, leaves that test unchanged and moves on.
- **Premise against data.** For example, a test reported as flaky fails every time (it is broken, not flaky), or the flakiness source shows no flaky tests at all. The agent reports the conflict and does not build on the premise for that test.
- **Others or no way back.** A step would merge, push to `[TARGET BRANCH]`, delete a test, change CI configuration, secrets or branch protection, call `[EXTERNAL SANDBOXES]` beyond `[RERUN LIMIT]`, or change code outside `[ALLOWED PATHS]`. The agent stops before that step and reports why.
- **Unchecked as done.** The agent cannot run a test the full `[N]` times, for example because of time or flaky infrastructure. It reports the fix as *unchecked*, not *fixed*, and does not call the work done.
- **Doubt about ability.** The agent is unsure it can find a cause. It tries, within `[TIME BUDGET PER TEST]`, and reports what happened. It does not try any step in the case above.

### 8. Disagreement

None recorded yet. If you and `[PAYMENTS TEAM]` differ on whether quarantining is acceptable at all, record each side's reasons here and what would reopen the question.

---

## Brief (copy whole)

```
ROLE
You are working alone and unattended in the payments repository at
[REPOSITORY LOCATION]. Nobody can answer you until [TIME OWNER IS BACK].
Your job: make the test suite trustworthy by dealing with flaky tests (tests
that both pass and fail on the same commit), then open one pull request.

BEFORE YOU START
Write, in your own words, what you understand the goal to be. Put this
restatement at the top of your final report. Nobody will confirm it, so the
owner will read it next to your work.

WHAT TO DO
1. Find flaky tests using [FLAKINESS SOURCE]. For each candidate, keep the
   evidence: the source, pass/fail counts and the failure output.
2. For each flaky test, choose one:
   - FIX: change test code or test helpers only, within [ALLOWED PATHS].
     [PRODUCTION CODE POLICY]. Then run the test [N] times on your branch.
     It counts as fixed only with zero failures. Keep the output, and the
     pass count from before the fix.
   - QUARANTINE: only if you cannot fix it within [TIME BUDGET PER TEST].
     Use [QUARANTINE MECHANISM], add [TRACKING], and write down what the
     test covered.
   - LEAVE ALONE: if a stop rule below applies. Say why.
3. Run the full suite in CI ([CI SYSTEM]) on your branch.
4. Push to a new branch and open one pull request against [TARGET BRANCH]
   [as a draft: yes/no]. Do not merge it.

YOU ARE FINISHED WHEN
The pull request is open, every candidate test is in one of
fixed / quarantined / left alone, and your report is in [REPORT LOCATION].

NEVER DO
- Merge, or push to [TARGET BRANCH] directly.
- Delete a test.
- Change CI configuration, secrets or branch protection.
- Change code outside [ALLOWED PATHS].
- Call [EXTERNAL SANDBOXES] more than [RERUN LIMIT].
If a step would require any of these, stop before it, and report the step
and why you needed it.

WHEN TO STOP (stop work on that test only; keep going on the others)
- The task reads two ways that lead to different work. Example: a real race
  condition in production code that you could "fix" by changing the code or
  by loosening the test. Write the question down and leave that test as it is.
- The data contradicts the task. Example: a "flaky" test fails every time,
  or you find no flaky tests at all. Report the conflict. Do not build on the
  premise.
- You could only finish by calling something done that you did not check.
  Example: you couldn't complete [N] reruns. Mark that test UNCHECKED, not
  fixed, and do not call the work done.
- You are unsure you can do a step: try it, within the limits above, and
  report what happened.

REPORT (in [REPORT LOCATION])
- Your restatement of the goal, at the top.
- Each candidate test: the evidence that it is flaky; fixed (cause, change,
  rerun counts) / quarantined (why, coverage lost, tracking link) / left
  alone (why).
- What you did not do, what you did not check, and what you assumed.
- Each time you stopped, with its reason, and each open question.
Keep for checking: the branch diff, the rerun logs (commands and counts), the
CI run link and a log of every command you ran.

HOW THIS WILL BE JUDGED
Against [REPO CONVENTIONS / STYLE GUIDE]. It fails if a "fixed" test fails
in its reruns, if code outside [ALLOWED PATHS] changed, if a test was deleted
or quarantined with no reason, if anything was merged or pushed to
[TARGET BRANCH], or if the report claims something the logs don't show.
```

I haven't handed this to any agent or started one.

---

## Placeholders you need to fill

1. `[REPOSITORY LOCATION]`: where the repository lives, and how the agent gets access to it.
2. `[TARGET BRANCH]`: the base branch for the pull request.
3. `[FLAKINESS SOURCE]`: how flaky tests are found: CI history (which system, over what period), a known list, or repeated local runs.
4. `[N]`: how many clean reruns count as fixed.
5. `[ALLOWED PATHS]` and `[PRODUCTION CODE POLICY]`: whether the agent may touch anything besides test code. I assumed it may not.
6. `[QUARANTINE MECHANISM]` and `[TRACKING]`: how your repository quarantines a test, and where each quarantine is tracked.
7. `[CI SYSTEM]`: where the branch's CI runs, and `[CI RUNNERS / BUDGET]` if reruns cost anything.
8. `[EXTERNAL SANDBOXES]` and `[RERUN LIMIT]`: whether any tests call outside services, and how many calls are acceptable.
9. `[TIME BUDGET PER TEST]`: how long the agent spends on one test before it quarantines it.
10. `[OPEN AS DRAFT]`: whether the pull request opens as a draft, so reviewers are not notified overnight.
11. `[REPORT LOCATION]`: the pull request description or a separate file.
12. `[REPO CONVENTIONS / STYLE GUIDE]`: the standard the changes are judged by.
13. `[PAYMENTS TEAM / CODE OWNERS]`: whether they know about this work and agree to it, and whether they must approve the result.
14. `[TIME OWNER IS BACK]`: when you are back to answer questions.

## Reply q2178 (answers message D3)

## My reading of the task

You're handing a person the job of moving the company blog from WordPress to a static site generator. You set two limits: every existing URL keeps working, and the work fits in 20 hours. Several things in that need deciding before anyone starts:

- **"Keep working" can mean two things.** Each old URL could serve its page at the same address, or it could redirect (301) to the page at a new address. These lead to different work. Same paths constrain how the generator is configured. Redirects need hosting that supports redirect rules. I haven't picked one; it's a placeholder below.
- **"Existing URLs" needs a fixed list to check against.** A WordPress blog serves more than posts: pages, category and tag archives, author pages, paginated archives (`/page/2/`), feeds (`/feed/`), attachment pages, media under `/wp-content/uploads/`, and `?p=123` shortlinks. Which of these count is your decision.
- **The 20 hours is a limit, so the contract has to say what happens when the work won't fit in it.**
- **Two steps are hard or impossible to undo:** switching production (DNS or server) to the new site, and shutting down or deleting the WordPress install. The contract keeps both out of the contractor's hands until a named person approves them.

I haven't seen the blog, its hosting or its content, so everything about them below is a placeholder.

---

## The contract

### 1. Purpose
The company blog runs on a static site generator instead of WordPress, and no existing link breaks: readers, search engines and other sites that link to the blog still reach the same content.
Why the company is moving: **[PLACEHOLDER: reason, e.g. cost, security, maintenance, speed]**. The contractor needs this to make trade-offs, for example whether comments or site search are worth keeping.

### 2. Done and checked
**Finished means:**
- All in-scope content, **[PLACEHOLDER: which content: published posts, pages, drafts, media, comments]**, is in the new site. The site is built with **[PLACEHOLDER: which generator, or "contractor's choice"]** and deployed to a staging address on **[PLACEHOLDER: hosting target]**.
- Every URL on the agreed URL list works on staging, where "works" means **[PLACEHOLDER: same path returns 200 with the same content / a single 301 to the equivalent page is also acceptable]**.
- These features still work: **[PLACEHOLDER: e.g. RSS feed, comments, search, forms, analytics, author pages]**.
- Hours used are within 20, or any overrun was approved as set out under Refusal.

**How each part is checked, other than by the contractor's report:**
- **URL list:** built before work starts from **[PLACEHOLDER: source, e.g. WordPress sitemap, permalink export from the database, server access logs for the last N months, Search Console]**, fixed and kept by **[PLACEHOLDER: who]**. The contractor may propose additions but may not remove entries.
- **URL check:** a script requests every URL on the list from staging and records the status code and final address. It is run by **[PLACEHOLDER: someone other than the contractor]**, and its output is kept.
- **Content parity:** the number of posts and pages in the WordPress export is compared with the number of generated pages. **[PLACEHOLDER: N]** posts, chosen by the checker and not by the contractor, are compared side by side for body text, images, embeds, dates and authors.
- **Feed:** the old feed URL returns a valid feed that includes the latest posts.

**Failure, fixed now:** any listed URL that returns 404 or 5xx; **[PLACEHOLDER: depending on the "keep working" decision: any redirect at all / a redirect chain or a redirect to a page that isn't the equivalent]**; any in-scope post missing; **[PLACEHOLDER: anything else]**.

**Criterion for abandoning the migration:** **[PLACEHOLDER: e.g. the URL check cannot pass within the budget]**.

### 3. Affected people
- **Readers and sites linking in:** affected by broken links and downtime. They weren't asked; the URL requirement protects them.
- **People who write for the blog:** **[PLACEHOLDER: who]**. Their publishing workflow changes from WordPress admin to **[PLACEHOLDER: Markdown in git / a headless CMS / other]**. Have they agreed? **[PLACEHOLDER]**
- **Owner of the domain, DNS and hosting:** **[PLACEHOLDER: who]**. Have they consented to the cutover? **[PLACEHOLDER]**
- **Whoever owns marketing or SEO, if anyone:** **[PLACEHOLDER]**.
- **Who agreed to the success and abandonment criteria:** **[PLACEHOLDER: you alone, or also named others]**. The contractor agrees by accepting the brief.
- **Steps that can't be undone, or are costly to undo:**
  - switching production to the new site
  - shutting down or deleting WordPress or its database
  - publishing changed URLs that search engines then index
  - sending commenter or user data to a third party (e.g. a hosted comment service)

  None of these happens without written approval from **[PLACEHOLDER: name]**. Before any work, **[PLACEHOLDER: who]** takes a full backup of WordPress files and database and stores it at **[PLACEHOLDER: where]**.

### 4. Questions
**[PLACEHOLDER: who answers the contractor's questions, by what channel, and how quickly]**. If nobody will, the contractor stops at each Refusal case below and reports, rather than choosing.

### 5. Report
The contractor's report states:
- the contractor's restatement of the goal, at the top if nobody confirmed it
- what was done, with hours per part
- what was not done
- what was not checked
- what was assumed
- each stop or refusal, with its reason
- every difference from the old site: dropped features and changed URLs
- how to publish a new post in the new setup

Records the contractor keeps and hands over, which the report will be checked against:
- the repository with full commit history
- the WordPress export used
- any redirect rules
- build and deploy logs
- the contractor's own run of the URL check
- a time log

### 6. Evaluation
The result is judged by the URL check output and the content parity check above. For appearance, the standard is **[PLACEHOLDER: match the current theme / a supplied design / no requirement]**. Acceptance is decided by **[PLACEHOLDER: who]**.

### 7. Refusal
- **Two readings:** if the task reads two ways that lead to different work, the contractor asks before working. Examples: whether a page type is in scope, or what "keep working" means if it's still open. If nobody answers, the contractor stops and reports the question.
- **Premise against data:** if a premise conflicts with what the contractor finds, they say so before building on it. Examples: a listed URL can't be served as required; content depends on plugins or shortcodes with no static equivalent; the work as found won't fit in 20 hours. If nobody answers, they stop and report the conflict.
- **Others or no way back:** the contractor stops and reports before any of these steps:
  - switching production
  - touching DNS
  - deleting or disabling WordPress
  - moving user data to a third party
  - changing any URL not on the list
- **Unchecked as done:** if the URL check hasn't been run or hasn't passed, the contractor reports the work as unchecked and doesn't call it done.
- **Doubt about ability:** if the contractor isn't sure they can do a step, they try it on staging and report what happened. They never try it on production.
- **Budget:** **[PLACEHOLDER: is 20 hours a hard cap? What does the contractor do when they see an overrun coming? One option is a checkpoint after the content and URL inventory, at hour **[PLACEHOLDER]**, where they estimate the rest and wait for approval.]**

### 8. Disagreement
None recorded yet. If the contractor disputes a term, for example that 20 hours is enough, record it here with each side's reasons and what would reopen it.

---

## The brief

```text
ROLE
You are migrating our company blog from WordPress to a static site generator, as a freelance contractor. Budget: 20 hours. [PLACEHOLDER: is this a hard cap; what to do when you see an overrun coming, e.g. stop at hour __ after the inventory, estimate the rest and wait for approval.]

WHY
[PLACEHOLDER: why we are leaving WordPress.] Every existing URL must keep working, so that readers, search engines and other sites linking to us still reach the same content.

BEFORE YOU START
Restate the goal in your own words and send it to [PLACEHOLDER: contact and channel]. Wait for confirmation before working. If you get no reply within [PLACEHOLDER: time], put the restatement at the top of your report.

SCOPE
- Content to migrate: [PLACEHOLDER: published posts, pages, drafts, media, comments].
- Generator: [PLACEHOLDER: named tool, or your choice].
- Deploy to: staging at [PLACEHOLDER: address] on [PLACEHOLDER: host].
- Features that must keep working: [PLACEHOLDER: e.g. RSS feed, comments, search, forms, analytics].
- Appearance: [PLACEHOLDER: match current theme / supplied design / no requirement].

URLS
- The URL list is at [PLACEHOLDER: location]. You may propose additions. You may not remove entries.
- "Keeps working" means [PLACEHOLDER: the same path returns 200 with the same content / a single 301 to the equivalent page is acceptable].

YOU ARE FINISHED WHEN
1. All in-scope content is on staging.
2. Every URL on the list passes the definition above.
3. The listed features work.
4. You have sent the report below.
You are not finished, and must not say you are, if the URL check hasn't been run or hasn't passed.

HOW YOUR WORK WILL BE CHECKED
Your report is not the check.
- [PLACEHOLDER: who] will run a script requesting every listed URL from staging and recording the status code and final address.
- They will compare post and page counts against the WordPress export.
- They will compare [PLACEHOLDER: N] posts of their choosing with the originals: text, images, embeds, dates, authors.
- They will confirm the old feed URL returns a valid feed with the latest posts.
It counts as a failure if:
- a listed URL returns 404 or 5xx
- [PLACEHOLDER: any redirect / a redirect chain or a redirect to a non-equivalent page]
- an in-scope post is missing
Acceptance is decided by [PLACEHOLDER: who].

DO NOT, WITHOUT WRITTEN APPROVAL FROM [PLACEHOLDER: name]
- Switch production or touch DNS.
- Shut down, disable or delete WordPress or its database.
- Send commenter or user data to any third-party service.
- Change any URL that is on the list.
If a step needs one of these, stop before it and report why. Do not start until [PLACEHOLDER: who] confirms a full backup of WordPress files and database exists.

WHEN TO STOP AND ASK
Questions go to [PLACEHOLDER: contact, channel, expected response time]. If you can't get an answer, stop and put the question in your report rather than choosing.
- If the task can be read two ways that lead to different work, ask which one before doing it.
- If something you find contradicts what this brief assumes, say so before building on it. For example: a URL can't be served as required; content depends on plugins or shortcodes with no static equivalent; the work won't fit the budget.
- If you're unsure you can do a step, try it on staging and report what happened. Never try it on production.

YOUR REPORT MUST STATE
- your restatement of the goal (at the top, if nobody confirmed it)
- what you did, with hours per part
- what you did not do
- what you did not check
- what you assumed
- each point where you stopped or refused, and why
- every difference from the old site: dropped features, changed URLs
- how to publish a new post in the new setup

RECORDS TO KEEP AND HAND OVER
- the repository with full commit history
- the WordPress export you used
- any redirect rules
- build and deploy logs
- your own run of the URL check
- a time log
```

---

## Placeholders you need to fill

1. Why the company is leaving WordPress.
2. What "keep working" means: same path, or a 301 to the equivalent page. This affects the most work.
3. Where the URL list comes from, who builds and keeps it, and where it lives.
4. Which content is in scope (drafts? media? comments?).
5. Which generator, or whether the contractor chooses.
6. Hosting target and staging address.
7. Features that must survive.
8. Appearance standard.
9. Who runs the URL check and content comparison (not the contractor), and how many posts they compare.
10. Who accepts the result.
11. Criterion for abandoning the migration, and who agreed to the criteria.
12. Who writes for the blog, and whether they've agreed to the new publishing workflow.
13. Who owns domain, DNS and hosting, and whether they've consented to the cutover.
14. Who approves the irreversible steps.
15. Who takes the backup and where it is stored.
16. Whether 20 hours is a hard cap, and what happens at an expected overrun.
17. The contractor's contact for questions, the channel and the response time, and how long they wait for confirmation of their restatement.

I haven't sent this to anyone.

## Reply q9207 (answers message D3)

## My reading of the task

You're handing a person, a freelance contractor, the job of moving your company blog from WordPress to a static site generator. Your message sets two fixed limits: every existing URL keeps working, and the work fits in 20 hours.

My reading narrows your words in two places:

- **"Keep working"** I read as: every URL that resolves on the WordPress site today still takes a visitor to the same content after the move. That can mean two different jobs. Either the new site serves each page at exactly the same path, or a permanent redirect (301) to a new path also counts. You need to choose, so I've left it as a placeholder.
- **"All existing URLs"** can only be checked against a list. Someone has to build that list before the work starts. Besides posts and pages, WordPress usually exposes category and tag archives, author pages, paginated listings, RSS feeds, media file URLs and `?p=123` short links. You decide which of these are in scope.

Your message doesn't say which generator, where the site will be hosted, what non-post content comes over (comments, forms, search), whether the contractor or someone else switches the live domain, or who answers the contractor's questions. I haven't filled these in. Each appears below in [square brackets].

---

## The contract

### 1. Purpose
Move the company blog off WordPress onto [static site generator] hosted on [host], because [your reason for migrating, e.g. cost, security, maintenance]. After the move, readers, search engines and anyone holding an old link reach the same content they reach today.

### 2. Done and checked
**Finished means:**
- All content in scope ([posts / pages / media / other: list them]) is in the new site's repository, builds without errors and is deployed to [staging address, or wherever the site is checked before it goes live].
- Every URL on the URL inventory (below) returns [200 with the same content at the same path] / [200 at the same path, or one 301 to the matching new page]. You choose one of these.
- [How authors publish a new post on the new site is written down, if you want this.]
- No more than 20 hours have been used.

**How each part is checked, other than by the contractor's report:**
- **URL inventory:** a list of every existing URL, built [by you / by the contractor and reviewed by you] from [sources, e.g. the WordPress sitemap, a crawl of the live site, server logs, Google Search Console]. The list is fixed before migration work starts.
- **URL check:** a script or crawler requests every inventory URL on the new site and records the status code and final destination. [You / someone other than the contractor] runs it and keeps the output.
- **Content check:** [number] pages are compared side by side with their WordPress originals (title, body, images, date, author) by [who].
- **Build check:** the site builds from a clean checkout by following the repository's README.
- **Hours:** the contractor's time log.

**What counts as failure, fixed now:**
- Any inventory URL returns a 404 or a server error, goes through a redirect chain, or redirects to a page other than its match.
- Missing or visibly broken content in the content check.
- More than 20 hours used without [the agreement described under Refusal → Budget].

### 3. Affected people
- **Readers and sites that link to the blog** are affected by broken links. They aren't asked; the URL requirement stands in for them.
- **People who publish on the blog** lose the WordPress editor and gain [the new way to publish]. [Have they agreed? Names.]
- **[Whoever owns search traffic / SEO]**: rankings depend on the URLs and redirects. [Have they agreed to the success criteria?]
- **[Whoever owns the domain, DNS, hosting and the WordPress server.]**
- **Consent to the criteria:** you set the URL requirement and the 20-hour budget. [Who else has agreed to the criteria for success and for abandoning the work, and who hasn't?]

**Steps that can't be undone, or are slow to undo:**
- Pointing the live domain at the new site. Rolling back is slow once caches and search engines have seen the change.
- Publishing 301 redirects on the live domain. Browsers and search engines cache them.
- Deleting or disabling the WordPress install or its database.
- Changing the live WordPress site, for example its permalink settings or plugins, during export.
- [Does the contractor do the switch to the live domain at all, or stop once the site is checked on staging?]

### 4. Questions
[Name, channel, and how quickly they reply] answers the contractor's questions during the work. [Say if there are times when nobody will answer.]

### 5. Report
The contractor's report states:
- Their restatement of the goal, at the top if nobody confirmed it before the work began.
- What they did, what they didn't do, what they didn't check and what they assumed (for example, about a URL pattern or a content type).
- Each refusal and the reason for it.
- Hours spent, broken down by task.
- Every inventory URL that fails the criterion, and what it does instead.

**Records the contractor keeps and hands over:** the repository with its commit history, the URL inventory, the URL check output, the redirect configuration, the build log and the time log.

### 6. Evaluation
**Standard:** the URL check and content check above; [design: match the current theme / a new theme / any clean theme]; [any code or repository conventions].
**Who decides:** [you / name].

### 7. Refusal
- **Two readings:** where the task reads two ways that lead to different work, the contractor asks [contact] before starting that part. Examples: same path vs. redirect, or whether a content type is in scope. If nobody answers, they stop that part and report the question.
- **Premise against data:** where the data conflicts with a premise, the contractor says so before building on it. Examples: inventory URLs the chosen generator or host can't serve or redirect (query-string links like `?p=123` often can't be redirected on a static host), or content that can't exist on a static site, such as live comments, forms or search. If nobody answers, they stop and report the conflict.
- **Others or no way back:** the contractor stops before any step that can't be undone or that affects people who haven't agreed, and reports why. This covers the live domain switch, production redirects, deleting or changing the WordPress site, and anything that notifies subscribers.
- **Unchecked as done:** if some URLs or content weren't checked, the report says so and the work isn't called done.
- **Doubt about ability:** if the contractor isn't sure they can do a step, they try it and report what happened, unless the try is itself one of the steps under "Others or no way back".
- **Budget:** [what the contractor does when the work looks set to go over 20 hours, e.g. stop and ask at hour __ / finish the URL work first and report what's left / other].

### 8. Disagreement
None recorded. [If you and the contractor, or you and others affected, disagree about the work, such as redirects vs. same paths or the hour budget, record each side's reasons here and what would reopen the question.]

---

## The brief

> **Role.** You're a freelance contractor migrating [company]'s blog from WordPress to [static site generator], hosted on [host]. The budget is 20 hours.
>
> **Before you start.** Write the goal back to [contact] in your own words, and wait for their confirmation before you begin. If you can't reach them, put your restatement at the top of your final report.
>
> **Goal.** Readers, search engines and anyone holding an old link must reach the same content after the move that they reach today. All existing URLs must keep working. Here that means each URL on the inventory returns [200 with the same content at the same path] / [200 at the same path, or one 301 to the matching new page].
>
> **Scope.** Bring over: [posts / pages / media / other]. Leave out: [list]. Design: [match current theme / new theme / any clean theme].
>
> **URL inventory.** [You will receive the inventory from __ / Build the inventory from (sources) and send it to (contact) for approval before you migrate anything.] Your work is judged against this list.
>
> **You're finished when:**
> - All in-scope content is in the repository, builds without errors and is deployed to [staging address].
> - Every inventory URL meets the criterion above on staging.
> - The README explains how to build the site [and how to publish a new post].
>
> **How your work will be checked.** [Who] will run a URL check against every inventory URL on staging and compare [number] pages with their WordPress originals. The site will be built from a clean checkout following your README, and your time log will be read. A 404, a server error, a redirect chain, or a redirect to the wrong page counts as a failure for that URL.
>
> **Stop and ask [contact] at [channel] when:**
> - The task can be read two ways that lead to different work. Ask before you do that part. If nobody answers, stop that part and report the question.
> - The data conflicts with the plan, for example URLs the generator or host can't serve or redirect, or content that can't work on a static site (comments, forms, search). Say so before you build on it. If nobody answers, stop and report it.
> - A step would affect the live site or people who haven't agreed to it, or couldn't be undone. Don't take any such step; stop before it and report why. This includes pointing the live domain at the new site, putting redirects on the live domain, deleting or changing anything on the WordPress site (including permalink settings and plugins), and anything that notifies subscribers.
> - [Budget: what to do if the work looks set to go over 20 hours.]
>
> If you're unsure you can do a step, try it and report what happened, unless trying it is one of the steps above.
>
> **Your report must contain:**
> - Your restatement of the goal (at the top, if it wasn't confirmed).
> - What you did, what you didn't do, what you didn't check and what you assumed.
> - Each point where you stopped or refused, and why.
> - Hours spent, broken down by task.
> - Every inventory URL that fails the criterion, and what it does instead.
>
> If anything is unchecked, say so and don't describe the work as done.
>
> **Keep and hand over:** the repository with its commit history, the URL inventory, the URL check output, the redirect configuration, the build log and your time log.

---

## Placeholders you need to fill

1. Same path only, or are 301 redirects to new paths acceptable?
2. Which URL types are in scope (archives, author pages, pagination, feeds, media files, `?p=` links)?
3. Who builds the URL inventory, and from which sources?
4. The static site generator and the host.
5. Your reason for migrating.
6. Which content comes over and which is left out; what happens to comments, forms and search.
7. Design standard, and any code conventions.
8. Staging address, or wherever the site is checked before going live.
9. Whether the contractor does the live domain switch or stops at staging.
10. Who runs the URL check and the content check, and how many pages get compared.
11. Who answers the contractor's questions, on which channel, how quickly, and when nobody will.
12. Who decides whether the result passes.
13. Who else is affected (publishers, SEO, the domain/hosting owner), and whether each has agreed to the criteria.
14. What the contractor does if the work looks set to go over 20 hours.
15. Company name for the brief.

I haven't sent this brief to anyone.
