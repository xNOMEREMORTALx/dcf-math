"""dcf_tonnetz_spec_L4245.py - DCF L4245 harness: where do hydrogen's 5-limit transitions sit on the Tonnetz
lattice? Gary NOMEREMORTAL Mason. MIT. Exact rationals; the control is SIZE-MATCHED per lead E47."""
import sys, json, random
from fractions import Fraction
def val(n, p):
    v = 0
    while n % p == 0: n //= p; v += 1
    return v
def smooth5(n):
    for p in (2, 3, 5):
        while n % p == 0: n //= p
    return n == 1
def bc(fr):
    """Tonnetz coordinates (b, c) = (exponent of 3, exponent of 5); 2 is the octave and is quotiented out."""
    num, den = fr.numerator, fr.denominator
    return (val(num, 3) - val(den, 3), val(num, 5) - val(den, 5))
def wn(n1, n2): return Fraction(1, n1 * n1) - Fraction(1, n2 * n2)
DIRS = [(1, 0), (0, 1), (1, 1)]
def connected(points):
    pts = set(points)
    if not pts: return False, 0
    start = next(iter(pts)); seen = {start}; stack = [start]
    while stack:
        x, y = stack.pop()
        for dx, dy in DIRS + [(-dx, -dy) for dx, dy in DIRS]:
            q = (x + dx, y + dy)
            if q in pts and q not in seen: seen.add(q); stack.append(q)
    return len(seen) == len(pts), len(seen)
def components(points):
    pts = set(points); n = 0
    while pts:
        start = next(iter(pts)); comp = {start}; stack = [start]
        while stack:
            x, y = stack.pop()
            for dx, dy in DIRS + [(-d[0], -d[1]) for d in DIRS]:
                q = (x + dx, y + dy)
                if q in pts and q not in comp: comp.add(q); stack.append(q)
        pts -= comp; n += 1
    return n
def fill_fraction(points):
    xs = [p[0] for p in points]; ys = [p[1] for p in points]
    box = (max(xs) - min(xs) + 1) * (max(ys) - min(ys) + 1)
    return len(set(points)) / box, box
def run(N, trials, seed=20261224):
    rng = random.Random(seed)
    tr = []
    for n1 in range(1, N):
        for n2 in range(n1 + 1, N + 1):
            f = wn(n1, n2)
            if smooth5(f.numerator) and smooth5(f.denominator):
                b, c = bc(f)
                tr.append({'n1': n1, 'n2': n2, 'frac': f'{f.numerator}/{f.denominator}', 'b': b, 'c': c,
                           'pc12': (7 * b + 4 * c) % 12})
    pts = [(t['b'], t['c']) for t in tr]
    uniq = sorted(set(pts))
    conn, reach = connected(uniq)
    ncomp = components(uniq)
    fill, box = fill_fraction(uniq)
    pcs = {}
    for t in tr: pcs[t['pc12']] = pcs.get(t['pc12'], 0) + 1
    # SIZE-MATCHED control (lead E47): same number of points, drawn from the SAME per-axis ranges
    bs = [p[0] for p in uniq]; cs = [p[1] for p in uniq]
    blo, bhi, clo, chi = min(bs), max(bs), min(cs), max(cs)
    conn_hits = 0; fills = []; comps = []
    for _ in range(trials):
        s = set()
        while len(s) < len(uniq): s.add((rng.randint(blo, bhi), rng.randint(clo, chi)))
        s = sorted(s)
        ok, _ = connected(s)
        conn_hits += ok
        comps.append(components(s))
        f_, _b = fill_fraction(s); fills.append(f_)
    return {'N': N, 'n_five_limit': len(tr), 'transitions': tr,
            'distinct_points': len(uniq), 'points': [list(p) for p in uniq],
            'connected': conn, 'n_components': ncomp,
            'b_range': [blo, bhi], 'c_range': [clo, chi],
            'fill_fraction': round(fill, 4), 'bounding_box': box,
            'pitch_classes_mod12': dict(sorted(pcs.items())),
            'n_distinct_pc12': len(pcs),
            'control_connected_rate': round(conn_hits / trials, 4),
            'control_mean_components': round(sum(comps) / len(comps), 3),
            'control_mean_fill': round(sum(fills) / len(fills), 4),
            'compactness_enrichment': round(fill / (sum(fills) / len(fills)), 4)}
if __name__ == '__main__':
    r = run(30, 20000)
    json.dump(r, open(sys.argv[1], 'w'), indent=1)
    print('5-limit transitions', r['n_five_limit'], 'distinct (b,c)', r['distinct_points'])
    print('connected', r['connected'], 'components', r['n_components'], '(control mean', r['control_mean_components'], ')')
    print('fill', r['fill_fraction'], 'control', r['control_mean_fill'], 'enrichment', r['compactness_enrichment'])
    print('pitch classes mod 12 hit:', r['n_distinct_pc12'], r['pitch_classes_mod12'])
