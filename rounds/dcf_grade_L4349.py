"""dcf_grade_L4349.py - grader for L4349 (see PREREGISTERED_L4349_pi_curiosity_baselines.txt).
Gary NOMEREMORTAL Mason. MIT. Usage: python3 -I dcf_grade_L4349.py rounds_out/L4349_tool_output.json"""
import sys, json, math
import numpy as np

d = json.load(open(sys.argv[1]))
g1 = d['gate_two_precisions_agree'] is True
g2 = all(v < 27.88 for v in d['chi2_first10000'].values())   # chi-square df 9, p = 0.001
print('G1 two precisions agree:', g1)
print('G2 digit frequencies (chi2 < 27.88, df 9):', g2, {k: round(v, 2) for k, v in d['chi2_first10000'].items()})
if not (g1 and g2):
    print('QUALITY GATE FAILED -> round VOID'); sys.exit(0)

null = np.array(d['B1_null_tri_all'])
def two_sided(x):
    lo = np.mean(null <= x); hi = np.mean(null >= x)
    return min(1.0, 2 * min(lo, hi))
obs = {k: v['tri_hits'] for k, v in d['B1_observed'].items()}
p = {k: two_sided(v) for k, v in obs.items()}
print('\nB1 triangular targets reachable: %d; null mean hits %.2f; null 99%% range %s' % (d['n_triangular_targets'], d['B1_null_tri_mean'], d['B1_null_tri'][0::4]))
for k in obs: print('  %-6s hits %3d  two-sided MC p = %.4f  Genesis-set hits %s  k(2701) = %s' % (k, obs[k], p[k], d['B1_observed'][k]['gen_hits'], d['B1_observed'][k]['k_of_2701']))
gen_total = sum(len(v['gen_hits']) for v in d['B1_observed'].values())
mu_gen = 6 * d['B1_null_gen_mean']
def pois_upper(k, mu):
    s, t = 0.0, math.exp(-mu)
    for i in range(k): s += t; t *= mu / (i + 1)
    return 1 - s
pg = pois_upper(gen_total, mu_gen)
mu2 = d['B2_expected']; h2 = d['B2_hits']
z2 = (h2 - mu2) / math.sqrt(mu2 * (1 - d['B2_list_size'] / 1000))
T = [
    ('Q1', p['pi'] >= 0.01, 'pi triangular hits %d, two-sided MC p = %.4f; need p >= 0.01' % (obs['pi'], p['pi'])),
    ('Q2', all(p[k] >= 0.01 / 5 for k in obs if k != 'pi'), 'other five constants, min p = %.4f; need each >= 0.002' % min(p[k] for k in obs if k != 'pi')),
    ('Q3', pg >= 0.01, 'Genesis 1:1 set hits over 6 constants = %d, null mean %.3f, P(X >= obs) = %.4f; need >= 0.01' % (gen_total, mu_gen, pg)),
    ('Q4', abs(z2) < 2.576, 'pi/phi/e triples on the frozen %d-number list: %d hits, expected %.1f, z = %+.2f; need |z| < 2.576' % (d['B2_list_size'], h2, mu2, z2)),
    ('Q5', d['B2_pos338'] == 503, 'triple at position 338 = %d (control: the A4008 observation, need 503)' % d['B2_pos338']),
]
print()
for q, ok, msg in T: print('%s: %s -> %s' % (q, msg, 'PASS' if ok else 'FAIL'))
print('TOTAL %d of 5' % sum(ok for _, ok, _ in T))
