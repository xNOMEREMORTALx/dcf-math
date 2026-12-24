"""dcf_grade_L4185.py - grader for L4185. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
res = [('H1', d['H1_violations'] == 0, f"violations={d['H1_violations']} over {d['cases']} cases"),
       ('H2', d['H2_disagreements'] == 0, f"disagreements={d['H2_disagreements']} over {d['H2_special_checked']} checks"),
       ('H3', 0.005 <= d['H3_share_W_zero'] <= 0.12, f"share W=0 when gcd>1 is {d['H3_share_W_zero']} over {d['H3_hypothesis_fails_cases']} cases")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
