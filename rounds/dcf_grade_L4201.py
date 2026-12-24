"""dcf_grade_L4201.py - grader for L4201. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
r1 = all(r['closed_form_matches'] for r in d['R1_closed_form'])
r2 = d['R2_disagreements'] == 0
r3 = all(r['deviation_law_holds'] and sorted(r['deviations']) == [-r['n'], 0, r['n']] for r in d['R3_deviation_law'])
r4 = d['R2_constant_not_M'] == 0
res = [('R1', r1, f"{sum(1 for r in d['R1_closed_form'] if r['closed_form_matches'])}/{len(d['R1_closed_form'])} orders match the closed form"),
       ('R2', r2, f"direction-rule disagreements = {d['R2_disagreements']} over {d['R2_cases']} (order, direction) cases"),
       ('R3', r3, f"{sum(1 for r in d['R3_deviation_law'] if r['deviation_law_holds'])}/{len(d['R3_deviation_law'])} orders divisible by 3 obey the -n,0,+n law"),
       ('R4', r4, f"constant sums that are not M = {d['R2_constant_not_M']}")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
