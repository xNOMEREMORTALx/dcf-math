"""dcf_pibase_L4349.py - L4349 harness: baselines for two A4008 Tier-1 curiosities.
Gary NOMEREMORTAL Mason. MIT. Usage: python3 -I dcf_pibase_L4349.py OUT.json
B1: running sum of squared decimals (convention A) of six constants, k = 1..2000; hits on triangular numbers
    and on the Genesis 1:1 set, against a Monte Carlo null of uniform random digits.
B2: same-position digit triples (pi_k, phi_k, e_k), k = 1..10000, read as a 3-digit number; hits on the frozen list."""
import sys, json
import numpy as np
import mpmath

K1, K2, MC, SEED = 2000, 10000, 20000, 4349
GEN = [86, 203, 296, 395, 401, 407, 913, 2701]
LIST = [101, 107, 111, 115, 116, 129, 131, 141, 144, 153, 159, 169, 186, 194, 197, 213, 216, 225, 232, 239, 250, 267,
        282, 286, 287, 294, 328, 338, 343, 344, 347, 360, 366, 370, 372, 373, 395, 398, 401, 418, 424, 450, 452, 460,
        467, 479, 499, 501, 503, 506, 526, 541, 543, 566, 600, 603, 611, 612, 635, 644, 647, 666, 690, 701, 703, 711,
        716, 744, 781, 786, 798, 800, 813, 832, 873, 888, 893, 935, 940, 950, 962, 971, 982, 983]

def decs(x, n):
    return mpmath.nstr(x, n + 20, strip_zeros=False).split('.')[1][:n]

def main(out):
    mpmath.mp.dps = 12050
    C = {'pi': mpmath.pi, 'e': mpmath.e, 'phi': (1 + mpmath.sqrt(5)) / 2,
         'sqrt2': mpmath.sqrt(2), 'sqrt3': mpmath.sqrt(3), 'sqrt5': mpmath.sqrt(5)}
    D = {k: decs(v, 12000) for k, v in C.items()}
    mpmath.mp.dps = 12550
    D2 = {k: decs(v, 12000) for k, v in {'pi': mpmath.pi, 'e': mpmath.e, 'phi': (1 + mpmath.sqrt(5)) / 2,
          'sqrt2': mpmath.sqrt(2), 'sqrt3': mpmath.sqrt(3), 'sqrt5': mpmath.sqrt(5)}.items()}
    gate_prec = all(D[k] == D2[k] for k in D)
    tmax = 9 * 9 * K1
    tri = set(n * (n + 1) // 2 for n in range(1, 1000) if n * (n + 1) // 2 <= tmax)
    gen = set(GEN)
    # observed B1
    B1 = {}
    for k, s in D.items():
        a = np.cumsum(np.array([int(c) for c in s[:K1]]) ** 2)
        sset = set(a.tolist())
        B1[k] = {'tri_hits': len(tri & sset), 'gen_hits': sorted(gen & sset),
                 'k_of_2701': int(np.where(a == 2701)[0][0] + 1) if 2701 in sset else None}
    # Monte Carlo null for B1
    rng = np.random.default_rng(SEED)
    trimask = np.zeros(tmax + 1, bool); trimask[list(tri)] = True
    genmask = np.zeros(tmax + 1, bool); genmask[list(gen)] = True
    tri_null, gen_null = [], []
    for i in range(MC):
        a = np.cumsum(rng.integers(0, 10, K1) ** 2)
        u = np.unique(a)
        tri_null.append(int(trimask[u].sum())); gen_null.append(int(genmask[u].sum()))
    # observed B2
    L = set(LIST)
    trip = [int(D['pi'][i] + D['phi'][i] + D['e'][i]) for i in range(K2)]
    hits = [i + 1 for i, v in enumerate(trip) if v in L]
    # digit-frequency gate (chi-square on the first 10,000 decimals)
    chi = {}
    for k, s in D.items():
        f = np.bincount(np.array([int(c) for c in s[:K2]]), minlength=10)
        chi[k] = float(((f - K2 / 10) ** 2 / (K2 / 10)).sum())
    res = {'round': 'L4349', 'gate_two_precisions_agree': gate_prec, 'chi2_first10000': chi,
           'n_triangular_targets': len(tri), 'B1_observed': B1,
           'B1_null_tri': np.percentile(tri_null, [0.5, 2.5, 50, 97.5, 99.5]).tolist(), 'B1_null_tri_mean': float(np.mean(tri_null)),
           'B1_null_gen_mean': float(np.mean(gen_null)), 'B1_null_gen_p_ge': {str(j): float(np.mean(np.array(gen_null) >= j)) for j in range(0, 5)},
           'B1_null_tri_all': tri_null,
           'B2_list_size': len(L), 'B2_hits': len(hits), 'B2_hit_positions_first20': hits[:20],
           'B2_expected': K2 * len(L) / 1000, 'B2_pos338': trip[337]}
    json.dump(res, open(out, 'w'))
    print(json.dumps({k: v for k, v in res.items() if k != 'B1_null_tri_all'}, indent=1))

if __name__ == '__main__':
    main(sys.argv[1])
