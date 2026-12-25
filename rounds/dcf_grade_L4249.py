"""dcf_grade_L4249.py - grader for L4249. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
R = {x['base']: x for x in d['results']}
l1 = abs(R[10]['observed_density'] - d['artin_constant']) <= 0.004
non_pp = [b for b in (2, 3, 5, 6, 7, 10, 11, 13)]
l2 = all(R[b]['abs_error'] <= 0.004 for b in non_pp)
l3 = (R[10]['observed_density'] - R[5]['observed_density']) >= 0.010
l4 = R[4]['full_reptend'] == 0 and R[9]['full_reptend'] == 0
res = [('L1', l1, f"base 10 density {R[10]['observed_density']} vs Artin {d['artin_constant']:.6f}, error {R[10]['abs_error']}"),
       ('L2', l2, "max error over the 8 non-perfect-power bases = " + str(max(R[b]['abs_error'] for b in non_pp))),
       ('L3', l3, f"base 10 {R[10]['observed_density']} minus base 5 {R[5]['observed_density']} = {R[10]['observed_density']-R[5]['observed_density']:.6f}"),
       ('L4', l4, f"base 4 count {R[4]['full_reptend']}, base 9 count {R[9]['full_reptend']}")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
