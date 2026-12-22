"""Run python collections_demo.py 500000 12 for INR 5 lakh and 12% annual funding cost.
AI-assisted illustration only. Fictional plans, uniform receipts, 30-day months.
Excludes taxes and integration costs. Not a bank quote.
"""
from itertools import combinations
from math import isfinite
import sys

# Monthly fee, processing rate, settlement days
PLANS = {'Basic': (0, .012, 3), 'Swift': (800, .009, 1), 'Scale': (3000, .006, 1)}


def costs(plan, volume, annual_pct):
    if not all(isfinite(x) and x >= 0 for x in (volume, annual_pct)):
        raise ValueError('Use finite non-negative inputs')
    fixed, rate, days = PLANS[plan]
    fees = fixed + rate * volume
    pending = volume * days / 30
    return fees, pending, fees + pending * annual_pct / 1200


def report(volume=500000, annual_pct=12):
    print('Plan | monthly fees | average funds pending | monthly economic cost (INR)')
    for name in sorted(PLANS, key=lambda p: costs(p, volume, annual_pct)[2]):
        print(name, *(f'{x:,.2f}' for x in costs(name, volume, annual_pct)), sep=' | ')
    for a, b in combinations(PLANS, 2):
        base = PLANS[b][0] - PLANS[a][0]
        slope = PLANS[a][1] - PLANS[b][1] + (PLANS[a][2] - PLANS[b][2]) * annual_pct / 36000
        if slope and base / slope > 0:
            print(f'{a} vs {b}: equal cost at INR {base/slope:,.0f} monthly receipts')


if __name__ == '__main__':
    report(*map(float, sys.argv[1:]))
