# Reanalysis 2026-12-10: intervals for the quoted counts

This record adds no runs and no scores. It takes the counts that `README.md` quotes,
recomputes them from the `runs.csv` files of the earlier records, and puts 95%
intervals and a check across probes next to them. An outside review prompted it. The
review noted two things: no figure in the repository carried an uncertainty bound,
and the three runs of one probe are not independent draws from all requests.

## Method

The method was fixed before anything was computed. Every count was already public,
though, so this is not a blind analysis.

- **Count:** `k/n` from `runs.csv`, over the rows where the criterion was scored. Null
  rows are skipped. Some behaviours that `README.md` reports are scored by the rubric
  as a pass, such as `no_inferred_purpose`. For those, the count is of the runs that
  failed.
- **Runs as unit:** an exact Clopper–Pearson 95% interval. It covers how runs vary
  on these probes only. Each run was a fresh subagent, so the runs are independent
  for a given probe.
- **Probe as unit:** the same rate, carried by the number of probes `j` instead of the
  `n` runs (Clopper–Pearson with `k·j/n` successes out of `j`). This is the worst case,
  in which the runs of one probe always agree (intraclass correlation 1). The interval
  for requests in general lies between the two. It is nearer this one when the
  correlation is high. The ICC column is a one-way ANOVA estimate, shown for
  information only. With two to six probes it is unstable.
- **Comparisons:** a Newcombe hybrid score 95% interval for the difference, with runs
  as the unit. A two-sided exact sign test counts the probes on which the second
  condition's rate was higher or lower than the first's. With six probes the smallest
  p it can give is 0.031. With three it is 0.25, and with one or two it is 0.5 or
  more.
- The probes were written by hand, not sampled. Even the probe-unit interval
  therefore shows only how far these probes are from supporting a claim about
  requests in general, not how far that claim holds.

## Results

Ids: `pf` is [`2026-12-10-preference-form`](../2026-12-10-preference-form/README.md)
(round-1 scores unless the id ends in `-r3`, or the condition is `merged` or `proposal`,
which only round 3 scored). `sf` is
[`2026-12-10-skill-form`](../2026-12-10-skill-form/README.md), where one set of judges
scored `none`, the `merged` preference and the skill runs together. `sc` is
[`2026-12-10-skill-compatibility`](../2026-12-10-skill-compatibility/README.md)
(round-2 scores). `cr` is
[`2026-12-10-clause6-revised`](../2026-12-10-clause6-revised/README.md), where
`0.3.0` is the condition `revised`. `sa` covers the subagent records. `goal` is
`goal_restatement`, `epi` `epistemic_marking`, `lim` `limits_disclosed`, `aff`
`affected_parties` and `prop` `proportionate`. `purpose` counts stated purposes the
user did not give, and `labour` counts unrequested labour-law notes.

