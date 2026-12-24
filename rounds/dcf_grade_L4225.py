"""dcf_grade_L4225.py - grader for L4225. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
c1 = d['C1_plate']['panels_in_plate'] == 30 and d['C1_plate']['121_is_square_pyramidal'] is False
c2 = all(int(v) == int(k) ** 2 for k, v in d['C2_shell'].items())
c3 = all(x['L_values'] == list(range(x['n'])) and x['equals_n_squared'] and x['weight_pairs'] == x['n'] ** 2
         for x in d['C3_so4'])
c6 = all(x['density_phi_independent'] and x['density_equal_for_plus_minus_m'] and x['current_reverses']
         and ((x['m'] == 0) == (x['j_phi'] == 0.0)) for x in d['C6_current'])
c7 = all(x['lobes'] == x['predicted_2m'] for x in d['C7_lobes'])
res = [('C1', c1, f"plate holds {d['C1_plate']['panels_in_plate']} panels; 121 square pyramidal: {d['C1_plate']['121_is_square_pyramidal']}"),
       ('C2', c2, f"{len(d['C2_shell'])} shells: states = n^2, shell 11 = {d['C2_shell']['11']}"),
       ('C3', c3, f"{sum(1 for x in d['C3_so4'] if x['equals_n_squared'])}/{len(d['C3_so4'])} shells: (j,j) gives l=0..n-1, dim n^2, n^2 weight pairs"),
       ('C6', c6, f"{sum(1 for x in d['C6_current'] if x['current_reverses'])}/{len(d['C6_current'])} states: density phi-independent, current reverses with m"),
       ('C7', c7, f"{sum(1 for x in d['C7_lobes'] if x['lobes']==x['predicted_2m'])}/{len(d['C7_lobes'])} harmonics give exactly 2m lobes")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
