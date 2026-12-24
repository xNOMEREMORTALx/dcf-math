"""dcf_grade_L4189.py - grader for L4189. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
res = [('K1', d['K1_identity_violations'] == 0, f"identity violations={d['K1_identity_violations']} over {d['cases']} cases"),
       ('K2', d['K2_vanish_disagreements'] == 0, f"S=0 vs T=0 disagreements={d['K2_vanish_disagreements']}"),
       ('K3', d['K3_master_violations'] == 0, f"master-law violations={d['K3_master_violations']} over {d['K3_master_cases']} cases in bases 2..16"),
       ('K4', 0.20 <= d['K4_share_zero'] <= 0.42, f"share S=0 is {d['K4_share_zero']} over {d['cases']} cases"),
       ('K5', 0.35 <= d['K5_share_explained'] <= 0.68, f"complementation explains {d['K5_share_explained']} of the {d['K4_zero_count']} vanishing cases"),
       ('K6', d['K6_L4181_violations'] == 0, f"L4181 disagreements={d['K6_L4181_violations']}")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
