"""dcf_grade_L4173.py - grader for L4173. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
n1 = d['N1_violations'] == 0
n2 = all(c == f for c, f in d['N2_odd']) and all(c > f for c, f in d['N2_even']) and len(d['N2_odd']) + len(d['N2_even']) == 11
n3 = d['double_objects'] == 4 and d['double_verlinde_all_nonneg_int'] and d['double_S_unitary']
n4 = all(float(x).is_integer() for x in d['genus_dims']) and [int(x) for x in d['genus_dims'][:4]] == [2, 5, 15, 50] and len(d['genus_dims']) == 6
n5 = d['c60_solvable'] and d['c60_rank'] == 31 and d['c60_nullity'] == 59
n6 = all(r == 29 and nu == 61 for r, nu in d['nanotorus_30'])
for k, v, why in [('N1', n1, f"violations={d['N1_violations']}"), ('N2', n2, f"odd={d['N2_odd']} even={d['N2_even']}"),
                  ('N3', n3, f"objects={d['double_objects']} verlinde={d['double_verlinde_all_nonneg_int']} unitary={d['double_S_unitary']}"),
                  ('N4', n4, f"dims={d['genus_dims']}"), ('N5', n5, f"solvable={d['c60_solvable']} rank={d['c60_rank']} nullity={d['c60_nullity']}"),
                  ('N6', n6, f"pairs={len(d['nanotorus_30'])} distinct={sorted(set(map(tuple,d['nanotorus_30'])))}")]:
    print(f"{k}: {why} -> {'PASS' if v else 'FAIL'}")
print(f"TOTAL {sum([n1,n2,n3,n4,n5,n6])} of 6")
