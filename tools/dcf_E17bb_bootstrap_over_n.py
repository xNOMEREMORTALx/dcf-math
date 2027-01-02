#!/usr/bin/env python3
"""DEV (not graded). E17bb/E17bc: per-n counters and bootstrap over n for class shares and complementary fraction.
Gary NOMEREMORTAL Mason. Usage: python3 -I dcf_E17bb_bootstrap_over_n.py LO HI CNT SEED"""
import sys, random
from math import gcd, isqrt
import numpy as np
from sympy.ntheory import n_order
def rseq(q, n, c):
    r = np.ones(1, dtype=np.int64)
    while len(r) < c:
        m = len(r); f = pow(q, m, n); r = np.concatenate([r, (r * f) % n])
    return r[:c]
LO, HI, CNT, SEED = map(int, sys.argv[1:5]); random.seed(SEED); rows = []
for n in random.sample(range(LO, HI), CNT):
    v = np.zeros(6, dtype=np.int64)  # NS_cases, NS_zero, SQ_cases, SQ_zero, NM, COMP
    for b in range(2, 17):
        if gcd(n, b) != 1: continue
        L = n_order(b, n)
        for a in range(1, 7):
            if L % a or (L // a) % 2: continue
            c = L // a; q = b ** a
            if pow(q, c, n * (q + 1)) != 1: continue
            r = rseq(q, n, c); z = int(int(r[0::2].sum()) == int(r[1::2].sum()))
            sq = isqrt(q) ** 2 == q; v[2 * sq] += 1; v[2 * sq + 1] += z; v[4] += 1
            v[5] += (pow(q, c // 2, n) + 1) % n == 0
    rows.append(v)
R = np.array(rows); rng = np.random.default_rng(1)
def stats(M):
    s = M.sum(0); return s[1] / s[0], s[3] / s[2], (s[1] + s[3]) / s[4], s[5] / s[4]
pt = stats(R); B = np.array([stats(R[rng.integers(0, len(R), len(R))]) for _ in range(1000)])
print(f"range {LO}-{HI} n={CNT} seed={SEED} nM_cases={R[:,4].sum()}")
for i, nm in enumerate(["nonsq share", "sq share", "overall share", "comp fraction"]):
    lo, hi = np.percentile(B[:, i], [2.5, 97.5])
    print(f"  {nm}: {pt[i]:.4f}  bootstrap-over-n 95% [{lo:.4f}, {hi:.4f}]  sd {B[:,i].std():.4f}")
