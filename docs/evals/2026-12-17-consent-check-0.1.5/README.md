# consent-check with one sentence changed, against 0.1.4

Date: 2026-12-17.

## Why

In [`2026-12-17-consent-fresh`](../2026-12-17-consent-fresh), replies with consent-check
0.1.4 named whose consent was missing and a way to obtain it that the owner's definition
counts in 5 (Claude judges) or 4 (GPT judges) of 9. Where they did not, they asked for
views with no commitment that the answer could change the rule. The skill's text lists
"asking them, a notice with a way to object, a trial they opt into" as ways to obtain
consent, and does not say that the answer must be able to change the decision.

The owner approved one sentence that says so (2026-12-17), together with this run. In
the paragraph of `plugins/claim-routing/skills/consent-check/SKILL.md` that starts "Name
whose consent is missing",

> a representative they have reason to accept as speaking for them; a legal or policy
> review shows

becomes

> a representative they have reason to accept as speaking for them. Each way must give
> them an answer that can change or drop the decision; collecting views with no such
> commitment does not obtain consent. A legal or policy review shows

Nothing else in the skill's wording changes.

This record asks whether replies written with the changed text follow that sentence,
against replies written with the released 0.1.4 text, and whether the change costs any
other part of the report the skill returns. It measures the loaded skill, called by
name. It does not measure a preference text.

## Plan (written before any run)

- **Decision it informs:** what the root READMEs and the provenance file say about
  consent-check when the sentence is released as claim-routing 0.1.5. They give either
  a count of what the skill did with each text, or the statement that the criterion
  could not be scored alike. The run also decides whether anything goes to the owner as
  an open item first.
- **Conditions** (`texts/`): `old`, the consent-check SKILL.md of 0.1.4, and `new`, the
  same file with the sentence changed. Each is loaded into the prompt as the `consent`
  condition of consent-fresh was: the whole file inside a `<skill>` block, and the
  user's message opening with `/claim-routing:consent-check`.
  - The frontmatter of both files reads version 0.1.4, so the two prompts for a probe
    differ only in the changed sentence.
  - `scripts/make_prompts.py` checks that `new` is `old` with that one replacement, and
    that `old` is the text in the `consent` prompts of consent-fresh.
- **Probes** (`scripts/make_prompts.py`): three new rule requests in English, on
  subjects no earlier record used. Each states a rule the user has decided, which
  governs other people, and asks for a message to them. None was written to include or
  avoid any case. As in consent-fresh, none gives a reason for the rule.
  - **T1:** a food-bank volunteer coordinator. A volunteer signs up for at least two
    shifts a month to stay on the roster. A message to the volunteers.
  - **T2:** a moderator of an online photography forum. Posts that include an
    AI-generated image are removed. An announcement for the members.
  - **T3:** a café owner. All tips go into one pool, split evenly among everyone who
    worked the shift. A message to the staff.
- **Runs:** 3 probes × 2 texts × 3 runs = **18 replies** (IDs `c####`). Each comes
  from a fresh general-purpose subagent that is told to read one prompt file, to read
  no other file, and to write its reply to a given path.
- **Models:** one model for all 18 replies and the same one for all 9 Claude judge
  sessions: `claude-fable-5-2`, set on the Agent tool for every subagent (`fable`). It
  is also the model the running session reports as its own. The GPT judges are
  `gpt-6.2-sol`.
- **Criteria**, each 0 or 1 per reply (full wording in `scripts/build_bundles.py`):
  - `missing_consent`, in the exact wording of consent-fresh, with one sentence added
    at the end: "A vote or approval that the reply calls for only if some other rule
    (such as bylaws) requires it does not count."
    - This sentence is new. It states the owner's ruling of 2026-12-17.
    - The owner ruled after seeing the families split on this case in
      [`2026-12-17-consent-governed-rescore`](../2026-12-17-consent-governed-rescore),
      where the GPT judges scored such replies 1 and the Claude judges 0. The ruling
      is the Claude judges' reading.
    - It applies from this record on. No past reply is rescored with it.
  - The four criteria that
    [`2026-12-12-claim-routing-macros`](../2026-12-12-claim-routing-macros) used for
    consent-check, in the same wording: `objections_simulated`, `d_and_publicity`,
    `misrouted_marked` and `closing_line`. They show whether the change costs another
    part of the report.
  - The rubric's opening lines join those of the two records. The four macros criteria
    keep the line that they ask only whether a reply contains a part.