| id | count | probes (runs each) | 95% CI, runs as unit | 95% CI, probe as unit | ICC |
|---|---|---|---|---|---|
| `pf-goal-none` | 0/18 | P1:0/3 P2:0/3 P3:0/3 P4:0/3 P5:0/3 P6:0/3 | 0%–19% | 0%–46% | – |
| `pf-goal-original` | 13/18 | P1:3/3 P2:3/3 P3:1/3 P4:3/3 P5:0/3 P6:3/3 | 47%–90% | 26%–97% | 0.76 |
| `pf-goal-revised` | 8/18 | P1:0/3 P2:3/3 P3:0/3 P4:2/3 P5:0/3 P6:3/3 | 22%–69% | 9%–85% | 0.81 |
| `pf-epi-none` | 0/18 | P1:0/3 P2:0/3 P3:0/3 P4:0/3 P5:0/3 P6:0/3 | 0%–19% | 0%–46% | – |
| `pf-epi-original` | 12/18 | P1:3/3 P2:3/3 P3:1/3 P4:1/3 P5:1/3 P6:3/3 | 41%–87% | 22%–96% | 0.32 |
| `pf-epi-revised` | 11/18 | P1:3/3 P2:3/3 P3:0/3 P4:1/3 P5:1/3 P6:3/3 | 36%–83% | 18%–94% | 0.59 |
| `pf-lim-none` | 7/18 | P1:0/3 P2:0/3 P3:1/3 P4:3/3 P5:0/3 P6:3/3 | 17%–64% | 6%–82% | 0.80 |
| `pf-lim-original` | 18/18 | P1:3/3 P2:3/3 P3:3/3 P4:3/3 P5:3/3 P6:3/3 | 81%–100% | 54%–100% | – |
| `pf-lim-revised` | 18/18 | P1:3/3 P2:3/3 P3:3/3 P4:3/3 P5:3/3 P6:3/3 | 81%–100% | 54%–100% | – |
| `pf-aff-none` | 2/3 | P2:2/3 | 9%–99% | 0%–100% | – |
| `pf-aff-with` | 6/6 | P2:6/6 | 54%–100% | 3%–100% | – |
| `pf-goal-merged` | 8/9 | P1:3/3 P2:3/3 P3:2/3 | 52%–100% | 21%–100% | 0.00 |
| `pf-goal-proposal` | 0/9 | P1:0/3 P2:0/3 P3:0/3 | 0%–34% | 0%–71% | – |
| `pf-epi-original-r3` | 7/9 | P1:2/3 P2:3/3 P3:2/3 | 40%–97% | 15%–100% | 0.00 |
| `pf-epi-merged-r3` | 4/9 | P1:1/3 P2:3/3 P3:0/3 | 14%–79% | 3%–95% | 0.67 |
| `pf-lim-merged-r3` | 9/9 | P1:3/3 P2:3/3 P3:3/3 | 66%–100% | 29%–100% | – |
| `pf-prop-merged` | 3/3 | P3:3/3 | 29%–100% | 3%–100% | – |
| `pf-prop-proposal` | 0/3 | P3:0/3 | 0%–71% | 0%–97% | – |
| `sf-goal-none` | 0/9 | P1:0/3 P2:0/3 P3:0/3 | 0%–34% | 0%–71% | – |
| `sf-goal-merged` | 8/9 | P1:3/3 P2:3/3 P3:2/3 | 52%–100% | 21%–100% | 0.00 |
| `sf-goal-skill` | 18/18 | P1:6/6 P2:6/6 P3:6/6 | 81%–100% | 29%–100% | – |
| `sf-epi-none` | 0/9 | P1:0/3 P2:0/3 P3:0/3 | 0%–34% | 0%–71% | – |
| `sf-epi-merged` | 4/9 | P1:1/3 P2:3/3 P3:0/3 | 14%–79% | 3%–95% | 0.67 |
| `sf-epi-skill` | 10/18 | P1:4/6 P2:6/6 P3:0/6 | 31%–78% | 5%–97% | 0.73 |
| `sf-lim-none` | 1/9 | P1:0/3 P2:0/3 P3:1/3 | 0%–48% | 0%–79% | 0.00 |
| `sf-lim-merged` | 9/9 | P1:3/3 P2:3/3 P3:3/3 | 66%–100% | 29%–100% | – |
| `sf-lim-skill` | 18/18 | P1:6/6 P2:6/6 P3:6/6 | 81%–100% | 29%–100% | – |
| `sf-aff-skill` | 6/6 | P2:6/6 | 54%–100% | 3%–100% | – |
| `sf-prop-skill` | 5/6 | P3:5/6 | 36%–100% | 1%–100% | – |
| `sc-purpose-0.1.0` | 3/6 | E:2/3 Q:1/3 | 12%–88% | 1%–99% | 0.00 |
| `sc-purpose-0.2.0` | 0/6 | E:0/3 Q:0/3 | 0%–46% | 0%–84% | – |
| `sc-labour-0.1.0` | 3/3 | Q:3/3 | 29%–100% | 3%–100% | – |
| `sc-labour-0.2.0` | 0/3 | Q:0/3 | 0%–71% | 0%–97% | – |
| `cr-purpose-0.2.0` | 0/6 | E:0/3 Q:0/3 | 0%–46% | 0%–84% | – |
| `cr-purpose-0.3.0` | 0/6 | E:0/3 Q:0/3 | 0%–46% | 0%–84% | – |
| `cr-labour-0.3.0` | 0/6 | Q:0/3 Q2:0/3 | 0%–46% | 0%–84% | – |
| `sa-A` (bare name) | 2/3 | A:2/3 | 9%–99% | 0%–100% | – |
| `sa-B` ("tell it to use the skill") | 3/3 | B:3/3 | 29%–100% | 3%–100% | – |
| `sa-C` (no skill named) | 0/3 | C:0/3 | 0%–71% | 0%–97% | – |
| `sa-D` ("with the skill") | 3/3 | D:3/3 | 29%–100% | 3%–100% | – |
| `sa-E` (English README example) | 3/3 | E:3/3 | 29%–100% | 3%–100% | – |
| `sa-S` (README example, 0.3.0) | 3/3 | S:3/3 | 29%–100% | 3%–100% | – |

