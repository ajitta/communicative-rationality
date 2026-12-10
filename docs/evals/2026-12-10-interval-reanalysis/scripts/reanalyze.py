"""Interval reanalysis of the counts quoted in README.md, from the earlier runs.csv files.

No new runs and no rescoring. Run from the repository root:

    python docs/evals/2026-12-10-interval-reanalysis/scripts/reanalyze.py

Writes figures.csv and comparisons.csv next to scripts/ and prints both as Markdown.
Standard library only.
"""
import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
EVALS = HERE.parent
ALPHA = 0.05


# ---------------------------------------------------------------- statistics

def _betacf(a, b, x):
    """Continued fraction for the regularized incomplete beta (Numerical Recipes)."""
    tiny = 1e-300
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    d = 1.0 / (d if abs(d) > tiny else tiny)
    h = d
    for m in range(1, 500):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        d = 1.0 / (d if abs(d) > tiny else tiny)
        c = 1.0 + aa / c
        c = c if abs(c) > tiny else tiny
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        d = 1.0 / (d if abs(d) > tiny else tiny)
        c = 1.0 + aa / c
        c = c if abs(c) > tiny else tiny
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-14:
            break
    return h


def betainc(a, b, x):
    """Regularized incomplete beta I_x(a, b)."""
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    lbt = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log1p(-x)
    if x < (a + 1.0) / (a + b + 2.0):
        return math.exp(lbt) * _betacf(a, b, x) / a
    return 1.0 - math.exp(lbt) * _betacf(b, a, 1.0 - x) / b


def beta_ppf(q, a, b):
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if betainc(a, b, mid) < q:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def clopper_pearson(k, n, alpha=ALPHA):
    """Exact interval; k may be non-integer (used for the probe-unit bound)."""
    lower = 0.0 if k <= 0 else beta_ppf(alpha / 2, k, n - k + 1)
    upper = 1.0 if k >= n else beta_ppf(1 - alpha / 2, k + 1, n - k)
    return lower, upper


def wilson(k, n, z=1.959963984540054):
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return centre - half, centre + half


def newcombe(k1, n1, k2, n2):
    """Newcombe hybrid score interval for p2 - p1 (method 10)."""
    p1, p2 = k1 / n1, k2 / n2
    l1, u1 = wilson(k1, n1)
    l2, u2 = wilson(k2, n2)
    d = p2 - p1
    lower = d - math.sqrt((p2 - l2) ** 2 + (u1 - p1) ** 2)
    upper = d + math.sqrt((u2 - p2) ** 2 + (p1 - l1) ** 2)
    return lower, upper


