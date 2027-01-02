#!/usr/bin/env python3
"""DEV (not graded). E17be: family shares among n|M cases with bootstrap over n.
Gary NOMEREMORTAL Mason. Usage: python3 -I dcf_E17be_family_bootstrap.py LO HI CNT SEED"""
import sys, random
from math import gcd
import numpy as np
from sympy.ntheory import n_order
def rseq(q, n, c):
    r = np.ones(1, dtype=np.int64)
    while len(r) < c:
        m = len(r); f = pow(q, m, n); r = np.concatenate([r, (r * f) % n])
    return r[:c]
LO, HI, CNT, SEED = map(int, sys.argv[1:5]); random.seed(SEED); rows = []
# columns: total nM, vanish total; fam0 comp c0 (cases); fam1 comp c2 odd; fam2 comp c2 even n (cases, zeros); fam3 noncomp (cases, zeros)
for n in random.sample(range(LO, HI), CNT):
    v = np.zeros(10, dtype=np.int64)
    for b in range(2, 17):
        if gcd(n, b) != 1: continue
        L = n_order(b, n)
        for a in range(1, 7):
            if L % a or (L // a) % 2: continue
            c = L // a; q = b ** a
            if pow(q, c, n * (q + 1)) != 1: continue
            r = rseq(q, n, c); z = int(int(r[0::2].sum()) == int(r[1::2].sum()))
            v[0] += 1; v[1] += z
            if (pow(q, c // 2, n) + 1) % n == 0:
                if c % 4 == 0: v[2] += 1
                elif n % 2: v[3] += 1
                else: v[4] += 1; v[5] += z
            else: v[6] += 1; v[7] += z
    rows.append(v)
R = np.array(rows); rng = np.random.default_rng(2)
def st(M):
    s = M.sum(0); N = s[0]
    return [s[1]/N, s[2]/N, s[3]/N, s[4]/N, s[6]/N, s[5]/max(s[4],1), s[7]/max(s[6],1)]
pt = st(R); B = np.array([st(R[rng.integers(0, len(R), len(R))]) for _ in range(1000)])
names = ["overall share","frac comp c0","frac comp c2 odd","frac comp c2 2|n","frac noncomp","vanish share comp c2 2|n","vanish share noncomp"]
print(f"range {LO}-{HI} n={CNT} seed={SEED} nM_cases={R[:,0].sum()}")
for i, nm in enumerate(names):
    lo, hi = np.percentile(B[:, i], [2.5, 97.5]); print(f"  {nm}: {pt[i]:.4f} [{lo:.4f}, {hi:.4f}]")
np.save(f"/tmp/fam_{LO}.npy", R)