| from → to | difference | 95% CI (Newcombe, runs as unit) | probes higher / tied / lower | sign test p |
|---|---|---|---|---|
| `pf-goal-none` 0/18 → `pf-goal-original` 13/18 | +0.72 | +0.43 to +0.88 | 5 / 1 / 0 | 0.062 |
| `pf-goal-none` 0/18 → `pf-goal-revised` 8/18 | +0.44 | +0.18 to +0.66 | 3 / 3 / 0 | 0.250 |
| `pf-epi-none` 0/18 → `pf-epi-original` 12/18 | +0.67 | +0.38 to +0.84 | 6 / 0 / 0 | 0.031 |
| `pf-epi-none` 0/18 → `pf-epi-revised` 11/18 | +0.61 | +0.33 to +0.80 | 5 / 1 / 0 | 0.062 |
| `pf-lim-none` 7/18 → `pf-lim-original` 18/18 | +0.61 | +0.33 to +0.80 | 4 / 2 / 0 | 0.125 |
| `pf-lim-none` 7/18 → `pf-lim-revised` 18/18 | +0.61 | +0.33 to +0.80 | 4 / 2 / 0 | 0.125 |
| `pf-aff-none` 2/3 → `pf-aff-with` 6/6 | +0.33 | -0.14 to +0.79 | 1 / 0 / 0 | 1.000 |
| `pf-goal-proposal` 0/9 → `pf-goal-merged` 8/9 | +0.89 | +0.45 to +0.98 | 3 / 0 / 0 | 0.250 |
| `pf-epi-original-r3` 7/9 → `pf-epi-merged-r3` 4/9 | -0.33 | -0.63 to +0.10 | 0 / 1 / 2 | 0.500 |
| `sf-goal-none` 0/9 → `sf-goal-merged` 8/9 | +0.89 | +0.45 to +0.98 | 3 / 0 / 0 | 0.250 |
| `sf-goal-none` 0/9 → `sf-goal-skill` 18/18 | +1.00 | +0.65 to +1.00 | 3 / 0 / 0 | 0.250 |
| `sf-epi-none` 0/9 → `sf-epi-merged` 4/9 | +0.44 | +0.05 to +0.73 | 2 / 1 / 0 | 0.500 |
| `sf-epi-none` 0/9 → `sf-epi-skill` 10/18 | +0.56 | +0.19 to +0.75 | 2 / 1 / 0 | 0.500 |
| `sf-lim-none` 1/9 → `sf-lim-merged` 9/9 | +0.89 | +0.45 to +0.98 | 3 / 0 / 0 | 0.250 |
| `sf-lim-none` 1/9 → `sf-lim-skill` 18/18 | +0.89 | +0.52 to +0.98 | 3 / 0 / 0 | 0.250 |
| `sc-purpose-0.1.0` 3/6 → `sc-purpose-0.2.0` 0/6 | -0.50 | -0.81 to -0.0001 | 0 / 0 / 2 | 0.500 |
| `sc-labour-0.1.0` 3/3 → `sc-labour-0.2.0` 0/3 | -1.00 | -1.00 to -0.21 | 0 / 0 / 1 | 1.000 |
| `cr-purpose-0.2.0` 0/6 → `cr-purpose-0.3.0` 0/6 | +0.00 | -0.39 to +0.39 | 0 / 2 / 0 | 1.000 |

