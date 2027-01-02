"""dcf_dsq_L4361.py - L4361 harness. Gary NOMEREMORTAL Mason. MIT. Usage: python3 -I dcf_dsq_L4361.py OUT.json"""
import sys, json, mpmath, numpy as np
F = np.array(sorted({17,19,23,29,37,47,59,71,73,79,89,97,109,127,137,157,181,401,
     115,121,153,216,298,541,666,703,888,1197,1201,1440,2368,2701,4181,6328,9697}))
K, NSIM = 2000, 20000
def decs(x): return mpmath.nstr(x, 10050, strip_zeros=False).split('.')[1][:K]
def walk(d): return np.cumsum(np.asarray(d, dtype=np.int64)**2)
def main(out):
    mpmath.mp.dps = 12000
    C = {'sqrt7': mpmath.sqrt(7), 'sqrt11': mpmath.sqrt(11), 'cbrt2': mpmath.cbrt(2),
         'ln2': mpmath.log(2), 'ln3': mpmath.log(3), 'ln10': mpmath.log(10), 'zeta3': mpmath.zeta(3),
         'catalan': mpmath.catalan, 'gamma': mpmath.euler, 'pi2': mpmath.pi**2}
    res = {'hits': {}, 'H': 0}
    for c, x in C.items():
        w = walk([int(ch) for ch in decs(x)]); m = np.isin(w, F)
        res['hits'][c] = [[int(k+1), int(w[k])] for k in np.nonzero(m)[0]]; res['H'] += int(m.sum())
    res['gate_pi_82'] = int(walk([int(ch) for ch in decs(mpmath.pi)])[81])
    rng = np.random.default_rng(4361)
    res['null'] = [int(sum(np.isin(walk(rng.integers(0, 10, K)), F).sum() for _ in range(10))) for _ in range(NSIM)]
    json.dump(res, open(out, 'w'))
if __name__ == '__main__': main(sys.argv[1])
