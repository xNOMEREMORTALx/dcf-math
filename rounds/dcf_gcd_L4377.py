"""dcf_gcd_L4377.py - L4377 harness. Gary NOMEREMORTAL Mason. MIT. Usage: python3 -I dcf_gcd_L4377.py OUT.json"""
import sys, json, numpy as np
from math import gcd
from collections import defaultdict
def sm(n):
    for p in (2, 3, 5):
        while n % p == 0: n //= p
    return n == 1
def mat(lo, hi):
    P = [(a, b) for b in range(lo, hi + 1) for a in range(1, b)]
    return P, np.array([[sm(v) for v in (a, b, b - a, b + a)] for a, b in P])
def main(out):
    Ps, Ss = mat(31, 60); P2, S2 = mat(2, 30)
    gate = {'obs_31_60': round(float(Ss.all(1).mean()), 5),
            'coprime_2_30': int(sum(1 for (a, b), r in zip(P2, S2) if gcd(a, b) == 1 and r.all()))}
    P, S = mat(121, 240); obs = float(S.all(1).mean())
    cop = int(sum(1 for (a, b), r in zip(P, S) if gcd(a, b) == 1 and r.all()))
    G = defaultdict(list)
    for i, (a, b) in enumerate(P): G[gcd(a, b)].append(i)
    G = [np.array(v) for v in G.values()]
    rng = np.random.default_rng(4377); naive, strat = [], []
    for _ in range(5000):
        naive.append(float(np.stack([rng.permutation(S[:, j]) for j in range(4)], 1).all(1).mean()))
        Z = S.copy()
        for idx in G:
            for j in range(4): Z[idx, j] = S[rng.permutation(idx), j]
        strat.append(float(Z.all(1).mean()))
    json.dump({'gate': gate, 'n_pairs': len(P), 'obs': obs, 'n_allsmooth': int(S.all(1).sum()),
               'coprime_allsmooth': cop, 'naive': naive, 'strat': strat}, open(out, 'w'))
if __name__ == '__main__': main(sys.argv[1])
