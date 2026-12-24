"""dcf_zn_L4221.py - DCF L4221 harness: a Z_N code that separates orientable from non-orientable, and the even-n
Tonnetz over-count (leads E35 and A6). Gary NOMEREMORTAL Mason. MIT.
dim H1(X; F_p) is computed from the SIGNED integer boundary maps reduced mod p, so orientation survives."""
import sys, json
from math import gcd
DIRS = [(1, 0), (0, 1), (1, 1)]
def rank_mod(rows, ncols, p):
    rows = [r[:] for r in rows]; r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(rows)):
            if rows[i][c] % p: piv = i; break
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c] % p, -1, p)
        rows[r] = [(x * inv) % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c] % p
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
        r += 1
    return r
def h1_dim(nV, ei, F, p):
    nE = len(ei)
    d1 = [[0] * nE for _ in range(nV)]
    for e, i in ei.items():
        d1[e[0]][i] -= 1; d1[e[1]][i] += 1
    d2 = []
    for f in F:
        row = [0] * nE; ok = True
        A, B, C = f
        for (u, v) in [(A, B), (B, C), (C, A)]:
            e = tuple(sorted((u, v)))
            if e not in ei: ok = False; break
            row[ei[e]] += 1 if (u, v) == e else -1
        if ok: d2.append(row)
    return nE - rank_mod(d1, nE, p) - rank_mod(d2, nE, p)
def torus121():
    m = 11
    V = [(x, y) for x in range(m) for y in range(m)]
    vi = {v: i for i, v in enumerate(V)}
    nv = lambda v: (v[0] % m, v[1] % m)
    ei = {}
    for v in V:
        for d in DIRS:
            e = tuple(sorted([vi[v], vi[nv((v[0] + d[0], v[1] + d[1]))]]))
            if e[0] != e[1]: ei[e] = None
    ei = {e: i for i, e in enumerate(sorted(ei))}
    F = set()
    for v in V:
        A = vi[v]
        for tri in [((1, 0), (1, 1)), ((0, 1), (1, 1))]:
            B = vi[nv((v[0] + tri[0][0], v[1] + tri[0][1]))]; C = vi[nv((v[0] + tri[1][0], v[1] + tri[1][1]))]
            if len({A, B, C}) == 3: F.add(tuple(sorted((A, B, C))))
    return len(V), ei, sorted(F)
def klein121():
    p, q, c, a, b = 22, 11, 11, 1, 10
    def norm(v):
        x, y = v; y0 = y; y = y % q; x -= ((y0 - y) // q) * c
        return (x % p, y)
    reps = [(x, y) for y in range(q) for x in range(p)]
    g = lambda v: norm((v[1] + a, v[0] + b))
    orb = {}; k = 0
    for v in reps:
        n0 = norm(v)
        if n0 in orb: continue
        orb[n0] = k; orb[g(n0)] = k; k += 1
    ei = {}
    for v in reps:
        for d in DIRS:
            e = tuple(sorted([orb[norm(v)], orb[norm((v[0] + d[0], v[1] + d[1]))]]))
            if e[0] != e[1]: ei[e] = None
    ei = {e: i for i, e in enumerate(sorted(ei))}
    F = set()
    for v in reps:
        A = orb[norm(v)]
        for tri in [((1, 0), (1, 1)), ((0, 1), (1, 1))]:
            B = orb[norm((v[0] + tri[0][0], v[1] + tri[0][1]))]; C = orb[norm((v[0] + tri[1][0], v[1] + tri[1][1]))]
            if len({A, B, C}) == 3: F.add(tuple(sorted((A, B, C))))
    return k, ei, sorted(F)
def tonnetz(n, a, b):
    c = (a + b) % n
    ei = {}
    for x in range(n):
        for d in (a % n, b % n, c):
            if d == 0: continue
            e = tuple(sorted([x, (x + d) % n]))
            if e[0] != e[1]: ei[e] = None
    ei = {e: i for i, e in enumerate(sorted(ei))}
    F = set()
    for x in range(n):
        for tri in [(a, c), (b, c)]:
            A, B, C = x, (x + tri[0]) % n, (x + tri[1]) % n
            if len({A, B, C}) == 3: F.add(tuple(sorted((A, B, C))))
    return n, ei, sorted(F)
def is_torus(n, ei, F):
    deg = {}
    for e in ei:
        for z in e: deg[z] = deg.get(z, 0) + 1
    if sorted(set(deg.values())) != [6] or len(ei) == 0: return False
    cnt = {}
    for f in F:
        for (u, v) in [(f[0], f[1]), (f[1], f[2]), (f[0], f[2])]:
            e = tuple(sorted((u, v)))
            if e in ei: cnt[e] = cnt.get(e, 0) + 1
    if set(cnt.values()) != {2} or len(cnt) != len(ei): return False
    return n - len(ei) + len(F) == 0
if __name__ == '__main__':
    PRIMES = [2, 3, 5, 7, 11, 13]
    nVt, eit, Ft = torus121(); nVk, eik, Fk = klein121()
    out = {'torus121': {'V': nVt, 'E': len(eit), 'F': len(Ft),
                        'dims': {str(p): h1_dim(nVt, eit, Ft, p) for p in PRIMES}},
           'klein121': {'V': nVk, 'E': len(eik), 'F': len(Fk),
                        'dims': {str(p): h1_dim(nVk, eik, Fk, p) for p in PRIMES}},
           'A6_tonnetz': []}
    for n in (20, 22, 24):
        for a in range(1, n):
            for b in range(a, n):
                nV, ei, F = tonnetz(n, a, b)
                if not ei: continue
                d2 = h1_dim(nV, ei, F, 2)
                if d2 != 2: continue
                t = is_torus(n, ei, F)
                out['A6_tonnetz'].append({'n': n, 'a': a, 'b': b, 'is_torus': t,
                                          'dim2': d2, 'dim3': h1_dim(nV, ei, F, 3),
                                          'dim5': h1_dim(nV, ei, F, 5)})
    json.dump(out, open(sys.argv[1], 'w'), indent=1)
    print('torus121 dims:', out['torus121']['dims'])
    print('klein121 dims:', out['klein121']['dims'])
    nt = [x for x in out['A6_tonnetz'] if not x['is_torus']]
    print(f"A6: {len(out['A6_tonnetz'])} complexes with F_2 dim 2; {len(nt)} are NOT tori")
    print('  non-torus dim3 values:', sorted(set(x['dim3'] for x in nt)))
    print('  torus     dim3 values:', sorted(set(x['dim3'] for x in out['A6_tonnetz'] if x['is_torus'])))
