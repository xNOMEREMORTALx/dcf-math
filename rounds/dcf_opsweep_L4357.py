"""dcf_opsweep_L4357.py - L4357 harness (lead L4349-C1). Gary NOMEREMORTAL Mason. MIT.
Usage: python3 -I dcf_opsweep_L4357.py OUT.json  (raw counts only; grading separate)"""
import sys, json, mpmath, numpy as np
F = np.array(sorted({17,19,23,29,37,47,59,71,73,79,89,97,109,127,137,157,181,401,
     115,121,153,216,298,541,666,703,888,1197,1201,1440,2368,2701,4181,6328,9697}))
K, NSIM = 2000, 20000
SIGN = np.where(np.arange(K) % 2 == 0, 1, -1)
def walks(d):
    d = np.asarray(d, dtype=np.int64)
    return {'O1': np.cumsum(d), 'O2': np.cumsum(d**2), 'O3': np.cumsum(d**3),
            'O4': np.abs(np.cumsum(SIGN * d))}
def decs(x):
    return mpmath.nstr(x, 10050, strip_zeros=False).split('.')[1][:K]
def main(out):
    mpmath.mp.dps = 12000
    C = {'pi': mpmath.pi, 'phi': (1+mpmath.sqrt(5))/2, 'e': mpmath.e, 'sqrt2': mpmath.sqrt(2)}
    res = {'obs': {}, 'hits': {}, 'gate': {}}
    for c, x in C.items():
        w = walks([int(ch) for ch in decs(x)])
        for o, v in w.items():
            m = np.isin(v, F)
            res['obs'].setdefault(o, 0); res['obs'][o] += int(m.sum())
            res['hits'][f'{c}_{o}'] = [[int(k+1), int(v[k])] for k in np.nonzero(m)[0]]
        if c == 'pi': res['gate']['pi_O2_82'] = int(w['O2'][81])
    rng = np.random.default_rng(4357)
    null = {o: [] for o in ('O1','O2','O3','O4')}
    for _ in range(NSIM):
        tot = dict.fromkeys(null, 0)
        for _c in range(4):
            w = walks(rng.integers(0, 10, K))
            for o in null: tot[o] += int(np.isin(w[o], F).sum())
        for o in null: null[o].append(tot[o])
    res['null'] = null
    json.dump(res, open(out, 'w'))
if __name__ == '__main__': main(sys.argv[1])
