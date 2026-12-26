"""dcf_e8b_L4261.py - DCF L4261 harness (blind part). Gary NOMEREMORTAL Mason. MIT.
Group closure is tested with a tolerance, not exact float equality, which is what the probe got wrong."""
import sys, json, math
from itertools import product
PHI = (1 + 5 ** 0.5) / 2
TOL = 1e-7
def cell600():
    V = set()
    for i in range(4):
        for s in (1, -1):
            v = [0.0] * 4; v[i] = float(s); V.add(tuple(v))
    for s in product((1, -1), repeat=4):
        V.add(tuple(x / 2 for x in s))
    even = [(0,1,2,3),(0,2,3,1),(0,3,1,2),(1,0,3,2),(1,2,0,3),(1,3,2,0),
            (2,0,1,3),(2,1,3,0),(2,3,0,1),(3,0,2,1),(3,1,0,2),(3,2,1,0)]
    for p in even:
        for s in product((1, -1), repeat=3):
            b = [0.0] * 4
            b[p[0]] = s[0] * PHI / 2; b[p[1]] = s[1] * 0.5; b[p[2]] = s[2] / (2 * PHI); b[p[3]] = 0.0
            V.add(tuple(b))
    out = []
    for v in V:
        if not any(all(abs(v[k] - w[k]) < TOL for k in range(4)) for w in out): out.append(v)
    return out
def qmul(a, b):
    a0,a1,a2,a3 = a; b0,b1,b2,b3 = b
    return (a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
            a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0)
def inset(q, V):
    return any(all(abs(q[k] - w[k]) < TOL for k in range(4)) for w in V)
def has_phi(v):
    return any(abs(abs(x) - PHI / 2) < TOL or abs(abs(x) - 1 / (2 * PHI)) < TOL for x in v)
def pisano(m):
    a, b, k = 0, 1, 0
    while True:
        a, b = b, (a + b) % m; k += 1
        if (a, b) == (0, 1): return k
def factor(n):
    f = {}; m = n; p = 2
    while p * p <= m:
        while m % p == 0: f[p] = f.get(p, 0) + 1; m //= p
        p += 1
    if m > 1: f[m] = f.get(m, 0) + 1
    return f
if __name__ == '__main__':
    V = cell600()
    nophi = [v for v in V if not has_phi(v)]
    withphi = [v for v in V if has_phi(v)]
    closed120 = all(inset(qmul(a, b), V) for a in V for b in V[:20])
    closed24 = all(inset(qmul(a, b), nophi) for a in nophi for b in nophi)
    # edges, faces, cells of the 600-cell from the geometry
    import collections
    d2 = collections.Counter()
    for i in range(len(V)):
        for j in range(i + 1, len(V)):
            d2[round(sum((V[i][k] - V[j][k]) ** 2 for k in range(4)), 6)] += 1
    mind = min(d2); edges = d2[mind]
    adj = [[j for j in range(len(V)) if j != i and
            abs(sum((V[i][k] - V[j][k]) ** 2 for k in range(4)) - mind) < 1e-5] for i in range(len(V))]
    tri = 0
    for i in range(len(V)):
        for j in adj[i]:
            if j <= i: continue
            for k in adj[j]:
                if k <= j: continue
                if k in adj[i]: tri += 1
    tet = 0
    for i in range(len(V)):
        for j in adj[i]:
            if j <= i: continue
            for k in adj[j]:
                if k <= j or k not in adj[i]: continue
                for l in adj[k]:
                    if l <= k or l not in adj[i] or l not in adj[j]: continue
                    tet += 1
    # moonshine divisibility
    J = 196884
    monster_small = 196883
    div = {str(d): (J % d == 0) for d in (24, 60, 120, 240)}
    out = {'V': len(V), 'edges': edges, 'faces': tri, 'cells': tet,
           'euler_V_E_F_C': len(V) - edges + tri - tet,
           'closed120': closed120, 'closed24': closed24,
           'n_without_phi': len(nophi), 'n_with_phi': len(withphi),
           'pisano_9': pisano(9), 'pisano_10': pisano(10),
           'j_coeff': J, 'j_factorisation': {str(k): v for k, v in factor(J).items()},
           'j_divisible_by': div, 'j_any_divisible': any(div.values()),
           'monster_dim_196883_factors': {str(k): v for k, v in factor(monster_small).items()}}
    json.dump(out, open(sys.argv[1], 'w'), indent=1)
    print(json.dumps(out, indent=1)[:1200])
