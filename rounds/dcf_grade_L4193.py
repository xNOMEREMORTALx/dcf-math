"""dcf_grade_L4193.py - grader for L4193. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
A = d['A_inert_primes']
p1 = all(r['V'] == r['m'] ** 2 and r['E'] == 3 * r['m'] ** 2 and r['F'] == 2 * r['m'] ** 2
         and r['all_degree_6'] and r['chi'] == 0 and r['log2_gsd'] == 2 for r in A)
B = d['B_split_primes']
p2 = all(r['n_cube_roots'] == 2 and r['sum_zero'] for r in B)
C = d['C_vanishing']
p4 = C['P4_prime_noncomplementary'] == 0
p6 = C['P6_share'] is not None and 0.70 <= C['P6_share'] <= 1.00
D = d['D_orbital_lobes']
p7 = all(r['lobes'] == r['predicted_2m'] for r in D)
res = [('P1', p1, f"{sum(1 for r in A if r['all_degree_6'] and r['chi']==0 and r['log2_gsd']==2)}/{len(A)} inert primes give degree-6 chi-0 genus-1 tori"),
       ('P2', p2, f"{sum(1 for r in B if r['n_cube_roots']==2 and r['sum_zero'])}/{len(B)} split primes give 2 cube roots with 1+t+t^2=0"),
       ('P4', p4, f"prime non-complementary vanishings = {C['P4_prime_noncomplementary']} (of {C['prime_vanishings']} prime vanishings, {C['cases']} cases)"),
       ('P6', p6, f"divisor explains {C['P6_share']} of {C['composite_noncomplementary']} composite non-complementary vanishings"),
       ('P7', p7, f"{sum(1 for r in D if r['lobes']==r['predicted_2m'])}/{len(D)} real harmonics give exactly 2m equatorial lobes")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
