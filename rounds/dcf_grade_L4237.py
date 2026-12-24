"""dcf_grade_L4237.py - grader for L4237. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
g1 = d['animation_wins'] > d['physical_wins']
mr = d['mean_best_residual']
g2 = mr is not None and len(d['phys_gaps']) > 0 and all(g < mr for g in d['phys_gaps'])
g3 = d['E43_corr'] is not None and d['E43_corr'] >= 0.30
res = [('G1', g1, f"animation wins {d['animation_wins']}, physical {d['physical_wins']}, linear {d['linear_wins']} over {d['n_transitions_with_dn']} n-changing transitions; counts {d['best_counts']}"),
       ('G2', g2, f"physical-model gaps {d['phys_gaps']} vs mean best residual {mr}"),
       ('G3', g3, f"duration-vs-distance correlation {d['E43_corr']}")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
