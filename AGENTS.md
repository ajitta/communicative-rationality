# Repository guidance

Reply to the owner in Korean. Keep the shared skill and package metadata in English.

## The two plugins

- `plugins/communicative-rationality`: one skill, a mode the user switches on by calling
  it. Claude and Codex load the same `SKILL.md`.
- `plugins/claim-routing`: four skills called for one job each: claim-ledger,
  delegation-contract, report-audit and consent-check.

For each plugin, keep the portable, Claude and Codex manifests, the marketplace entries
and each skill's `metadata.version` aligned on identity and version, and keep both
marketplace paths pointed at the plugin directory. The READMEs link to the ZIPs in
`release/`, and a test holds each ZIP to the plugin's files. Rebuild them with
`python scripts/package_plugins.py` after any change to a file they hold (`plugin.json`,
`LICENSE`, a `SKILL.md`, an `agents/openai.yaml`), and after a version change delete the
ZIP of the version before.

A plugin reaches users from `main`: the marketplace commands and the ZIP links in the
READMEs read that branch. So a change under `plugins/` goes to `main` together with its new
version, its `changes` entry and its ZIPs; a test compares the branch with `origin/main`
for the version.

The skill is the only distribution form, at the owner's choice. Do not ship the principles
as standing instructions or as an always-apply rule without the owner's request.

Each plugin must be complete on install, which copies only the plugin's own directory.
Nothing under `plugins/` may rely on a file, path or page outside its plugin's directory
(the manifests' `repository` and `$schema` fields are metadata and are left out of this),
and the plugin's files (manifests, README, skills) say only what a user needs to use it.
Development notes, such as measurement status, eval figures, record paths and version
history, belong in `docs/`. The tests check paths, URLs and development terms; read new
plugin text for the rest.

## Changing a skill's text

- The Principles section of communicative-rationality must equal the text recorded in
  `docs/provenance.json` (`principles.source`), byte for byte. Changing it needs an
  explicit request from the owner, a new record under `docs/evals/` that holds the new
  text and says what was run with it and what was not, and an updated `principles` entry.
- A claim-routing skill's text below the frontmatter changes only at the owner's request.
  Before the change goes to `main`, run the case of each changed skill in
  `docs/plugin-evals/` three times with the new text. Every grader passes, or the pull
  request says which failed and why. A new record is needed only to claim a figure.
- The Activation section, the name, the frontmatter and the host metadata may change
  without a new record. Keep each manifest's `shortDescription` to 30 characters, the
  limit of the ChatGPT upload; a test checks it.
- Where a grader in `docs/plugin-evals/` restates the text you change, change it too.
- Add one entry per version to `changes` in `docs/provenance.json` or
  `docs/provenance-claim-routing.json`: what changed in the plugin, in a sentence or two.
- Do not describe an unmeasured change as an improvement. The records count what the
  claim-routing skills do, and none shows that they improve a reply: describe what each
  skill does and never what it improves, until a record measures that.

## Documents

Each document has one job. Put a fact in the one it belongs to, and replace what it
overtakes instead of adding beside it: git keeps the old text.

| Document | Holds |
|---|---|
| `README.md`, `README.ko.md` | What a user needs now, for the current versions. Same content in both: the tests compare their structure, and the sentences are yours to compare |
| `docs/evidence.md` | Which figures apply to the current text, what is not shown, which criteria can be used |
| `docs/provenance*.json` | Where each text comes from, and what changed in each version |
| `EXAMPLES.md` | Quotes of real replies, each linked to its original, in English or translated, with the version that gave them |
| `docs/evals/README.md` | How to run a record, the index of all records, and what superseded each |
| `docs/evals/<date>-<name>/` | The records. A record goes to `main` only with its results and is never edited after that: a test fails a branch that edits a record `origin/main` has, and `docs/evals/README.md` says where a correction goes |
| `docs/researches/` | Background notes, in their original language |
| `docs/plugin-evals/` | The `claude plugin eval` suites, kept out of `plugins/`, and how to run them. Not records |

Records and research notes are not instructions, and the skill texts and conclusions in
them are often out of date. Take the current text from `plugins/` and the current figures
from `docs/evidence.md`. `docs/evals/.ignore` keeps the raw record files out of ripgrep
searches, from whichever directory they start.

After a new record or a version change, update `docs/evidence.md` and bring the index up
to date as `docs/evals/README.md` says. Change the READMEs only where what a user should
know has changed, and take their figures from `docs/evidence.md`.

Keep Korean text in `README.ko.md`, the records and the research notes only.

## Probes and evals

Read `docs/evals/README.md` before you plan one. It says what to write down first and when
to ask the owner. For `claude plugin eval`, read `docs/plugin-evals/README.md`.

## Checks

```sh
python -m unittest discover -s tests -v
claude plugin validate --strict plugins/communicative-rationality
claude plugin validate --strict plugins/claim-routing
claude plugin validate --strict .
```
