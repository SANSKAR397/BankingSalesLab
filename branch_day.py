"""Run python branch_day.py alongside outreach.py and collections_demo.py.
AI-assisted simulations. All inputs are fictional, not bank results or quotes.
"""
from collections import defaultdict
from random import Random
from outreach import cohort
from collections_demo import PLANS, costs


def shift(minutes=180):
    """Would the call queue change if staff time, not calls, were scarce?"""
    counts = defaultdict(lambda: [1, 2])
    for group, accepted in cohort(2000, 7):
        counts[group][0] += accepted
        counts[group][1] += 1
    rates = {g: wins/n for g, (wins, n) in counts.items()}
    rng = Random(42)
    # Hypothetical appointment slots known before outreach, not actual durations.
    queue = [(rates[g], rng.choice([3, 6, 12]), y) for g, y in cohort(1000, 8)]
    for policy, score in [('Response', lambda r: r[0]), ('Per minute', lambda r: r[0]/r[1])]:
        used = calls = wins = 0
        expected = 0.0
        for rate, slot, outcome in sorted(queue, key=score, reverse=True):
            if used + slot <= minutes:
                used += slot
                calls += 1
                expected += rate
                wins += outcome
        assert used <= minutes
        print(policy, calls, 'calls in', used, 'minutes;', round(expected, 2), 'expected;', wins, 'simulated subscriptions')


def payroll(receipts=500000, cash=30000, wages=90000, due=5):
    """Day 1 start, no previous receivables. Fees billed after payroll."""
    if min(receipts, cash, wages, due) < 0:
        raise ValueError('Non-negative amounts and day required')
    for delay in (0, 1, 2):
        for plan, (_, _, lag) in PLANS.items():
            # A temporary delay impacts cash on hand, not the normal monthly quote.
            available = cash + receipts/30 * min(30, max(0, due - lag - delay))
            gap = max(0, wages - available)
            monthly = costs(plan, receipts, 12)[2]
            print(f'{plan} +{delay}d | normal monthly cost INR {monthly:,.0f} | payroll gap INR {gap:,.0f}')


if __name__ == '__main__':
    shift()
    payroll()
