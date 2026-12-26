"""dcf_grade_L4257.py - grader for L4257. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))['results']
odd = [x for x in d if x['n'] % 2]; even = [x for x in d if x['n'] % 2 == 0]
n1 = all(x['surfaces_equals_f'] for x in odd)
n2 = all(x['surfaces_equals_f'] for x in even)
n3 = all(x['gsd4'] > x['surfaces'] for x in even) and all(x['gsd4'] == x['surfaces'] for x in odd)
n4 = all(x['excess_gsd4_not_surface'] == sum(x['excess_reasons'].values()) for x in d)
res = [('N1', n1, f"{sum(1 for x in odd if x['surfaces_equals_f'])}/{len(odd)} odd n: surface count == f(n)"),
       ('N2', n2, f"{sum(1 for x in even if x['surfaces_equals_f'])}/{len(even)} even n: surface count == f(n)"),
       ('N3', n3, f"even n with gsd4 > surfaces: {sum(1 for x in even if x['gsd4']>x['surfaces'])}/{len(even)}; odd n with gsd4 == surfaces: {sum(1 for x in odd if x['gsd4']==x['surfaces'])}/{len(odd)}"),
       ('N4', n4, f"excess fully accounted for in {sum(1 for x in d if x['excess_gsd4_not_surface']==sum(x['excess_reasons'].values()))}/{len(d)} orders")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
