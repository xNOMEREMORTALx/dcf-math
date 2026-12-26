"""dcf_grade_L4253.py - grader for L4253. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
m1 = d['M1_closed_form_exact']
m2 = d['M2_all_equal']
m3 = not d['M3_ising_any_divisible_by_5']
m4 = d['M4_ising_formula_exact']
res = [('M1', m1, f"closed form exact over {d['G']} genera; mismatches {d['M1_mismatches']}"),
       ('M2', m2, f"phi-identity equals the recurrence for all {len(d['M2_identity'])} values of k"),
       ('M3', m3, f"Ising dims divisible by 5: {d['M3_ising_count_div5']} of {d['G']} (want 0); first dims {d['M3_ising_dims'][:6]}"),
       ('M4', m4, f"Ising closed form 2*4^(g-1)+2^(g-1) exact: {d['M4_ising_formula_exact']}")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
