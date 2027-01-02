"""dcf_7lim_L4381.py - L4381 harness. Gary NOMEREMORTAL Mason. MIT. Usage: python3 -I dcf_7lim_L4381.py OUT.json"""
import sys, json, numpy as np
from math import gcd
from collections import defaultdict
def sm(n, P):
    for p in P:
        while n % p == 0: n //= p
    return n == 1
def mat(lo, hi, P):
    pr = [(a, b) for b in range(lo, hi + 1) for a in range(1, b)]
    return pr, np.array([[sm(v, P) for v in (a, b, b - a, b + a)] for a, b in pr])
def main(out):
    _, S5 = mat(121, 240, (2, 3, 5))
    pr, S = mat(121, 240, (2, 3, 5, 7)); obs = float(S.all(1).mean())
    cop = int(sum(1 for (a, b), r in zip(pr, S) if gcd(a, b) == 1 and r.all()))
    G = defaultdict(list)
    for i, (a, b) in enumerate(pr): G[gcd(a, b)].append(i)
    G = [np.array(v) for v in G.values()]
    rng = np.random.default_rng(4381); naive, strat = [], []
    for _ in range(5000):
        naive.append(float(np.stack([rng.permutation(S[:, j]) for j in range(4)], 1).all(1).mean()))
        Z = S.copy()
        for idx in G:
            for j in range(4): Z[idx, j] = S[rng.permutation(idx), j]
        strat.append(float(Z.all(1).mean()))
    json.dump({'gate': {'obs5_121_240': round(float(S5.all(1).mean()), 5), 'coprime7': cop},
               'n_pairs': len(pr), 'obs': obs, 'n_allsmooth': int(S.all(1).sum()), 'naive': naive, 'strat': strat}, open(out, 'w'))
if __name__ == '__main__': main(sys.argv[1])