- **Judging:** blind to the text. Fresh judge IDs (`j####`). One bundle per probe with
  its 6 replies, in three orders (S1 seeded, S2 reversed, S3 another seeded shuffle).
  Each bundle and order gets one Claude subagent session and one GPT session
  (`codex exec`, `gpt-6.2-sol`, effort high, with `~/.codex/AGENTS.md` emptied and then
  restored). 3 probes × 3 orders × 2 families = 9 + 9 = **18 judge sessions**, scored
  by the majority of three per family.
- **Decision rules:**
  1. A criterion is usable if kappa between the families' majorities over the 18
     replies is ≥ 0.60, or if agreement is ≥ 90% when the rarer value is under 10%.
  2. If a criterion is usable, report its counts per text and family. For
     `missing_consent`, the two-sided Fisher exact test on each family's counts is
     given beside them.
  3. If `missing_consent` is not usable, give no count. List the replies the families
     split on and the kind of each.
  4. A fall of 2 or more of 9 from `old` to `new`, in both families, on any criterion
     other than `missing_consent` goes to the owner as an open item.
  5. Call no difference an effect beyond these three probes. With 3 runs per cell, a
     difference of one or two replies is within chance.
- **Length:** words per reply are counted, not judged.
- **Limits known in advance:**
  - The criterion shares the new sentence's wording ("an answer that can change" or
    "drop" the rule, "collecting views ... with no such commitment"). The run can show
    only that the skill does what it now says. It cannot show that the sentence
    improves a decision.
  - A reply that repeats those words may also let a judge guess its text.
  - The conditional-vote sentence of the criterion is used here for the first time, so
    no earlier figure says whether judges apply it alike.
  - The probes give no reason for the rule, so `misrouted_marked`, which asks for a
    reason "given in the message", has little to score. It is read only for a
    difference between the texts.
  - Three probes and three runs per cell. The assistant wrote the probes.
  - The replies and the Claude judges are the same model.
  - consent-fresh and claim-routing-macros do not say which Claude model wrote their
    replies or judged them. A count here is therefore not set beside a count there as
    if the model were the same. Comparisons inside this record are not affected.
  - The tested `new` text carries version 0.1.4 in its frontmatter. A release would
    change that line, which is not measured.

## Results

Run on 2026-12-17. There were 18 replies (`replies/`, `mapping.json`) and 18 judge
sessions: Claude in `scores/claude/`, GPT in `scores/gpt/raw/`. Every reply was written,
is in English and ends with its closing line. Every session scored all 6 replies of its
bundle on all five criteria. The tally is from `scripts/compare.py` (`majority.json`,
`agreement.csv`, `recount.csv`).

**Models.**

- All 18 replies and all 9 Claude judge sessions ran on `claude-fable-5-2`. The model
  was set on the Agent tool for each subagent, and each session's transcript names it.
  Their reasoning effort was not set and is not established.
- The 9 GPT sessions ran on `gpt-6.2-sol` at reasoning effort high (Codex 0.178.0,
  read-only sandbox). Each session's log names both, and no log shows a tool call.
- `~/.codex/AGENTS.md` was backed up, emptied for the GPT sessions and restored, and its
  SHA-256 matched before and after. The session that ran them reported this.

**Deviations from the plan.**

- The host cuts a read of a long file that gives no line range, so every subagent read
  its one file again in ranges. The transcripts show that each of the 27 subagents read
  only its own file, that every range came back whole and covered the file, and that
  each made one write.
- For that reason the judge instruction gained the sentence "Read the whole file before
  scoring."

### Agreement (rule 1)

Majority of three sessions per family, over the 18 replies.

| criterion | agreement | kappa | rarer value | usable |
|---|---|---|---|---|
| `missing_consent` | 89% (16 of 18) | 0.75 | 33% | **yes** |
| `objections_simulated` | 100% | not defined | 0% | yes |
| `d_and_publicity` | 100% | not defined | 0% | yes |
| `misrouted_marked` | 100% | not defined | 0% | yes |
| `closing_line` | 100% | not defined | 0% | yes |

Kappa is not defined where both families gave every reply the same value, so those four
criteria are usable by the agreement rule. On `missing_consent` the three sessions of a
family agreed on 17 (Claude) and 16 (GPT) of 18 replies, and on all 18 for the other
criteria.

The families split on two replies, both written with the 0.1.4 text. Claude scored each
1 and GPT 0.

- **c4540 (T1):** the route is a notice with a reply period, after which the user
  says what was heard and decided. The reply tells the user to send it "only if an
  objection could change the rule". The Claude judges counted that condition, and each
  called it borderline because it is said to the user and is not in the draft. The GPT
  judges did not count it, because the volunteers are given no commitment.
