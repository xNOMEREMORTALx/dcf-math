#!/usr/bin/env python3
"""DCF L4393 harness: sampled-n blind test near n = 2*10^6 of the vanishing theorems and the class-resolved shares.
Gary NOMEREMORTAL Mason. MIT. n is drawn with random.sample(range(200000, 220000), 1500) under random.seed(20270108).
Bases 2..16, a = 1..6, c = L/a even, L = multiplicative order of b mod n. Prints counters; grading is in dcf_grade_L4393.py."""
import random
from collections import Counter
from math import gcd, isqrt
import numpy as np
from sympy import factorint
from sympy.ntheory import n_order
LO, HI, CNT, SEED = 2000000, 2020000, 1500, 20270109
def rseq(q, n, c):
    r = np.ones(1, dtype=np.int64)
    while len(r) < c:
        m = len(r); f = pow(q, m, n); r = np.concatenate([r, (r * f) % n])
    return r[:c]
def main():
    random.seed(SEED); C = Counter()
    for n in random.sample(range(LO, HI), CNT):
        fac = factorint(n)
        for b in range(2, 17):
            if gcd(n, b) != 1: continue
            L = n_order(b, n)
            for a in range(1, 7):
                if L % a: continue
                c = L // a
                if c % 2: continue
                q = b ** a
                r = rseq(q, n, c); T = int(r[0::2].sum()) - int(r[1::2].sum()); z = int(T == 0)
                C["CASES"] += 1
                if pow(q, c, n * (q + 1)) != 1:
                    C["NOTM_CASES"] += 1; C["NOTM_ZERO"] += z; continue
                C["NM_CASES"] += 1; C["NM_ZERO"] += z
                sq = isqrt(q) ** 2 == q; cls = "SQ" if sq else "NS"
                C[cls + "_CASES"] += 1; C[cls + "_ZERO"] += z
                x = pow(q, c // 2, n); comp = (x + 1) % n == 0
                if comp:
                    C["COMP_CASES"] += 1
                    if c % 4 == 0: C["COMP_C0_CASES"] += 1; C["COMP_C0_ZERO"] += z
                    elif n % 2 == 1: C["COMP_C2_ODD_CASES"] += 1; C["COMP_C2_ODD_ZERO"] += z
                else:
                    if any((x - 1) % pk and (x + 1) % pk for pk in (pr ** e for pr, e in fac.items())): C["MIXED_NM_CASES"] += 1
    print(f"RANGE {LO} {HI} n_sampled {CNT} seed {SEED}")
    for k in ["CASES","NOTM_CASES","NOTM_ZERO","NM_CASES","NM_ZERO","NS_CASES","NS_ZERO","SQ_CASES","SQ_ZERO","COMP_CASES",
              "COMP_C0_CASES","COMP_C0_ZERO","COMP_C2_ODD_CASES","COMP_C2_ODD_ZERO","MIXED_NM_CASES"]:
        print(f"{k} {C[k]}")
    print("END")
if __name__ == "__main__": main()
