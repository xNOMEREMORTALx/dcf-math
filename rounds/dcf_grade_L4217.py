"""dcf_grade_L4217.py - grader for L4217. Reads only the raw harness output."""
import sys, json
from math import gcd
d = json.load(open(sys.argv[1]))
y1 = all((r['invariants'] == [1, e['m'] ** 2] if r['gcd'] == 1 else (r['invariants'] == [e['m'], e['m']] if r['c'] == 0 else True))
         for e in d['Y1_twist'] for r in e['by_c'])
y2 = all((r['n_cube_roots'] == 2) if r['m_mod_3'] == 1 else (r['n_cube_roots'] == 0) for r in d['Y2_cube_roots'])
y3 = all(r['free'] == 0 for r in d['Y3_involutions'])
y4 = len(d['Y4_klein_121']) == 0
y5 = any(r['chi'] == 0 and r['boundary_circles'] == 1 for r in d['Y5_mobius'])
res = [('Y1', y1, f"{len(d['Y1_twist'])} orders: twist with gcd(c,m)=1 gives cyclic Z/m^2, c=0 gives (Z/m)^2"),
       ('Y2', y2, f"{sum(1 for r in d['Y2_cube_roots'] if (r['n_cube_roots']==2)==(r['m_mod_3']==1))}/{len(d['Y2_cube_roots'])} orders: cube roots exist iff m = 1 mod 3"),
       ('Y3', y3, f"free involutions found = {sum(r['free'] for r in d['Y3_involutions'])} over {len(d['Y3_involutions'])} odd orders"),
       ('Y4', y4, f"Klein bottles with exactly 121 degree-6 cells found = {len(d['Y4_klein_121'])}"),
       ('Y5', y5, f"Mobius strips with chi=0 and one boundary circle = {sum(1 for r in d['Y5_mobius'] if r['chi']==0 and r['boundary_circles']==1)} of {len(d['Y5_mobius'])} sizes")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