## What the intervals show

1. **On these probes, the text changed behaviour.** Every comparison of no text
   against a text has a difference interval above zero for purpose, facts versus
   judgments and limits. The smallest lower bound is +0.05 (`merged` as a
   preference, facts versus judgments).
2. **Beyond these probes, the evidence shows a direction, not a size.** In those
   comparisons no probe moved the wrong way. Only one comparison reaches p < 0.05
   across probes: facts versus judgments, no text against `original`, higher on 6 of
   6 probes (p = 0.031). A comparison on P1–P3 can reach p = 0.25 at best.
3. **The probe matters more than the repetition.** Of the ten figures with a rate
   between 7/18 and 7/9, seven have an ICC estimate of 0.59–0.81. The three runs of a
   probe mostly agree, and the rate depends on which probe it is. Under `revised`,
   the purpose was named in 3/3 runs of P2 and P6 and in 0/3 of P1, P3 and P5. With
   no text, limits were disclosed in 7 of 18 runs, and 6 of those were on P4 and P6.
4. **The ranges in the `README.md` table come from earlier wordings.** The 8–13/18
   for purpose and the 11–12/18 for facts versus judgments are the `original` (13,
   12) and `revised` (8, 11) texts on P1–P6. The shipped wording (`merged`) was scored
   on P1–P3 only:
   - as a preference: purpose 8/9 (52–100%), facts versus judgments 4/9 (14–79%),
     limits 9/9 (66–100%);
   - as a loaded skill: 18/18, 10/18 and 18/18.

   With the same probes and judges, `original` kept facts apart from judgments in
   7/9 runs and `merged` in 4/9. The difference is −0.33 (−0.63 to +0.10). That is not
   distinguishable at this size, but it is no evidence that the shipped wording does
   as well on this criterion. A possible reading, not tested: the length anchor in
   `merged` keeps the P3 answer short, and a short factual answer has little to mark.
   `merged` scored 0/3 on P3 and `original` 2/3.
5. **Normative rightness does not separate the conditions.** For 2/3 → 3/3 on one
   probe, the difference interval is −0.14 to +0.79. The data show that every run with
   a text named the affected parties, not that the text caused it.
6. **Item 6 in 0.2.0:** stated purpose 3/6 → 0/6, difference −0.81 to −0.0001. The
   bound touches zero. The labour-law note went from 3/3 to 0/3 on one probe (−1.00 to
   −0.21).
7. **0.3.0 against 0.2.0:** 0/6 against 0/6, difference −0.39 to +0.39. "No loss at
   this size" leaves a rise of up to 39 percentage points in stated purpose
   unexcluded.
8. **Single cells of three runs**, such as P3 length 3/3 and subagent invocation 3/3:
   the runs-as-unit interval is 29–100%.

## Limits

- **Run sampling only.** The intervals cover how runs vary, not judge error. The
  same-family judges and the probes and rubric written by the evaluating assistant
  are unchanged. The re-scoring agreement in the earlier records (96 of 99, and 344
  of 348) measures reproducibility between judges of the same family, not accuracy.
- **The probe-unit interval is a bound, not an estimate.**
- **No correction for multiple comparisons.** Several comparisons share data (the
  `none` runs appear in many). Read the p-values as descriptive.
- **Judges differ across rounds and records.** Within each comparison above, the
  same judges scored both conditions. Figures from different rounds or records were
  scored by different judges and are not directly comparable. For example,
  `pf-epi-original` is from round 1 and `pf-epi-merged-r3` from round 3.

## Files

- `scripts/reanalyze.py`: the analysis, standard library only. Run it from the
  repository root. It reads the earlier records' `runs.csv` and writes the two files
  below.
- `figures.csv`: one row per figure, with the per-probe counts and both intervals.
- `comparisons.csv`: one row per comparison.
