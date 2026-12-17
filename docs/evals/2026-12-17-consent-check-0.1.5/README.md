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
