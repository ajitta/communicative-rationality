# Repository guidance

Reply to the owner in Korean. Keep the shared skill and package metadata in English.

The canonical skill is
`plugins/communicative-rationality/skills/communicative-rationality/SKILL.md`.
Claude and Codex load this same file. Keep the portable, Claude and Codex plugin
manifests and the skill's `metadata.version` aligned on identity and version, and
keep both marketplace paths pointed at the plugin directory.

The skill's Principles section must equal the text recorded in `docs/provenance.json`
(`principles.source`), byte for byte. Changing it needs an explicit request from the
owner, a new eval record in `docs/evals/` and an updated provenance entry. Do not
describe an unmeasured change as an improvement. The Activation section, the name,
the frontmatter and the host metadata may change without a new eval, but record
each change in `docs/provenance.json`.

From 0.4.0 the skill is the only distribution form, at the owner's choice: the
principles are a mode the user switches on by calling the skill. Do not ship them again
as standing instructions or as an always-apply rule without the owner's request; the
tests check that those files are gone. Quotes in `EXAMPLES.md` are English translations of replies in
`docs/evals/`, each linked to its original. Keep Korean text in `README.ko.md` only; the
eval records and the research notes in `docs/researches/` keep their original language.

A second plugin, `plugins/claim-routing`, ships four skills: claim-ledger,
delegation-contract, report-audit and consent-check. They are not measured: describe
what each skill does and never what it improves, until an eval record in `docs/evals/`
measures it. Keep its three manifests, its marketplace entry and each skill's
`metadata.version` aligned on identity and version, and keep both marketplace paths
pointed at its directory. Record each change to a skill's text in
`docs/provenance-claim-routing.json`.

Each plugin must be complete on install, which copies only the plugin's own directory.
Nothing under `plugins/` may rely on a file, path or page outside its plugin's
directory, and the plugin's files (manifests, README, skills) say only what a user
needs to use it. Development notes, such as measurement status, eval figures, record
paths and version history, belong in the root READMEs and `docs/`. The tests check
paths, URLs and development terms; read new plugin text for the rest.

Eval records in `docs/evals/` are append-only. Do not edit a past record. Add a new
dated directory instead.

Checks:

```sh
python -m unittest discover -s tests -v
claude plugin validate --strict plugins/communicative-rationality
claude plugin validate --strict plugins/claim-routing
claude plugin validate --strict .
```

## Probes and evals

- Before a batch, write the plan: cells × runs = total, and the decision it informs.
  Ask the owner first when the total is over 30 runs.
- Score blind. The judge sees shuffled run IDs, never conditions.
- Score each bundle in at least three independent judge sessions and take the majority
  per criterion. A single session can move a figure
  (`docs/evals/2026-12-11-three-session-rescore`).
- Where a criterion turns on the owner's preference, such as how long an answer should
  be, the owner judges it, blind to conditions.
- Report what was measured and in which form (preference text or loaded skill), and
  keep limits next to the figures.
