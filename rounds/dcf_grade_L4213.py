"""dcf_grade_L4213.py - grader for L4213. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
V1, V3, V4, V5 = d['V1'], d['V3'], d['V4'], d['V5']
v1 = all(x['complement'] and x['is_perm'] for x in V1)
v2 = all(x['centre'] == x['want_centre'] for x in V1)
v3 = all(x['is_perm'] and x['pandiagonal'] and x['complement'] and x['centre'] == x['want_centre'] for x in V3)
v4 = all(x['unique'] and x['centre_is_half'] for x in V4)
v5 = all(x['paired_with_correct_constants'] == x['cells'] for x in V5) and \
     any(x['paired_with_zero_constants'] < x['cells'] for x in V5)
exp = {11: 8 * 7 * 100, 13: 10 * 9 * 144}
got = {x['n']: x['n_matrices'] for x in V3 if x['n_matrices'] is not None}
v6 = all(got.get(k) == v for k, v in exp.items())
res = [('V1', v1, f"{sum(1 for x in V1 if x['complement'] and x['is_perm'])}/{len(V1)} cases: complement pairing and permutation"),
       ('V2', v2, f"{sum(1 for x in V1 if x['centre']==x['want_centre'])}/{len(V1)} cases: centre cell = (n^2+1)/2"),
       ('V3', v3, f"{sum(1 for x in V3 if x['is_perm'] and x['pandiagonal'] and x['complement'] and x['centre']==x['want_centre'])}/{len(V3)} orders: all four properties at once"),
       ('V4', v4, f"{sum(1 for x in V4 if x['unique'] and x['centre_is_half'])}/{len(V4)} orders: de la Loubere pairs about one centre of value (n^2+1)/2"),
       ('V5', v5, f"correct constants pair all cells in {sum(1 for x in V5 if x['paired_with_correct_constants']==x['cells'])}/{len(V5)} orders; zero constants did not"),
       ('V6', v6, f"matrix counts {got} against predicted {exp}")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
