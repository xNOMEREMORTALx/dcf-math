"""dcf_a6_L4257.py - DCF L4257 harness: lead A6 reframed. Is the even-n Tonnetz over-count entirely non-surfaces?
Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic; GF(2) rank by bitmask elimination."""
import sys, json
def phi(n):
    r = n; m = n; p = 2; fs = set()
    while p * p <= m:
        while m % p == 0: fs.add(p); m //= p
        p += 1
    if m > 1: fs.add(m)
    for q in fs: r -= r // q
    return r
def J2(n):
    r = n * n; m = n; p = 2; fs = set()
    while p * p <= m:
        while m % p == 0: fs.add(p); m //= p
        p += 1
    if m > 1: fs.add(m)
    for q in fs: r = r // (q * q) * (q * q - 1)
    return r
def f_closed(n):
    c = 6 if n % 2 else (12 if n % 4 == 2 else 9)
    return (J2(n) - c * phi(n)) // 2
def rank2(masks):
    rank = 0; piv = []
    for v in masks:
        for b, pv in piv:
            if v >> b & 1: v ^= pv
        if v:
            b = (v & -v).bit_length() - 1
            piv.append((b, v)); rank += 1
    return rank
def complex_of(n, a, b):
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
        for tri in ((a, c), (b, c)):
            A, B, C = x, (x + tri[0]) % n, (x + tri[1]) % n
            if len({A, B, C}) == 3: F.add(tuple(sorted((A, B, C))))
    return ei, sorted(F)
def surface_test(n, ei, F):
    """the FULL conditions: >=1 edge, connected, every vertex degree 6, every edge in exactly 2 distinct
    triangles, and chi = 0."""
    if not ei: return False, 'no edges'
    deg = {}
    for e in ei:
        for z in e: deg[z] = deg.get(z, 0) + 1
    if sorted(set(deg.values())) != [6]: return False, 'degree'
    if len(deg) != n: return False, 'isolated vertex'
    adj = {}
    for e in ei:
        adj.setdefault(e[0], []).append(e[1]); adj.setdefault(e[1], []).append(e[0])
    seen = {0}; st = [0]
    while st:
        u = st.pop()
        for v in adj.get(u, []):
            if v not in seen: seen.add(v); st.append(v)
    if len(seen) != n: return False, 'disconnected'
    cnt = {}
    for t in F:
        for (u, v) in ((t[0], t[1]), (t[1], t[2]), (t[0], t[2])):
            e = tuple(sorted((u, v)))
            if e in ei: cnt[e] = cnt.get(e, 0) + 1
    if len(cnt) != len(ei) or set(cnt.values()) != {2}: return False, 'edge-in-faces'
    if n - len(ei) + len(F) != 0: return False, 'chi'
    return True, 'surface'
def gsd_exp(n, ei, F):
    E = len(ei)
    A = []
    for v in range(n):
        m = 0
        for e, i in ei.items():
            if v in e: m ^= 1 << i
        A.append(m)
    B = []
    for t in F:
        m = 0
        for (u, w) in ((t[0], t[1]), (t[1], t[2]), (t[0], t[2])):
            e = tuple(sorted((u, w)))
            if e in ei: m ^= 1 << ei[e]
        B.append(m)
    return E - rank2(A) - rank2(B)
def run(ns):
    out = []
    for n in ns:
        surf = 0; gsd4 = 0; both = 0; excess_reasons = {}
        for a in range(1, n):
            for b in range(a, n):
                ei, F = complex_of(n, a, b)
                ok, why = surface_test(n, ei, F)
                g4 = (gsd_exp(n, ei, F) == 2) if ei else False
                surf += ok; gsd4 += g4; both += (ok and g4)
                if g4 and not ok: excess_reasons[why] = excess_reasons.get(why, 0) + 1
        out.append({'n': n, 'f_closed': f_closed(n), 'surfaces': surf, 'gsd4': gsd4,
                    'surface_and_gsd4': both, 'excess_gsd4_not_surface': gsd4 - both,
                    'excess_reasons': excess_reasons,
                    'surfaces_equals_f': surf == f_closed(n),
                    'gsd4_equals_f': gsd4 == f_closed(n)})
    return {'results': out}
if __name__ == '__main__':
    r = run(list(range(31, 45)))
    json.dump(r, open(sys.argv[1], 'w'), indent=1)
    for x in r['results']:
        print(f"  n={x['n']:3d} f={x['f_closed']:5d} surfaces={x['surfaces']:5d} gsd4={x['gsd4']:5d} "
              f"excess={x['excess_gsd4_not_surface']:4d} surf==f:{x['surfaces_equals_f']} gsd4==f:{x['gsd4_equals_f']}")
