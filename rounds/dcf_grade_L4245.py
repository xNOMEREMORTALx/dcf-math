"""dcf_grade_L4245.py - grader for L4245. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
j1 = d['distinct_points'] <= 30
j2 = d['n_components'] == 1
j3 = 0.7 <= d['compactness_enrichment'] <= 1.4
j4 = d['n_distinct_pc12'] >= 8
res = [('J1', j1, f"{d['distinct_points']} distinct (b,c) points from {d['n_five_limit']} transitions"),
       ('J2', j2, f"components = {d['n_components']} (control mean {d['control_mean_components']}, control connected rate {d['control_connected_rate']})"),
       ('J3', j3, f"fill {d['fill_fraction']} vs matched control {d['control_mean_fill']} -> enrichment {d['compactness_enrichment']}"),
       ('J4', j4, f"{d['n_distinct_pc12']} of 12 pitch classes hit: {d['pitch_classes_mod12']}")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
