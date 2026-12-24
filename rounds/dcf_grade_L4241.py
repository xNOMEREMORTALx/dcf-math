"""dcf_grade_L4241.py - grader for L4241. Reads only the raw harness output."""
import sys, json
d = json.load(open(sys.argv[1]))
top3 = list(d['H3_spoiling_primes'].keys())[:3]
h3 = [int(x) for x in top3] == [7, 11, 13]
h4 = d['H4_enrichment'] is not None and 0.6 <= d['H4_enrichment'] <= 1.6
h5 = d['H5_lyman_11']['fraction'] == '120/121' and d['H5_lyman_11']['five_limit'] is False
h6 = d['H6_unit_invariant'] and abs(d['H6_ratio_nm'] - d['H6_exact_ratio']) < 1e-9
h7 = d['H7_mean_frac_dev'] >= 0.20
res = [('H1', d['H1_all_exact'], f"all {d['n_transitions']} wavenumbers equal (n2-n1)(n2+n1)/(n1n2)^2"),
       ('H2', d['H2_criterion_agrees'], "5-limit iff n1, n2, n2-n1, n2+n1 all 5-smooth"),
       ('H3', h3, f"top spoiling primes {top3} (counts {list(d['H3_spoiling_primes'].values())[:3]})"),
       ('H4', h4, f"enrichment {d['H4_enrichment']} (observed {d['H4_observed_rate']} vs base {d['H4_base_rate']})"),
       ('H5', h5, f"n=1->11 line is {d['H5_lyman_11']['fraction']}, 5-limit {d['H5_lyman_11']['five_limit']}"),
       ('H6', h6, f"ratio in nm {d['H6_ratio_nm']:.12f} = in angstrom = exact {d['H6_exact_ratio']:.12f}"),
       ('H7', h7, f"DNA mean fractional deviation from integer multiples of a0 = {d['H7_mean_frac_dev']} (chance 0.25)")]
g = 0
for k, ok, why in res:
    print(f"{k}: {why} -> {'PASS' if ok else 'FAIL'}"); g += ok
print(f"TOTAL {g} of {len(res)}")