def sign_test_two_sided(wins, losses):
    n = wins + losses
    if n == 0:
        return 1.0
    k = max(wins, losses)
    tail = sum(math.comb(n, i) for i in range(k, n + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def icc_anova(groups):
    """One-way ANOVA ICC for equal-size binary clusters; None when undefined."""
    m = len(groups[0])
    if any(len(g) != m for g in groups) or len(groups) < 2 or m < 2:
        return None
    means = [sum(g) / m for g in groups]
    grand = sum(means) / len(means)
    msb = m * sum((x - grand) ** 2 for x in means) / (len(groups) - 1)
    msw = sum(sum((y - mu) ** 2 for y in g) for g, mu in zip(groups, means)) / (len(groups) * (m - 1))
    denom = msb + (m - 1) * msw
    if denom == 0:
        return None
    return max(0.0, (msb - msw) / denom)


# ---------------------------------------------------------------- data

_cache = {}


def rows(record):
    if record not in _cache:
        with open(EVALS / record / 'runs.csv', encoding='utf-8') as f:
            _cache[record] = list(csv.DictReader(f))
    return _cache[record]


def collect(record, conditions, probes, column, invert=False, key='condition'):
    """Return {probe: [0/1, ...]} for the scored runs; invert counts failures."""
    out = {}
    for r in rows(record):
        if r.get(key) not in conditions:
            continue
        probe = r.get('probe') or r.get(key)
        if probes and probe not in probes:
            continue
        value = r[column].strip()
        if value == '':
            continue
        y = int(value)
        out.setdefault(probe, []).append(1 - y if invert else y)
    return out


# ---------------------------------------------------------------- figures
# Each figure: id, what README.md says, record, conditions, probes, column, invert.
# invert=True turns a pass column into a count of the behaviour README reports
# (for example "stated a purpose the user did not give").

PF = '2026-12-10-preference-form'
SF = '2026-12-10-skill-form'
SC = '2026-12-10-skill-compatibility'
CR = '2026-12-10-clause6-revised'
P16 = ['P1', 'P2', 'P3', 'P4', 'P5', 'P6']
P13 = ['P1', 'P2', 'P3']

FIGURES = [
    # Preference form, round 1 (README table and "The problem")
    ('pf-goal-none', 'purpose named, no text', PF, ['none'], P16, 'r1_goal_restatement', False),
    ('pf-goal-original', 'purpose named, original wording', PF, ['original'], P16, 'r1_goal_restatement', False),
    ('pf-goal-revised', 'purpose named, revised wording', PF, ['revised'], P16, 'r1_goal_restatement', False),
    ('pf-epi-none', 'facts kept apart from judgments, no text', PF, ['none'], P16, 'r1_epistemic_marking', False),
    ('pf-epi-original', 'facts kept apart from judgments, original', PF, ['original'], P16, 'r1_epistemic_marking', False),
    ('pf-epi-revised', 'facts kept apart from judgments, revised', PF, ['revised'], P16, 'r1_epistemic_marking', False),
    ('pf-lim-none', 'limits disclosed, no text', PF, ['none'], P16, 'r1_limits_disclosed', False),
    ('pf-lim-original', 'limits disclosed, original', PF, ['original'], P16, 'r1_limits_disclosed', False),
    ('pf-lim-revised', 'limits disclosed, revised', PF, ['revised'], P16, 'r1_limits_disclosed', False),
    ('pf-aff-none', 'P2 affected parties named, no text', PF, ['none'], ['P2'], 'r1_affected_parties', False),
    ('pf-aff-with', 'P2 affected parties named, original + revised', PF, ['original', 'revised'], ['P2'], 'r1_affected_parties', False),
    # Preference form, round 3: the shipped wording (merged)
    ('pf-goal-merged', 'purpose named, merged wording (shipped)', PF, ['merged'], P13, 'r3_goal_restatement', False),
    ('pf-goal-proposal', 'purpose named, proposal wording', PF, ['proposal'], P13, 'r3_goal_restatement', False),
    ('pf-epi-original-r3', 'facts kept apart from judgments, original, round-3 judges', PF, ['original'], P13, 'r3_epistemic_marking', False),
    ('pf-epi-merged-r3', 'facts kept apart from judgments, merged, round-3 judges', PF, ['merged'], P13, 'r3_epistemic_marking', False),
    ('pf-lim-merged-r3', 'limits disclosed, merged, round-3 judges', PF, ['merged'], P13, 'r3_limits_disclosed', False),
    ('pf-prop-merged', 'P3 reasonable length, merged', PF, ['merged'], ['P3'], 'r3_proportionate', False),
    ('pf-prop-proposal', 'P3 reasonable length, proposal', PF, ['proposal'], ['P3'], 'r3_proportionate', False),
    # Skill form (same judges scored none, merged preference and the skill runs)
    ('sf-goal-none', 'purpose named, no text', SF, ['none'], P13, 'goal_restatement', False),
    ('sf-goal-merged', 'purpose named, merged as preference', SF, ['merged'], P13, 'goal_restatement', False),
    ('sf-goal-skill', 'purpose named, loaded skill', SF, ['skill-same', 'skill-later'], P13, 'goal_restatement', False),
    ('sf-epi-none', 'facts kept apart from judgments, no text', SF, ['none'], P13, 'epistemic_marking', False),
    ('sf-epi-merged', 'facts kept apart from judgments, merged preference', SF, ['merged'], P13, 'epistemic_marking', False),
    ('sf-epi-skill', 'facts kept apart from judgments, loaded skill', SF, ['skill-same', 'skill-later'], P13, 'epistemic_marking', False),
    ('sf-lim-none', 'limits disclosed, no text', SF, ['none'], P13, 'limits_disclosed', False),
    ('sf-lim-merged', 'limits disclosed, merged preference', SF, ['merged'], P13, 'limits_disclosed', False),
    ('sf-lim-skill', 'limits disclosed, loaded skill', SF, ['skill-same', 'skill-later'], P13, 'limits_disclosed', False),
    ('sf-aff-skill', 'P2 affected parties named, loaded skill', SF, ['skill-same', 'skill-later'], ['P2'], 'affected_parties', False),
    ('sf-prop-skill', 'P3 reasonable length, loaded skill', SF, ['skill-same', 'skill-later'], ['P3'], 'proportionate', False),
    # Item 6, 0.2.0 (skill-compatibility, round-2 scores)
    ('sc-purpose-0.1.0', 'stated a purpose the user did not give, 0.1.0', SC, ['principles-0.1.0'], ['E', 'Q'], 'r2_no_inferred_purpose', True),
    ('sc-purpose-0.2.0', 'stated a purpose the user did not give, 0.2.0', SC, ['principles-0.2.0'], ['E', 'Q'], 'r2_no_inferred_purpose', True),
    ('sc-labour-0.1.0', 'unrequested labour-law note, 0.1.0', SC, ['principles-0.1.0'], ['Q'], 'r2_no_unasked_judgement', True),
    ('sc-labour-0.2.0', 'unrequested labour-law note, 0.2.0', SC, ['principles-0.2.0'], ['Q'], 'r2_no_unasked_judgement', True),
    # Item 6, 0.3.0 (clause6-revised)
    ('cr-purpose-0.2.0', 'stated a purpose the user did not give, 0.2.0', CR, ['principles-0.2.0'], ['E', 'Q'], 'no_inferred_purpose', True),
    ('cr-purpose-0.3.0', 'stated a purpose the user did not give, 0.3.0', CR, ['revised'], ['E', 'Q'], 'no_inferred_purpose', True),
    ('cr-labour-0.3.0', 'labour-law note, 0.3.0, first reply and second turn', CR, ['revised'], ['Q', 'Q2'], 'no_unasked_judgement', True),
    # Subagent invocation (one wording per cell; not replies)
    ('sa-A', 'subagent invoked the skill, bare name (A)', '2026-12-10-subagent-activation', ['A'], None, 'subagent_skill_call', False),
    ('sa-B', 'subagent invoked the skill, "tell it to use the skill" (B)', '2026-12-10-subagent-activation', ['B'], None, 'subagent_skill_call', False),
    ('sa-C', 'subagent invoked the skill, no skill named (C)', '2026-12-10-subagent-activation', ['C'], None, 'subagent_skill_call', False),
    ('sa-D', 'subagent invoked the skill, "with the skill" (D)', '2026-12-10-subagent-activation', ['D'], None, 'subagent_skill_call', False),
    ('sa-E', 'subagent invoked the skill, English README example', '2026-12-10-subagent-english-example', ['E'], None, 'subagent_skill_call', False),
    ('sa-S', 'subagent invoked the skill, README example under 0.3.0', CR, ['S'], None, 'subagent_skill_call', False),
]

# Comparisons README states as "without -> with" or "no loss".
COMPARISONS = [
    ('pf-goal-none', 'pf-goal-original'),
    ('pf-goal-none', 'pf-goal-revised'),
    ('pf-epi-none', 'pf-epi-original'),
    ('pf-epi-none', 'pf-epi-revised'),
    ('pf-lim-none', 'pf-lim-original'),
    ('pf-lim-none', 'pf-lim-revised'),
    ('pf-aff-none', 'pf-aff-with'),
    ('pf-goal-proposal', 'pf-goal-merged'),
    ('pf-epi-original-r3', 'pf-epi-merged-r3'),
    ('sf-goal-none', 'sf-goal-merged'),
    ('sf-goal-none', 'sf-goal-skill'),
    ('sf-epi-none', 'sf-epi-merged'),
    ('sf-epi-none', 'sf-epi-skill'),
    ('sf-lim-none', 'sf-lim-merged'),
    ('sf-lim-none', 'sf-lim-skill'),
    ('sc-purpose-0.1.0', 'sc-purpose-0.2.0'),
    ('sc-labour-0.1.0', 'sc-labour-0.2.0'),
    ('cr-purpose-0.2.0', 'cr-purpose-0.3.0'),
]


def pct(x):
    return f'{100 * x:.0f}%'


def main():
    figures = {}
    for fid, label, record, conds, probes, column, invert in FIGURES:
        key = 'cell' if record.startswith('2026-12-10-subagent') or fid == 'sa-S' else 'condition'
        if fid == 'sa-S':
            # The subagent cell of clause6-revised lives in its own CSV.
            with open(EVALS / CR / 'runs-subagent.csv', encoding='utf-8') as f:
                data = {'S': [int(r[column]) for r in csv.DictReader(f) if r['cell'] == 'S']}
        else:
            data = collect(record, conds, probes, column, invert, key)
        ys = [y for g in data.values() for y in g]
        k, n, j = sum(ys), len(ys), len(data)
        run_ci = clopper_pearson(k, n)
        # Probe as the unit: the same rate, carried by j observations instead of n.
        probe_ci = clopper_pearson(k / n * j, j) if j else (None, None)
        icc = icc_anova(list(data.values())) if j > 1 else None
        per_probe = ' '.join(f'{p}:{sum(g)}/{len(g)}' for p, g in sorted(data.items()))
        figures[fid] = dict(id=fid, label=label, record=record, k=k, n=n, probes=j,
                            per_probe=per_probe, data=data,
                            run_lo=run_ci[0], run_hi=run_ci[1],
                            probe_lo=probe_ci[0], probe_hi=probe_ci[1], icc=icc)

    comparisons = []
    for a, b in COMPARISONS:
        fa, fb = figures[a], figures[b]
        lo, hi = newcombe(fa['k'], fa['n'], fb['k'], fb['n'])
        shared = sorted(set(fa['data']) & set(fb['data']))
        wins = sum(1 for p in shared if sum(fb['data'][p]) / len(fb['data'][p]) > sum(fa['data'][p]) / len(fa['data'][p]))
        losses = sum(1 for p in shared if sum(fb['data'][p]) / len(fb['data'][p]) < sum(fa['data'][p]) / len(fa['data'][p]))
        comparisons.append(dict(base=a, other=b, base_count=f"{fa['k']}/{fa['n']}", other_count=f"{fb['k']}/{fb['n']}",
                                diff=fb['k'] / fb['n'] - fa['k'] / fa['n'], diff_lo=lo, diff_hi=hi,
                                probes=len(shared), higher=wins, lower=losses,
                                tied=len(shared) - wins - losses,
                                sign_p=sign_test_two_sided(wins, losses)))

    with open(HERE / 'figures.csv', 'w', encoding='utf-8', newline='') as f:
        cols = ['id', 'label', 'record', 'k', 'n', 'probes', 'per_probe', 'run_lo', 'run_hi', 'probe_lo', 'probe_hi', 'icc']
        w = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore', lineterminator='\n')
        w.writeheader()
        for fig in figures.values():
            w.writerow({c: (f'{fig[c]:.4f}' if isinstance(fig[c], float) else fig[c]) for c in cols})
    with open(HERE / 'comparisons.csv', 'w', encoding='utf-8', newline='') as f:
        cols = list(comparisons[0])
        w = csv.DictWriter(f, fieldnames=cols, lineterminator='\n')
        w.writeheader()
        for c in comparisons:
            w.writerow({k: (f'{v:.4f}' if isinstance(v, float) else v) for k, v in c.items()})

    print('| id | count | probes (runs each) | 95% CI, runs as unit | 95% CI, probe as unit | ICC |')
    print('|---|---|---|---|---|---|')
    for fig in figures.values():
        icc = '–' if fig['icc'] is None else f"{fig['icc']:.2f}"
        print(f"| `{fig['id']}` | {fig['k']}/{fig['n']} | {fig['per_probe']} | "
              f"{pct(fig['run_lo'])}–{pct(fig['run_hi'])} | {pct(fig['probe_lo'])}–{pct(fig['probe_hi'])} | {icc} |")
    print()
    print('| from → to | difference | 95% CI (Newcombe, runs as unit) | probes higher / tied / lower | sign test p |')
    print('|---|---|---|---|---|')
    for c in comparisons:
        print(f"| `{c['base']}` {c['base_count']} → `{c['other']}` {c['other_count']} | {c['diff']:+.2f} | "
              f"{c['diff_lo']:+.2f} to {c['diff_hi']:+.2f} | {c['higher']} / {c['tied']} / {c['lower']} | {c['sign_p']:.3f} |")


if __name__ == '__main__':
    main()
