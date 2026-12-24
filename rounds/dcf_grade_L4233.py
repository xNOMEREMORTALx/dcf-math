"""dcf_grade_L4233.py - grader for L4233. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
nf = len(d['fits'])
f1 = nf > 0 and d['linear_beaten'] / nf >= 0.70
ns = len(d['sync'])
f2 = ns > 0 and d['sync_ok'] / ns >= 0.70
f3 = d['duration_min'] is not None and d['duration_max'] <= 3 * max(1, d['duration_min'])
res = [('F1', f1, f"linear beaten in {d['linear_beaten']}/{nf} fitted components = {d['linear_beaten']/nf if nf else 0:.3f}; best-model counts {d['best_counts']}"),
       ('F2', f2, f"{d['sync_ok']}/{ns} multi-component transitions synchronised within 2 frames"),
       ('F3', f3, f"durations {d['duration_min']}-{d['duration_max']}, mean {d['duration_mean']}")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
print(f"[recorded, not graded] selection-rule violations: {len(d['selection_violations'])} of {d['n_steps']} steps")
