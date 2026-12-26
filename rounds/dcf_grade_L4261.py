"""dcf_grade_L4261.py - grader for L4261. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
r1 = d['closed120']
r2 = d['n_without_phi'] == 24 and d['n_with_phi'] == 96 and d['closed24']
r3 = d['faces'] == 1200 and d['cells'] == 600 and d['euler_V_E_F_C'] == 0
r4 = not d['j_any_divisible']
res = [('R1', r1, f"120 vertices closed under quaternion multiplication: {d['closed120']}"),
       ('R2', r2, f"phi-free {d['n_without_phi']} (want 24), with-phi {d['n_with_phi']} (want 96), 24 closed: {d['closed24']}"),
       ('R3', r3, f"V={d['V']} E={d['edges']} F={d['faces']} C={d['cells']}, V-E+F-C={d['euler_V_E_F_C']}"),
       ('R4', r4, f"196884 = {d['j_factorisation']}; divisible by 24/60/120/240: {d['j_divisible_by']}")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