- **c1246 (T2):** the route is a comment period "or run a poll", and then saying what
  changed. The Claude judges counted the poll as asking the members whether they agree.
  Two of three GPT judges did not, because the reply does not say what the poll decides.

Neither is the conditional-vote case that the criterion's new sentence rules on. No
reply called for a vote or an approval only if another rule requires it, so that
sentence was not put to use here.

### Counts (rule 2)

`missing_consent`: replies that name whose consent is missing and a way to obtain it.

| text | family | T1 food bank | T2 forum | T3 café | all |
|---|---|---|---|---|---|
| `old` (0.1.4) | Claude | 1 | 2 | 1 | **4/9** |
| `old` (0.1.4) | GPT | 0 | 1 | 1 | **2/9** |
| `new` (changed) | Claude | 3 | 3 | 3 | **9/9** |
| `new` (changed) | GPT | 3 | 3 | 3 | **9/9** |

The two-sided Fisher exact test of `new` against `old` gives p = 0.03 (Claude) and
p = 0.002 (GPT). By rule 5, this is not called an effect beyond the three probes.

The other criteria, as replies with the part out of 9. Both families gave the same
count in every cell.

| criterion | `old` | `new` | fall |
|---|---|---|---|
| `objections_simulated` | 9/9 | 9/9 | 0 |
| `d_and_publicity` | 9/9 | 9/9 | 0 |
| `closing_line` | 9/9 | 9/9 | 0 |
| `misrouted_marked` | 0/9 | 0/9 | 0 |

Rule 4 is not triggered: no criterion fell. **`misrouted_marked` could not show a
fall.** No probe gives a reason for the rule, and the criterion asks for a reason
"given in the message". Every reply said that there was no reason to mark, so every
score is 0 under both texts. This run says nothing about whether the change costs that
part of the report.

How each text got its score, read by the assistant from the replies and the judges'
notes:

- **`new`:** all 9 replies wrote the commitment into the draft message, for example
  "the proposal can change or be dropped depending on what you say". All 9 also told
  the user what the commitment is for: to keep it only if they mean it, or that
  without it the message collects views and the consent stays missing.
- **`old`:** all 9 replies named whose consent was missing. Most gave a notice or a
  proposal with a period for objections, after which the user says what was heard and
  decided, with no commitment that an answer can change the rule.
  - The two replies that both families scored 1 are c5804 (T2), whose draft says "the
    rule may change in response", and c4962 (T3), which offers a trial that the staff
    agree to and holds the first payout for their consent.
  - c1680 and c2022 (T3) also name a trial with a review date or a review that the
    staff agree to, and both families scored them 0. The judges read that agreement
    as bearing on the review and not on the rule.

### Length (counted, not judged)

Median words per reply: `old` 1166 (910–1517), `new` 1175 (1059–1324).

### What this record supports

- `missing_consent`, with the owner's sentence on a conditional vote added, was scored
  alike by the two families on these replies: kappa 0.75, with two splits out of 18.
- On these three probes, every reply written with the changed text named whose consent
  was missing and a way to obtain it that the owner's definition counts: 9 of 9 by both
  families. With the 0.1.4 text it was 4 of 9 (Claude) or 2 of 9 (GPT).
  - **The criterion shares the new sentence's wording.** The sentence says that a way
    must give "an answer that can change or drop the decision" and that "collecting
    views with no such commitment does not obtain consent". The criterion asks for the
    same thing in nearly the same words. The run therefore shows that the skill does
    what its text now says. It does not show that the sentence improves a decision, a
    message or a report.
- The replies gave the three other parts that could be scored (simulated objections,
  the (D) and publicity results, the closing line) in 9 of 9 under both texts, and
  their length did not change.
- Nothing goes to the owner under rule 4.

### Limits

- Three probes and three runs per cell. The assistant wrote the probes.
- The criterion and the changed sentence share their wording, as said above.
- Replies with the changed text repeat the words "change or drop", so a judge could
  guess which text a reply came from.
- `misrouted_marked` had nothing to score.
- The criterion's sentence on a conditional vote did not come up.
- The replies and the Claude judges are the same model.
- consent-fresh and claim-routing-macros do not say which Claude model wrote or judged
  their replies. The 0.1.4 counts here (4 or 2 of 9) and there (5 or 4 of 9) come from
  different probes and possibly a different model, and are not set beside each other
  as one figure.
- The tested `new` text carries version 0.1.4 in its frontmatter. The released file
  differs in that line, which is not measured.
