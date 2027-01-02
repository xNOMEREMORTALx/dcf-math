"""dcf_h4blind_L4373.py - L4373 harness. Gary NOMEREMORTAL Mason. MIT. Usage: python3 -I dcf_h4blind_L4373.py OUT.json"""
import sys, json, numpy as np
def smooth(n):
    for p in (2, 3, 5):
        while n % p == 0: n //= p
    return n == 1
def pairs(lo, hi): return [(a, b) for b in range(lo, hi + 1) for a in range(1, b)]
def share(P): return float(np.mean([all(smooth(v) for v in (a, b, b - a, b + a)) for a, b in P]))
def main(out):
    seen = [(a, b) for b in range(2, 31) for a in range(1, b)]
    P = pairs(31, 60)
    cols = np.array([[a, b, b - a, b + a] for a, b in P])
    S = np.vectorize(smooth)(cols)
    obs = float(S.all(axis=1).mean())
    rng = np.random.default_rng(4373)
    ctrl = []
    for _ in range(20000):
        Z = np.stack([rng.permutation(S[:, j]) for j in range(4)], axis=1)
        ctrl.append(float(Z.all(axis=1).mean()))
    json.dump({'gate_seen_share': round(share(seen), 5), 'n_pairs': len(P), 'obs': obs,
               'col_smooth_rates': S.mean(axis=0).tolist(), 'control': ctrl}, open(out, 'w'))
if __name__ == '__main__': main(sys.argv[1])
