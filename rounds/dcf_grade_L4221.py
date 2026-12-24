"""dcf_grade_L4221.py - grader for L4221. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
PR = ['2', '3', '5', '7', '11', '13']
t = d['torus121']['dims']; k = d['klein121']['dims']
z1 = all(t[p] == 2 for p in PR)
z2 = k['2'] == 2 and all(k[p] == 1 for p in PR if p != '2')
z3 = z1 and z2
A = d['A6_tonnetz']; tori = [x for x in A if x['is_torus']]; nont = [x for x in A if not x['is_torus']]
z4 = len(tori) > 0 and all(x['dim3'] == 2 for x in tori) and len(nont) > 0 and not all(x['dim3'] == 2 for x in nont)
res = [('Z1', z1, f"torus121 dims by prime {t}"),
       ('Z2', z2, f"klein121 dims by prime {k}"),
       ('Z3', z3, "p = 2 is the unique prime failing to separate the two surfaces"),
       ('Z4', z4, f"{len(tori)} tori (F_3 dims {sorted(set(x['dim3'] for x in tori))}) vs {len(nont)} non-tori (F_3 dims {sorted(set(x['dim3'] for x in nont))})")]
g = 0
for kk, ok, why in res:
    print(f"{kk}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
