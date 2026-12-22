"""Run python outreach.py 100. AI-assisted simulation, no real contacts.
Compare subscription rates, not causal lift. Change the call budget to test sensitivity.
"""
from random import Random
from collections import defaultdict
import sys


def cohort(n, seed):
    rng = Random(seed)
    for i in range(n):
        enquiry = rng.random() < .25
        prior = rng.random() < .35
        consent = rng.random() < .8
        response = rng.random() < .04 + .16 * enquiry + .09 * prior
        if consent:
            yield (enquiry, prior), response


def compare(budget):
    counts = defaultdict(lambda: [1, 2])  # Laplace smoothing
    for group, response in cohort(2000, 7):
        counts[group][0] += response
        counts[group][1] += 1
    rates = {g: x/n for g, (x,n) in counts.items()}
    eligible = list(cohort(1000, 8))
    if not 1 <= budget <= len(eligible):
        raise ValueError(f'Choose 1 to {len(eligible)} calls')
    ranked = sorted(eligible, key=lambda r: rates.get(r[0], 0), reverse=True)
    baseline = Random(9).sample(eligible, budget)
    for name, sample in [('Random', baseline), ('Ranked', ranked[:budget])]:
        wins = sum(r[1] for r in sample)
        print(f'{name}: {wins}/{budget} simulated subscriptions ({wins/budget:.1%})')


if __name__ == '__main__':
    compare(int(sys.argv[1]) if len(sys.argv) > 1 else 100)
