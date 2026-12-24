"""dcf_grade_L4205.py - grader for L4205. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
dl = [x for x in d if x['mat'] == [1, 1, 1, 2]]
s1 = all(x['pairs'] == x['phi2'] and x['lines_eq_phi'] for x in dl)
s2 = all(x['diag_11_constant'] == x['gcd_n_6_is_1'] and x['antidiag_constant'] is False for x in dl)
s3 = all(x['agree'] for x in d)
s4 = all(x['pairs'] == x['phi2'] for x in d if x['gcd_det_n'] == 1)
res = [('S1', s1, f"{sum(1 for x in dl if x['pairs']==x['phi2'] and x['lines_eq_phi'])}/{len(dl)} de la Loubere orders: pairs = phi^2 and lines = phi"),
       ('S2', s2, f"{sum(1 for x in dl if x['diag_11_constant']==x['gcd_n_6_is_1'] and x['antidiag_constant'] is False)}/{len(dl)} orders: (1,1) constant iff gcd(n,6)=1, (1,-1) never"),
       ('S3', s3, f"disagreements with the closed form = {sum(1 for x in d if not x['agree'])} over {len(d)} (matrix, order) cases"),
       ('S4', s4, f"{sum(1 for x in d if x['gcd_det_n']==1 and x['pairs']==x['phi2'])}/{sum(1 for x in d if x['gcd_det_n']==1)} coprime-determinant cases give exactly phi^2")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
