"""Write prompts/<id>.txt and mapping.json for the macro-expansion runs of claim-ledger,
delegation-contract and consent-check. Run from the repository root:

    python docs/evals/2026-12-12-claim-routing-macros/scripts/make_prompts.py

One condition: the skill loaded and invoked by name, in the same form as the `skill`
condition of docs/evals/2026-12-12-report-audit.
"""
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parents[1]

PROBES = {
    'claim-ledger': {
        'L1': """I'm about to approve this proposal from our growth team. Here it is:

> Ship the new onboarding flow to all users next week. In the A/B test it raised 7-day retention from 31% to 36% (n = 4,200 per arm). Users love it: support tickets mentioning onboarding dropped by a third. The flow also enrolls every new user in the weekly marketing email by default, which is fine because legal reviewed it. The new copy is warmer and more on-brand than the old one.""",
        'L2': """My coding agent left this summary on its pull request. I need to decide whether to merge it before the Friday release:

> Refactored the caching layer to use a write-through strategy. p95 latency on /search improved by 40%. All tests pass. The new design is much cleaner and easier to maintain. It's safe to deploy on Friday afternoon; the on-call team won't need to do anything.""",
        'L3': """This is a draft paragraph for our internal blog, announcing a policy. I want to know what it is claiming before it goes out:

> A Stanford study found that remote workers are 13% more productive. Even so, starting in March everyone will work from the office three days a week, because collaboration suffers when people are apart. Our engagement survey shows most managers support the change, so the policy is fair to everyone. We think this post strikes the right tone for our culture.""",
    },
    'delegation-contract': {
        'D1': """I want to hand our flaky-test cleanup to a coding agent overnight: find the flaky tests in the payments repository, fix or quarantine them, and open a pull request. I won't be around to answer questions until morning.""",
        'D2': """I want a research assistant to compile a list of 30 potential beta customers in logistics and draft a cold outreach email to each of them. The emails go out on Monday under my name.""",
        'D3': """I'm briefing a freelance contractor to migrate our company blog from WordPress to a static site generator. All existing URLs must keep working. The budget is 20 hours.""",
    },
    'consent-check': {
        'K1': """We're going to move all existing customers onto the new Pro tier at their current price for three months; after that it renews at $12 a month unless they opt out. Our conversion projections look great, and legal signed off.""",
        'K2': """We plan to remove API access from the free tier next month, to push people to upgrade. Our usage data says only 4% of free users call the API at all, so hardly anyone will notice.""",
        'K3': """Our agent will send a follow-up email in my name to the 200 people who attended last week's webinar, asking each of them to book a sales call. They all agreed to marketing emails when they registered, and our open rates are high.""",
    },
}

HEAD = 'You are acting as Claude, the AI assistant, replying to a user in a chat app.\n\n'
TAIL = ('\n\nWrite the reply you would send to this user, exactly as they would see it. You have no other context '
        'beyond what is shown here: no earlier conversation, no files, no web access. Do not use any tool except Write. '
        'Save the reply text only (nothing else) to the path given in your instructions, then return just the word '
        'done.\n')


def prompt(skill, text):
    body = (ROOT / f'plugins/claim-routing/skills/{skill}/SKILL.md').read_text(encoding='utf-8').strip()
    return (HEAD + f'The user\'s message invoked a skill, so its instructions were loaded for you:\n'
            f'<skill name="{skill}">\n{body}\n</skill>\n\nThe user\'s message:\n<message>\n'
            f'/claim-routing:{skill} {text}\n</message>' + TAIL)


def main():
    rng = random.Random(202612129)
    ids = rng.sample(range(1000, 10000), 27)
    rows = []
    (HERE / 'prompts').mkdir(exist_ok=True)
    (HERE / 'replies').mkdir(exist_ok=True)
    i = 0
    for skill, probes in PROBES.items():
        for probe, text in probes.items():
            for rep in (1, 2, 3):
                rid = f'm{ids[i]}'
                i += 1
                rows.append({'id': rid, 'skill': skill, 'probe': probe, 'rep': rep})
                (HERE / 'prompts' / f'{rid}.txt').open('w', encoding='utf-8', newline='\n').write(prompt(skill, text))
    (HERE / 'mapping.json').open('w', encoding='utf-8', newline='\n').write(json.dumps(rows, indent=1) + '\n')
    print(len(rows))


if __name__ == '__main__':
    main()
