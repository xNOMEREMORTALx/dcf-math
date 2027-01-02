"""dcf_quar5_L4341.py - L4341 harness: 2024 phi/pi "next 5 in pi" predictors on held-out digits.
Gary NOMEREMORTAL Mason. MIT. Usage: python3 -I dcf_quar5_L4341.py OUT.json
Convention B: position 1 = the integer digit 3. Writes raw per-predictor results; grading is separate."""
import sys, json, math
import mpmath

LO, HI = 1001, 50000
PHI = (1 + mpmath.sqrt(5)) / 2

def pi_digits(n):
    mpmath.mp.dps = n + 30
    s = mpmath.nstr(mpmath.pi, n + 10, strip_zeros=False).replace('.', '')
    return s[:n]          # s[0] is '3' = convention-B position 1

def preds(p):
    mpmath.mp.dps = 60
    P, PI, R = PHI, mpmath.pi, mpmath.mpf(384) / 89
    return {
        'A': int(mpmath.floor(p * P * R)),
        'B': int(mpmath.floor(p * P ** 2 * PI)) % 384,
        'C': int(mpmath.floor(mpmath.floor(p * P * PI) * R)),
        'D': int(mpmath.floor(p * P)) % 384,
        'E': int(mpmath.floor(mpmath.floor(p * P ** 3) * R)),
    }

def main(out):
    mpmath.mp.dps = 60
    qmax = max(preds(HI).values()) + 100
    need = max(qmax, HI) + 200
    s1 = pi_digits(need)
    s2 = pi_digits(need + 500)[:need]
    g1 = (s1 == s2)
    fives = [i + 1 for i, c in enumerate(s1) if c == '5']
    g2_list = [p for p in fives if p <= 257]
    nxt = {}
    j = 0
    for k in range(len(fives) - 1):
        nxt[fives[k]] = fives[k + 1]
    test = [p for p in fives if LO <= p <= HI]
    R = {}
    for name in 'ABCDE':
        R[name] = {'exact_hits': 0, 'null_mean': 0.0, 'null_var': 0.0, 'forward': 0, 'fwd_hits': 0, 'win_hits': 0}
    for p in test:
        q = preds(p)
        for name, v in q.items():
            r = R[name]
            pr = (0.9 ** (v - p - 1)) * 0.1 if v > p else 0.0
            r['null_mean'] += pr; r['null_var'] += pr * (1 - pr)
            if v == nxt.get(p): r['exact_hits'] += 1
            if v > p:
                r['forward'] += 1
                if s1[v - 1] == '5': r['fwd_hits'] += 1
                if '5' in s1[max(0, v - 6):v + 5]: r['win_hits'] += 1
    res = {'round': 'L4341', 'lo': LO, 'hi': HI, 'digits_computed': need, 'gate_G1_two_precisions_agree': g1,
           'gate_G2_positions_to_257': g2_list, 'n_test': len(test), 'predictors': R,
           'mpmath_backend': mpmath.libmp.BACKEND}
    json.dump(res, open(out, 'w'), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != 'gate_G2_positions_to_257'}, indent=1))

if __name__ == '__main__':
    main(sys.argv[1])
