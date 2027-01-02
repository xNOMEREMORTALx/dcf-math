"""dcf_grade_L4341.py - grader for L4341 (see PREREGISTERED_L4341_phi_pi_5predictors.txt).
Gary NOMEREMORTAL Mason. MIT. Usage: python3 -I dcf_grade_L4341.py rounds_out/L4341_tool_output.json"""
import sys, json, math

SRC = [5, 9, 11, 32, 49, 52, 62, 91, 110, 131, 132, 134, 142, 144, 159, 173, 178, 179, 180, 192, 211, 214, 226, 241, 253, 257]
d = json.load(open(sys.argv[1]))

def pois_tail(k, mu):
    """P(X >= k) for X ~ Poisson(mu)."""
    if k <= 0: return 1.0
    if mu == 0: return 0.0
    s, t = 0.0, math.exp(-mu)
    for i in range(k):
        s += t; t *= mu / (i + 1)
    return max(0.0, 1.0 - s)

g1 = d['gate_G1_two_precisions_agree'] is True
g2 = d['gate_G2_positions_to_257'] == SRC
g3 = d['n_test'] >= 4500
print('G1 two precisions agree:', g1)
print('G2 positions to 257 equal the source list:', g2)
print('G3 n_test = %d (need >= 4500):' % d['n_test'], g3)
if not (g1 and g2 and g3):
    print('QUALITY GATE FAILED -> round VOID'); sys.exit(0)

R = d['predictors']
print()
print('pred  exact  null_mean  one-sided p   forward  fwd_rate  win_rate')
pv = {}
for k in 'ABCDE':
    r = R[k]; pv[k] = pois_tail(r['exact_hits'], r['null_mean'])
    fr = r['fwd_hits'] / r['forward'] if r['forward'] else float('nan')
    wr = r['win_hits'] / r['forward'] if r['forward'] else float('nan')
    print('  %s   %5d  %9.3f  %11.4g   %7d  %8.4f  %8.4f' % (k, r['exact_hits'], r['null_mean'], pv[k], r['forward'], fr, wr))
print()
A, C, E = R['A'], R['C'], R['E']
rA = A['fwd_hits'] / A['forward']; rC = C['fwd_hits'] / C['forward']; rE = E['win_hits'] / E['forward']
T = [
    ('Q1', all(pv[k] >= 0.002 for k in 'ABCDE'), 'no predictor beats chance on exact next-5 (min p = %.4g; need all >= 0.002)' % min(pv.values())),
    ('Q2', R['B']['exact_hits'] == 0 and R['D']['exact_hits'] == 0, 'B and D exact hits = %d, %d (need 0, 0)' % (R['B']['exact_hits'], R['D']['exact_hits'])),
    ('Q3', 0.088 <= rA <= 0.112, 'A forward digit-5 rate = %.4f (need 0.088-0.112)' % rA),
    ('Q4', 0.088 <= rC <= 0.112, 'C forward digit-5 rate = %.4f (need 0.088-0.112)' % rC),
    ('Q5', 0.666 <= rE <= 0.706, 'E +/-5 window rate = %.4f (need 0.666-0.706)' % rE),
]
for q, ok, msg in T: print('%s: %s -> %s' % (q, msg, 'PASS' if ok else 'FAIL'))
print('TOTAL %d of 5' % sum(ok for _, ok, _ in T))
