"""dcf_grade_L4181.py - grader for L4181. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1])); A = d['partA']; B = d['partB']
res = [('G1', A['G1'] == 0, f"violations={A['G1']} over {A['cases']} base-b cases"),
       ('G2', A['G2'] == 0, f"violations={A['G2']}"),
       ('G3', A['G3'] == 0, f"violations={A['G3']}"),
       ('G4', A['G4'] == 0, f"violations={A['G4']}"),
       ('G5', B['G5_violations'] == 0, f"violations={B['G5_violations']} over {B['cases']} block cases")]
e = B['G6_73_137']
res.append(('G6', e['div_but_gcd_gt1'] == 0 and e['notdiv_but_gcd_1'] == 0,
            f"8|L cases={e['checked']}, divisible-but-gcd>1={e['div_but_gcd_gt1']}, notdivisible-but-gcd=1={e['notdiv_but_gcd_1']}"))
z, z0, z2 = B['share_zero'], B['share_zero_c0mod4'], B['share_zero_c2mod4']
res.append(('G7', (0.20 <= z <= 0.45) and (z0 - z2 >= 0.15),
            f"share S=0 is {z}; c=0 mod 4: {z0} vs c=2 mod 4: {z2}, gap {round(z0 - z2, 4)}"))
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
