#!/usr/bin/env python3
"""DCF L4321 harness: blind test of the E17u/E17w/E17x vanishing theorems and share predictions on n = 3001..5000.
Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic; shuffle null uses numpy default_rng(20261231). Grading is in dcf_grade_L4321.py."""
import numpy as np
from collections import Counter
from sympy import factorint
LO, HI, BASES, AMAX, PERMS, SEED = 3001, 5000, range(2, 17), 6, 10, 20261231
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
    C = Counter()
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
                C["CASES"] += 1
                if n * S != T * (q + 1): C["ID_VIOLATIONS"] += 1
                z = int(T == 0)
                nM = pow(q, c, n * (q + 1)) == 1          # n | (q^c-1)/(q+1)
                xx = pow(q, c // 2, n)
                comp = (xx + 1) % n == 0
                if not nM:
                    C["NOTM_CASES"] += 1; C["NOTM_ZERO"] += z
                else:
                    C["NM_CASES"] += 1; C["NM_ZERO"] += z
                if comp:
                    if c % 4 == 0:
                        C["COMP_C0_CASES"] += 1; C["COMP_C0_ZERO"] += z
                    elif n % 2 == 1:
                        C["COMP_C2_ODD_CASES"] += 1; C["COMP_C2_ODD_ZERO"] += z
                    elif n % 4 == 2 and nM:
                        C["COMP_C2_2PAR_NM_CASES"] += 1; C["COMP_C2_2PAR_NM_ZERO"] += z
                    continue
                ismixed = any((xx - 1) % pk and (xx + 1) % pk for pk in (pr ** e for pr, e in factorint(n).items()))
                if ismixed:
                    C["MIXED_CASES"] += 1; C["MIXED_ZERO"] += z
                    if nM: C["MIXED_NM_CASES"] += 1
                elif nM:
                    C["SPLIT_NM_CASES"] += 1; C["SPLIT_NM_ZERO"] += z
                    arr = np.array(r, dtype=np.int64); sg = np.where(np.arange(c) % 2 == 0, 1, -1)
                    for _ in range(PERMS): C["SPLIT_NM_NULLZERO"] += int((sg * rng.permutation(arr)).sum() == 0)
    print(f"RANGE {LO} {HI} bases 2..16 amax {AMAX} perms {PERMS} seed {SEED}")
    for k in ["CASES","ID_VIOLATIONS","NM_CASES","NM_ZERO","NOTM_CASES","NOTM_ZERO","COMP_C0_CASES","COMP_C0_ZERO",
              "COMP_C2_ODD_CASES","COMP_C2_ODD_ZERO","COMP_C2_2PAR_NM_CASES","COMP_C2_2PAR_NM_ZERO",
              "MIXED_CASES","MIXED_ZERO","MIXED_NM_CASES","SPLIT_NM_CASES","SPLIT_NM_ZERO","SPLIT_NM_NULLZERO"]:
        print(f"{k} {C[k]}")
    print(f"NULLTRIALS {C['SPLIT_NM_CASES'] * PERMS}")
    print("END")
if __name__ == "__main__":
    main()
