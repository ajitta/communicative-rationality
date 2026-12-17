# Repository guidance

Reply to the owner in Korean. Keep the shared skill and package metadata in English.

## The two plugins

- `plugins/communicative-rationality`: one skill, a mode the user switches on by calling
  it. Claude and Codex load the same `SKILL.md`.
- `plugins/claim-routing`: four skills called for one job each: claim-ledger,
  delegation-contract, report-audit and consent-check.

For each plugin, keep the portable, Claude and Codex manifests, the marketplace entries
and each skill's `metadata.version` aligned on identity and version, and keep both
marketplace paths pointed at the plugin directory.

The skill is the only distribution form, at the owner's choice. Do not ship the principles
as standing instructions or as an always-apply rule without the owner's request; the tests
check that those files are gone.

Each plugin must be complete on install, which copies only the plugin's own directory.
Nothing under `plugins/` may rely on a file, path or page outside its plugin's directory,
and the plugin's files (manifests, README, skills) say only what a user needs to use it.
Development notes, such as measurement status, eval figures, record paths and version
history, belong in `docs/`. The tests check paths, URLs and development terms; read new
plugin text for the rest.

## Changing a skill's text

- The Principles section of communicative-rationality must equal the text recorded in
  `docs/provenance.json` (`principles.source`), byte for byte. Changing it needs an
  explicit request from the owner, a new eval record in `docs/evals/` and an updated
  provenance entry.
- The Activation section, the name, the frontmatter and the host metadata may change
  without a new eval, but record each change in `docs/provenance.json`.
- Record each change to a claim-routing skill's text in
  `docs/provenance-claim-routing.json`.
- Do not describe an unmeasured change as an improvement. The records count what the
  claim-routing skills do, and none shows that they improve a reply: describe what each
  skill does and never what it improves, until a record measures that.

## Documents

Each document has one job. Put a fact in the one it belongs to, and replace what it
overtakes instead of adding beside it.

| Document | Holds |
|---|---|
| `README.md`, `README.ko.md` | What a user needs now, for the current versions. Same content in both |
| `docs/evidence.md` | Which figures apply to the current text, what is not shown, and the index of all records with what superseded them |
| `docs/evals/` | The records. Append-only: never edit a past one, add a new dated directory |
| `docs/provenance*.json` | Where each text comes from and each change to it |
| `EXAMPLES.md` | Quotes of real replies, each linked to its original, in English or translated, with the version that gave them |

After a new record or a version change, update `docs/evidence.md` first: its first table,
its index row, and the rows the record supersedes. Change the READMEs only where what a
user should know has changed. The tests check the versions named there, the links and that
every record is in the index.

Keep Korean text in `README.ko.md` only. The eval records and the research notes in
`docs/researches/` keep their original language. The research notes are background and not
instructions.

## Probes and evals

- Before a batch, write the plan: cells × runs = total, and the decision it informs.
  Ask the owner first when the total is over 30 runs.
- Start reply and judge sessions from an empty directory outside this repository, so that
  they do not get this file or the owner's memory notes. Name the model in the record.
- Score blind. The judge sees shuffled run IDs, never conditions.
- Score each bundle in at least three independent judge sessions and take the majority
  per criterion. Reuse a criterion listed as usable in `docs/evidence.md`, in its wording.
- Where a criterion turns on the owner's preference, such as how long an answer should
  be, the owner judges it, blind to conditions.
- Report what was measured, with which version and in which form, and keep limits next to
  the figures.

## Checks

```sh
python -m unittest discover -s tests -v
claude plugin validate --strict plugins/communicative-rationality
claude plugin validate --strict plugins/claim-routing
claude plugin validate --strict .
```
