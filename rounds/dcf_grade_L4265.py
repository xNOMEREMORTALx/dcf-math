"""dcf_grade_L4265.py - grader for L4265. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
v1 = d['total_violations'] == 0
v2 = d['nfr_violations'] == 0
v3 = d['no_dlog_pairs'] == 0
res = [('V1', v1, f"{d['total_violations']} violations over {d['total_pairs']} window pairs in {d['cases']} (prime, k) cases"),
       ('V2', v2, f"non-full-reptend: {d['nfr_violations']} violations over {d['nfr_pairs']} pairs in {d['non_full_reptend_cases']} cases"),
       ('V3', v3, f"cases where k has no discrete log: {d['no_dlog_cases']}, clean pairs found there: {d['no_dlog_pairs']} (want 0)")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
print('by multiplier:', d['by_k'])
