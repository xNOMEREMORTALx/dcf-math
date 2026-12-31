#!/usr/bin/env python3
"""DCF L4317 harness: vanishing of the alternating block sum when Midy complementation fails. Gary NOMEREMORTAL Mason. MIT.
Exact integer arithmetic; shuffle null uses numpy default_rng(20261231). Prints counters; grading is in dcf_grade_L4317.py."""
import sys
import numpy as np
from sympy import factorint, isprime
LO, HI, BASES, AMAX, PERMS, SEED = 1501, 3000, range(2, 17), 6, 20, 20261231
def gcd(x, y):
    while y: x, y = y, x % y
    return x
def period(n, b):
    r, ds, seen = 1, [], {}
    while r and r not in seen:
        seen[r] = len(ds); r *= b; ds.append(r // n); r %= n
    return None if not r else ds[seen[r]:]
def main():
    rng = np.random.default_rng(SEED)
    cases = idv = prime_nc = comp = 0
    mixed = mixed0 = split = split0 = 0; nullz = 0
    for b in BASES:
        for n in range(LO, HI + 1):
            if gcd(n, b) != 1: continue
            p = period(n, b)
            if not p: continue
            L = len(p)
            for a in range(1, AMAX + 1):
                if L % a: continue
                c = L // a
                if c % 2: continue
                q = b ** a
                blocks = []
                for i in range(c):
                    v = 0
                    for d in p[i * a:(i + 1) * a]: v = v * b + d
                    blocks.append(v)
                r = []; x = 1
                for k in range(c): r.append(x); x = x * q % n
                S = sum((-1) ** k * blocks[k] for k in range(c)); T = sum((-1) ** k * r[k] for k in range(c))
                cases += 1
                if n * S != T * (q + 1): idv += 1
                xx = pow(q, c // 2, n)
                if (xx + 1) % n == 0: comp += 1; continue
                if isprime(n): prime_nc += 1
                ismixed = any((xx - 1) % pk and (xx + 1) % pk for pk in (pr ** e for pr, e in factorint(n).items()))
                if ismixed:
                    mixed += 1; mixed0 += (T == 0)
                else:
                    split += 1; split0 += (T == 0)
                    arr = np.array(r, dtype=np.int64); sg = np.where(np.arange(c) % 2 == 0, 1, -1)
                    for _ in range(PERMS): nullz += int((sg * rng.permutation(arr)).sum() == 0)
    print(f"RANGE {LO} {HI} bases 2..16 amax {AMAX} perms {PERMS} seed {SEED}")
    print(f"CASES {cases}")
    print(f"ID_VIOLATIONS {idv}")
    print(f"COMPLEMENTARY {comp}")
    print(f"PRIME_NONCOMPLEMENTARY {prime_nc}")
    print(f"MIXED {mixed} ZERO {mixed0}")
    print(f"SPLIT {split} ZERO {split0} NULLZERO {nullz} NULLTRIALS {split * PERMS}")
    print("END")
if __name__ == "__main__":
    main()
