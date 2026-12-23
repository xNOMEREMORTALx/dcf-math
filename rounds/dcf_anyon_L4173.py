"""dcf_anyon_L4173.py - DCF L4173 harness. Gary NOMEREMORTAL Mason. MIT.
Independent implementation. Three parts, all exact (GF(2) ranks and sympy algebra):
 A. toric code on a Tonnetz complex (n; a, b): qubits on edges, GSD = 2^(E - rank A - rank B) over GF(2).
 B. Fibonacci modular data, its Drinfeld double, Verlinde integrality, genus dimensions.
 C. Z2 valley gauge field on C60 (sphere) and on the 2n-atom all-hexagon nanotorus dual of a Tonnetz.
Conventions for the complex are exactly those of PREREGISTERED_L4157: vertices Z/n; edges the distinct
unordered pairs {x, x+d}, d in {a, b, c=a+b}, d != 0 mod n and x != x+d; faces the distinct 3-element
vertex sets {x, x+a, x+c} and {x, x+b, x+c}."""
import sys
from itertools import combinations

# ---------- GF(2) linear algebra on python ints as bit rows ----------
def rank2(rows):
    rows = [r for r in rows if r]; piv = []; r = 0
    for row in rows:
        for p in piv:
            row = min(row, row ^ p) if False else (row ^ p if (row ^ p) < row else row)
        if row:
            piv.append(row); piv.sort(reverse=True); r += 1
    return r
def rank2_clean(rows):
    """plain Gaussian elimination over GF(2); returns rank."""
    rows = [r for r in rows if r]; r = 0; pivots = {}
    for row in rows:
        while row:
            h = row.bit_length() - 1
            if h in pivots: row ^= pivots[h]
            else: pivots[h] = row; r += 1; break
    return r

# ---------- A. Tonnetz complex and toric code ----------
def complex_of(n, a, b):
    c = (a + b) % n
    edges = {}
    for x in range(n):
        for d in (a % n, b % n, c):
            if d == 0: continue
            y = (x + d) % n
            if y == x: continue
            edges.setdefault((min(x, y), max(x, y)), None)
    eidx = {e: i for i, e in enumerate(sorted(edges))}
    faces = set()
    for x in range(n):
        for g in (a, b):
            tri = (x % n, (x + g) % n, (x + c) % n)
            if len(set(tri)) == 3: faces.add(tuple(sorted(tri)))
    return eidx, sorted(faces)
def toric_gsd(n, a, b):
    eidx, faces = complex_of(n, a, b)
    E = len(eidx)
    if E == 0: return 1, 0, 0, 0
    star = []
    for v in range(n):
        row = 0
        for (u, w), i in eidx.items():
            if u == v or w == v: row |= 1 << i
        if row: star.append(row)
    plaq = []
    for f in faces:
        row = 0
        for u, w in combinations(f, 2):
            if (u, w) in eidx: row |= 1 << eidx[(u, w)]
        if row: plaq.append(row)
    rA, rB = rank2_clean(star), rank2_clean(plaq)
    k = E - rA - rB
    return (2 ** k if k >= 0 else 0), E, len(faces), k
def six_ok(n, a, b):
    s = [a % n, (-a) % n, b % n, (-b) % n, (a + b) % n, (-(a + b)) % n]
    return 0 not in s and len(set(s)) == 6
def gcd(x, y):
    while y: x, y = y, x % y
    return x

# ---------- C. Z2 flux systems ----------
def c60():
    """truncated icosahedron: all CYCLIC permutations of (0,+-1,+-3P), (+-1,+-(2+P),+-2P), (+-P,+-2,+-(2P+1))."""
    P = (1 + 5 ** 0.5) / 2
    base = [(0, 1, 3 * P), (1, 2 + P, 2 * P), (P, 2, 2 * P + 1)]
    pts = set()
    for (x, y, z) in base:
        for sx in (1, -1):
            for sy in (1, -1):
                for sz in (1, -1):
                    v = (sx * x, sy * y, sz * z)
                    for k in range(3):
                        pts.add(tuple(round(c, 9) for c in (v[k:] + v[:k])))
    pts = sorted(pts)
    assert len(pts) == 60, len(pts)
    d2 = lambda p, q: sum((x - y) ** 2 for x, y in zip(p, q))
    m = min(d2(p, q) for i, p in enumerate(pts) for q in pts[i + 1:])
    edges = sorted((i, j) for i in range(60) for j in range(i + 1, 60) if abs(d2(pts[i], pts[j]) - m) < 1e-6)
    return pts, edges

def faces_from_graph(edges, V):
    """all chordless cycles of length 5 and 6 (the faces of a fullerene)."""
    adj = {v: set() for v in range(V)}
    for u, w in edges: adj[u].add(w); adj[w].add(u)
    faces = set()
    def walk(path, length):
        if len(path) == length:
            if path[0] in adj[path[-1]]: faces.add(frozenset(path))
            return
        for nxt in adj[path[-1]]:
            if nxt in path: continue
            if len(path) >= 2 and any(nxt in adj[p] for p in path[:-1]): continue
            walk(path + [nxt], length)
    for v in range(V):
        for L in (5, 6): walk([v], L)
    return [f for f in faces]
def flux_system(edges, faces, rhs):
    """rank and nullity over GF(2) of the face-edge incidence system."""
    eidx = {e: i for i, e in enumerate(edges)}
    rows = []
    for f, r in zip(faces, rhs):
        row = 0
        fl = sorted(f)
        for u, w in combinations(fl, 2):
            e = (min(u, w), max(u, w))
            if e in eidx: row |= 1 << eidx[e]
        rows.append((row, r))
    rk = rank2_clean([r for r, _ in rows])
    aug = rank2_clean([(r << 1) | b for r, b in rows])
    return rk, aug, len(edges) - rk, (aug == rk)
def nanotorus_dual(n, a, b):
    """dual of the Tonnetz (n;a,b): 2n trivalent vertices (= triangles), 3n edges, n hexagonal faces."""
    eidx, faces = complex_of(n, a, b)
    fidx = {f: i for i, f in enumerate(faces)}
    dual_edges = {}
    for e in eidx:
        inc = [fidx[f] for f in faces if e[0] in f and e[1] in f]
        if len(inc) == 2:
            k = (min(inc), max(inc)); dual_edges[k] = dual_edges.get(k, 0) + 1
    dfaces = []
    for v in range(n):
        dfaces.append(frozenset(fidx[f] for f in faces if v in f))
    return sorted(dual_edges), dfaces, len(faces)
