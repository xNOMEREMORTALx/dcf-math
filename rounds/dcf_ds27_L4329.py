#!/usr/bin/env python3
"""L4329 harness: reciprocal digit sums of digit-swapped pairs. Usage: python3 dcf_ds27_L4329.py LO HI"""
import sys, random
from sympy import n_order
sys.set_int_max_str_digits(0)
def ds(n):
    m, a, b = n, 0, 0
    while m % 2 == 0: m //= 2; a += 1
    while m % 5 == 0: m //= 5; b += 1
    L = max(a, b) + (0 if m == 1 else int(n_order(10, m)))
    return sum(map(int, str(10**L // n).zfill(L)))
lo, hi = int(sys.argv[1]), int(sys.argv[2])
pairs = [(n, n + 9*(n % 10 - n//10 % 10)) for n in range(lo, hi+1) if n//10 % 10 < n % 10]
print(f'RANGE {lo} {hi} PAIRS {len(pairs)}')
for n, m in pairs:
    if ds(m) - ds(n) == m - n: print(f'HIT swap {n} {m} {ds(n)} {ds(m)}')
if lo >= 2000:
    R = random.Random(20270101); c = 0
    for n, m in pairs:
        d = m - n; x = R.randint(2000, 9999 - d); c += 1
        if ds(x + d) - ds(x) == d: print(f'HIT control {x} {x+d} {ds(x)} {ds(x+d)}')
    print(f'CONTROL PAIRS {c}')
print('END')
