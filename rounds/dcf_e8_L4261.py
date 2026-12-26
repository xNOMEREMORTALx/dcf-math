"""dcf_e8_L4261.py - DCF L4261 harness: which parts of the E8 / 600-cell / phi / 24 / 60 chain are exactly true?
Gary NOMEREMORTAL Mason. MIT. Exact rationals for E8; high-precision floats where algebraic numbers are compared."""
import sys, json, math
from itertools import combinations, product
from fractions import Fraction
PHI = (1 + 5 ** 0.5) / 2
def e8_roots():
    R = []
    for i, j in combinations(range(8), 2):
        for si, sj in product((1, -1), repeat=2):
            v = [Fraction(0)] * 8; v[i] = Fraction(si); v[j] = Fraction(sj); R.append(tuple(v))
    for s in product((1, -1), repeat=8):
        if s.count(-1) % 2 == 0: R.append(tuple(Fraction(x, 2) for x in s))
    return R
def cell600():
    V = set()
    for i in range(4):
        for s in (1, -1):
            v = [0.0] * 4; v[i] = float(s); V.add(tuple(round(x, 9) for x in v))
    for s in product((1, -1), repeat=4):
        V.add(tuple(round(x / 2, 9) for x in s))
    even = [(0,1,2,3),(0,2,3,1),(0,3,1,2),(1,0,3,2),(1,2,0,3),(1,3,2,0),
            (2,0,1,3),(2,1,3,0),(2,3,0,1),(3,0,2,1),(3,1,0,2),(3,2,1,0)]
    for p in even:
        for s in product((1, -1), repeat=3):
            b = [0.0] * 4
            b[p[0]] = s[0] * PHI / 2; b[p[1]] = s[1] * 0.5; b[p[2]] = s[2] / (2 * PHI); b[p[3]] = 0.0
            V.add(tuple(round(x, 9) for x in b))
    return sorted(V)
def qmul(a, b):
    a0,a1,a2,a3 = a; b0,b1,b2,b3 = b
    return (a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2,
            a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0)
def zamolodchikov():
    """the eight E8 masses of the Ising field theory in a magnetic field, in units of m1."""
    c = math.cos
    m1 = 1.0
    m2 = 2 * c(math.pi / 5)
    m3 = 2 * c(math.pi / 30)
    m4 = 2 * m2 * c(7 * math.pi / 30)
    m5 = 2 * m2 * c(2 * math.pi / 15)
    m6 = 2 * m2 * c(math.pi / 30)
    m7 = 4 * m2 * c(math.pi / 5) * c(7 * math.pi / 30)
    m8 = 4 * m2 * c(math.pi / 5) * c(2 * math.pi / 15)
    return [m1, m2, m3, m4, m5, m6, m7, m8]
def pisano(m):
    a, b, k = 0, 1, 0
    while True:
        a, b = b, (a + b) % m; k += 1
        if (a, b) == (0, 1): return k
def digital_root_period():
    dr = []
    a, b = 0, 1
    for _ in range(400):
        dr.append(a % 9); a, b = b, a + b
    for p in range(1, 200):
        if all(dr[i] == dr[i + p] for i in range(200)): return p
    return None
if __name__ == '__main__':
    R = e8_roots()
    norms = {sum(x * x for x in r) for r in R}
    V = cell600()
    # edges: nearest-neighbour pairs at the minimal distance
    import collections
    d2 = collections.Counter()
    for i in range(len(V)):
        for j in range(i + 1, len(V)):
            d2[round(sum((V[i][k] - V[j][k]) ** 2 for k in range(4)), 6)] += 1
    mind = min(d2)
    edges = d2[mind]
    deg = 2 * edges // len(V)
    # group closure under quaternion multiplication
    S = set(V)
    closed = True; prod_hits = 0
    for a in V[:40]:
        for b in V[:40]:
            q = tuple(round(x, 9) for x in qmul(a, b))
            if q in S: prod_hits += 1
            else: closed = False
    # phi in the coordinates
    phi_coord = sum(1 for v in V if any(abs(abs(x) - PHI / 2) < 1e-7 or abs(abs(x) - 1 / (2 * PHI)) < 1e-7 for x in v))
    m = zamolodchikov()
    pairs = [(0, 1), (2, 5), (3, 6), (4, 7)]
    ratios = [m[b] / m[a] for a, b in pairs]
    out = {
        'Q1_e8_root_count': len(R), 'Q1_all_distinct': len(set(R)) == len(R),
        'Q1_norms': [str(x) for x in norms],
        'Q2_vertices': len(V), 'Q2_edges': edges, 'Q2_degree': deg,
        'Q2_faces': edges * 2 // 3 if deg else 0, 'Q2_min_d2': mind,
        'Q3_closed_under_quaternion_mult': closed, 'Q3_products_in_set': prod_hits, 'Q3_products_tested': 1600,
        'Q4_vertices_with_phi_coords': phi_coord,
        'Q5_masses': [round(x, 9) for x in m],
        'Q5_phi_pairs': [{'pair': [a + 1, b + 1], 'ratio': round(r, 12), 'equals_phi': abs(r - PHI) < 1e-9}
                         for (a, b), r in zip(pairs, ratios)],
        'Q5_all_four_phi': all(abs(r - PHI) < 1e-9 for r in ratios),
        'Q6_pisano_10': pisano(10), 'Q6_pisano_9': pisano(9), 'Q6_digital_root_period': digital_root_period(),
        'phi': PHI}
    json.dump(out, open(sys.argv[1], 'w'), indent=1)
    print('E8 roots', out['Q1_e8_root_count'], 'norms', out['Q1_norms'])
    print('600-cell V', out['Q2_vertices'], 'E', out['Q2_edges'], 'degree', out['Q2_degree'], 'F', out['Q2_faces'])
    print('closed under quaternion mult:', out['Q3_closed_under_quaternion_mult'])
    print('vertices with a phi coordinate:', out['Q4_vertices_with_phi_coords'])
    print('Zamolodchikov phi pairs all exact:', out['Q5_all_four_phi'])
    print('Pisano(10)', out['Q6_pisano_10'], ' Pisano(9)', out['Q6_pisano_9'], ' digital-root period', out['Q6_digital_root_period'])
