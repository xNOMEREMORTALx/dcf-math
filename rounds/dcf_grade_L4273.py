"""dcf_grade_L4273.py - grader for L4273. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
y1 = d['in_bound_violations'] == 0
y2 = d['out_violations'] > 0
b4 = d['base4']
y3 = b4 is not None and b4['inv'] == 0 and b4['outv'] > 0
res = [('Y1', y1, f"in-bound violations {d['in_bound_violations']} over {d['in_bound_pairs']} pairs across {len(d['bases'])} bases"),
       ('Y2', y2, f"out-of-bound violations {d['out_violations']} over {d['out_pairs']} pairs"),
       ('Y3', y3, f"base 4: {b4}")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
print('by base:', json.dumps(d['by_base']))
