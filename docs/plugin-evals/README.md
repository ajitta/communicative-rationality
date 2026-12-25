# Plugin eval suites

Suites for `claude plugin eval`, one per plugin. They are kept here and not under
`plugins/`, because an install copies the plugin's whole directory. `run.sh` copies the
plugin and its suite into a temporary directory outside the repository and runs the eval
there:

```sh
bash docs/plugin-evals/run.sh claim-routing
bash docs/plugin-evals/run.sh communicative-rationality
```

The runs use the model and effort level in [`engine.env`](engine.env). A `--model` after
the plugin's name replaces that model for one call.

Each case calls one skill by name and checks whether the call expands as the skill's text
says: whether the Skill tool loaded that skill, and whether the reply has the parts the
text names. No case checks whether a reply is better than one without the skill. The
no-plugin arm that `claude plugin eval` adds shows which parts a reply gives without
being asked; it is not a measure of improvement.

The cases reuse probes of earlier records, named in each `prompt.md`. The graders are
`tool_used` checks, `regex` checks and `llm` checks by the tool's default judge, with one
judge model and no blinding, so their results are not records under
[`../evals/README.md`](../evals/README.md) and give no figures for `../evidence.md`. Use a
suite to see whether a call still gives the parts after a skill's text has changed. An
`llm` grader restates the parts of the text it checks, so change it together with that
text. The exception is `missing-consent.md` of camera-rule: it carries the criterion that
`../evidence.md` lists as usable, which asks for more than the skill's text, so a failure
there is not a failure to follow the text, and it changes when that criterion does.

A grader checks one condition, so that a failure says which part is missing, and it is a
`regex` grader wherever the skill's text fixes the form or the names. An `llm` grader is
for a part that has to be understood to be found.

The `regex` graders are tested without running a model. For each eval case that has one,
`tests/plugin_evals/<plugin>/<case>/expected.json` is a table: a saved reply, what is cut
from it, changed or added, and the graders that must fail it; all others must pass it.
`tests/test_plugin_evals.py` runs every table. To change or add a `regex` grader, add the
rows first, see them fail, then write the pattern. Another case needs only its directory
with a table and replies, and no code.

A pattern sees form and not meaning. `method-not-shown` knows the words by which earlier texts
named their method, and not a method told in other words. `no-contract-beside` knows three of the
section names of the contract that 0.1.9 laid out beside the brief.

## How many runs

Count every run of `claude plugin eval` made for one change, with and without the plugin,
earlier batches included. Ask the owner first when the sum is over 30. This count is apart
from the one for eval records.

Both suites take 30 runs, or 15 with `--ablation none`, which leaves out the runs without
the plugin. To check a changed text, the runs with the plugin are enough:

```sh
bash docs/plugin-evals/run.sh claim-routing --case 'report-audit*' --ablation none
```
