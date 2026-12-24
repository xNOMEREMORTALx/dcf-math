"""dcf_grade_L4209.py - grader for L4209. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
u1 = all(x['is_perm'] == x['coprime'] for x in d['U1'])
u2 = all(x['all_two'] for x in d['U2'])
u3 = all(x['found'] is None for x in d['U3'])
u4 = all(x['found_diag'] is None and x['found_anti'] is None for x in d['U4'])
u5 = all(x['found'] is not None for x in d['U5'])
u6 = all(x['is_the_two_diagonals'] for x in d['U6'])
res = [('U1', u1, f"{sum(1 for x in d['U1'] if x['is_perm']==x['coprime'])}/{len(d['U1'])} cases: permutation iff gcd(D,n)=1"),
       ('U2', u2, f"{sum(1 for x in d['U2'] if x['all_two'])}/{len(d['U2'])} unit-determinant cases exclude exactly 2 points per prime"),
       ('U3', u3, f"{sum(1 for x in d['U3'] if x['found'] is None)}/{len(d['U3'])} even orders admit NO rows+columns construction"),
       ('U4', u4, f"{sum(1 for x in d['U4'] if x['found_diag'] is None and x['found_anti'] is None)}/{len(d['U4'])} orders divisible by 3 admit NO rows+columns+diagonal construction"),
       ('U5', u5, f"{sum(1 for x in d['U5'] if x['found'] is not None)}/{len(d['U5'])} orders coprime to 6 admit a fully pandiagonal construction"),
       ('U6', u6, f"{sum(1 for x in d['U6'] if x['is_the_two_diagonals'])}/{len(d['U6'])} orders: de la Loubere excludes exactly the two diagonals mod 3")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
