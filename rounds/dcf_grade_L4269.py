"""dcf_grade_L4269.py - grader for L4269. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
x1 = d['in_bound_violations'] == 0
x2 = d['out_of_bound_violations'] > 0
x3 = d['k2_w3_violations_p_ge_500'] > 0 and d['k2_w3_violations_p_lt_500'] == 0
res = [('X1', x1, f"in-bound violations {d['in_bound_violations']} over {d['in_bound_pairs']} pairs with 10^w > k*p"),
       ('X2', x2, f"out-of-bound violations {d['out_of_bound_violations']} over {d['out_of_bound_pairs']} pairs"),
       ('X3', x3, f"k=2 w=3 violations: p<500 -> {d['k2_w3_violations_p_lt_500']}, p>=500 -> {d['k2_w3_violations_p_ge_500']}")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
print('by k:', json.dumps(d['by_k']))
