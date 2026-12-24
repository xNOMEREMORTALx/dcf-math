"""dcf_star_L4193.py - DCF L4193 harness: the star number as a torus (Eisenstein quotients), the vanishing
criterion for T restricted to prime n, and the equatorial lobe count of real hydrogen orbitals.
Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic throughout parts A and B."""
import sys, json, math
def gcd(x, y):
    while y: x, y = y, x % y
    return x
def isprime(m):
    if m < 2: return False
    i = 2
    while i * i <= m:
        if m % i == 0: return False
        i += 1
    return True
def period_b(n, b=10):
    r, ds, seen = 1, [], {}
    while r and r not in seen:
        seen[r] = len(ds); r *= b; ds.append(r // n); r %= n
    if not r: return []
    return ds[seen[r]:]
def T_of(n, a, c, b): return sum((-1) ** k * pow(b, a * k, n) for k in range(c))
def rank2(rows, ncols):
    """GF(2) rank by bitmask elimination. AMENDMENT b, PERFORMANCE ONLY (L4193): mathematically identical to the
    frozen list-of-bits version, which was too slow past m = 17; verified to reproduce the m = 11 development case
    exactly. Each row is one Python int used as a bit vector, so a row XOR is one machine-word-parallel operation."""
    masks = []
    for r in rows:
        v = 0
        for i, x in enumerate(r):
            if x: v |= 1 << i
        masks.append(v)
    rank = 0; piv_bits = []
    for v in masks:
        for pb, pv in piv_bits:
            if v >> pb & 1: v ^= pv
        if v:
            b = (v & -v).bit_length() - 1
            piv_bits.append((b, v)); rank += 1
    return rank
def eisen_complex(m):
    """the triangular-lattice complex on (Z/m)^2: directions 1, w, 1+w."""
    V = [(x, y) for x in range(m) for y in range(m)]
    dirs = [(1, 0), (0, 1), (1, 1)]
    edges = set()
    for (x, y) in V:
        for (dx, dy) in dirs: edges.add(tuple(sorted([(x, y), ((x + dx) % m, (y + dy) % m)])))
    edges = sorted(edges); eset = set(edges)
    def ed(u, v): return tuple(sorted([u, v]))
    faces = []
    for (x, y) in V:
        a = (x, y); b = ((x + 1) % m, y); c = ((x + 1) % m, (y + 1) % m); d = (x, (y + 1) % m)
        for tri in [(a, b, c), (a, d, c)]:
            es = [ed(tri[0], tri[1]), ed(tri[1], tri[2]), ed(tri[2], tri[0])]
            if all(e in eset for e in es): faces.append(es)
    return V, edges, faces
def toric(V, edges, faces):
    E = len(edges); idx = {e: i for i, e in enumerate(edges)}
    A = []
    for v in V:
        row = [0] * E
        for e in edges:
            if v in e: row[idx[e]] ^= 1
        A.append(row)
    B = []
    for f in faces:
        row = [0] * E
        for e in f: row[idx[e]] ^= 1
        B.append(row)
    return E - rank2(A, E) - rank2(B, E)
def part_A(ms):
    out = []
    for m in ms:
        V, E, F = eisen_complex(m)
        deg = {}
        for e in E:
            for v in e: deg[v] = deg.get(v, 0) + 1
        g = toric(V, E, F)
        out.append({'m': m, 'cells': len(V), 'V': len(V), 'E': len(E), 'F': len(F),
                    'all_degree_6': sorted(set(deg.values())) == [6],
                    'chi': len(V) - len(E) + len(F), 'log2_gsd': g})
    return out
def part_B(ps):
    out = []
    for p in ps:
        roots = [t for t in range(2, p) if pow(t, 3, p) == 1]
        ok = all((1 + t + t * t) % p == 0 for t in roots)
        out.append({'p': p, 'p_mod_3': p % 3, 'n_cube_roots': len(roots), 'roots': roots,
                    'sum_zero': ok, 'triples': [[1, t, (1 + t) % p] for t in roots]})
    return out
def part_C(lo, hi, bases, amax):
    prime_noncomp = 0; prime_vanish = 0; comp_noncomp = 0; divisor_explains = 0; cases = 0
    ex = []
    for b in bases:
        for n in range(lo, hi + 1):
            if gcd(n, b) != 1: continue
            p = period_b(n, b); L = len(p)
            if not p: continue
            pr = isprime(n)
            for a in range(1, amax + 1):
                if L % a: continue
                c = L // a
                if c % 2: continue
                cases += 1
                if T_of(n, a, c, b) != 0: continue
                y = pow(b, a, n); g = 1; inorb = False
                for k in range(c):
                    if g == n - 1: inorb = True; break
                    g = g * y % n
                comp = inorb and (c // 2) % 2 == 0
                if pr:
                    prime_vanish += 1
                    if not comp:
                        prime_noncomp += 1
                        if len(ex) < 5: ex.append([b, n, a, c, inorb])
                else:
                    if not comp:
                        comp_noncomp += 1
                        found = False
                        for d in range(2, n):
                            if n % d: continue
                            if gcd(d, b) != 1: continue
                            yd = pow(b, a, d); gg = 1
                            for k in range(c + 1):
                                if gg == d - 1: found = True; break
                                gg = gg * yd % d
                            if found: break
                        divisor_explains += found
    return {'cases': cases, 'prime_vanishings': prime_vanish, 'P4_prime_noncomplementary': prime_noncomp,
            'P4_examples': ex, 'composite_noncomplementary': comp_noncomp,
            'P6_divisor_explains': divisor_explains,
            'P6_share': round(divisor_explains / comp_noncomp, 6) if comp_noncomp else None}
def part_D():
    """equatorial lobe count of the REAL spherical harmonic: count sign changes of cos(m*phi) around the equator."""
    out = []
    for l, m in [(1, 1), (2, 1), (2, 2), (3, 1), (3, 2), (3, 3), (4, 4)]:
        N = 20000; prev = None; ch = 0
        for i in range(N):
            phi = 2 * math.pi * i / N
            v = math.cos(m * phi)
            s = 1 if v > 0 else (-1 if v < 0 else 0)
            if prev is not None and s != 0 and prev != 0 and s != prev: ch += 1
            if s != 0: prev = s
        out.append({'l': l, 'm': m, 'sign_changes': ch, 'lobes': ch, 'predicted_2m': 2 * m})
    return out
if __name__ == '__main__':
    res = {'A_inert_primes': part_A([11, 17, 23, 29, 41, 47, 53, 59]),
           'B_split_primes': part_B([7, 13, 19, 31, 37, 43, 61, 67, 73, 79, 97, 103]),
           'C_vanishing': part_C(500, 3000, list(range(2, 17)), 6),
           'D_orbital_lobes': part_D()}
    json.dump(res, open(sys.argv[1], 'w'), indent=1)
    print(json.dumps({k: (v if k != 'A_inert_primes' else v[:2]) for k, v in res.items()}, indent=1)[:1500])
