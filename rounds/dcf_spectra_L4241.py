"""dcf_spectra_L4241.py - DCF L4241 harness: hydrogen spectral ratios as exact rationals, which are Tonnetz
(5-limit) representable, whether nm figures are unit-dependent, and whether DNA's canonical distances are
near-integer multiples of the Bohr radius. Gary NOMEREMORTAL Mason. MIT. Exact rationals throughout part A.
Includes the E44 separability guard: a model ranking is only reported when the spread clears the residual."""
import sys, json, random
from fractions import Fraction
def smooth(n, limit):
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        if p > limit: break
        while n % p == 0: n //= p
    return n == 1
def rough_part(n):
    m = n
    for p in (2, 3, 5):
        while m % p == 0: m //= p
    return m
def wn(n1, n2): return Fraction(1, n1 * n1) - Fraction(1, n2 * n2)
def separable(residuals, noise_floor):
    """E44 GUARD: return the best key only if the spread clears the noise floor, else None."""
    vals = [v for v in residuals.values() if v is not None]
    if not vals: return None, None
    spread = max(vals) - min(vals)
    best = min((k for k in residuals if residuals[k] is not None), key=lambda k: residuals[k])
    return (best if spread > noise_floor else None), round(spread, 6)
def run(N, trials, seed=20261224):
    rng = random.Random(seed)
    trans = []
    for n1 in range(1, N):
        for n2 in range(n1 + 1, N + 1):
            f = wn(n1, n2)
            exact_ok = (f == Fraction((n2 - n1) * (n2 + n1), (n1 * n2) ** 2))
            five = smooth(f.numerator, 5) and smooth(f.denominator, 5)
            parts_five = all(smooth(v, 5) for v in (n1, n2, n2 - n1, n2 + n1))
            trans.append({'n1': n1, 'n2': n2, 'num': f.numerator, 'den': f.denominator,
                          'exact_formula': exact_ok, 'five_limit': five, 'parts_five_smooth': parts_five,
                          'criterion_agrees': five == parts_five})
    spoil = {}
    for t in trans:
        if t['five_limit']: continue
        for v in (t['n1'], t['n2'], t['n2'] - t['n1'], t['n2'] + t['n1']):
            r = rough_part(v)
            if r > 1:
                for p in (7, 11, 13, 17, 19, 23, 29, 31):
                    if r % p == 0: spoil[p] = spoil.get(p, 0) + 1; break
    # base rate: four independent uniform draws from 1..2N, all 5-smooth
    hits = 0
    for _ in range(trials):
        if all(smooth(rng.randint(1, 2 * N), 5) for _ in range(4)): hits += 1
    base = hits / trials
    obs = sum(1 for t in trans if t['five_limit']) / len(trans)
    # named ratios, exact
    named = {}
    for (a, b, c, d, nm) in [(1, 3, 1, 2, 'Ly-beta / Ly-alpha'), (1, 4, 1, 2, 'Ly-gamma / Ly-alpha'),
                             (2, 4, 2, 3, 'Ba-beta / Ba-alpha'), (3, 4, 2, 3, 'Pa-alpha / Ba-alpha'),
                             (1, 2, 2, 3, 'Ly-alpha / Ba-alpha')]:
        r = wn(a, b) / wn(c, d)
        named[nm] = {'ratio': f'{r.numerator}/{r.denominator}',
                     'five_limit': smooth(r.numerator, 5) and smooth(r.denominator, 5),
                     'seven_limit': smooth(r.numerator, 7) and smooth(r.denominator, 7)}
    # H5: the n=11 Lyman line
    f11 = wn(1, 11)
    # H6: unit dependence. R_inf = 10973731.568160 /m
    R = 10973731.568160
    lam_m = {}
    for (a, b, nm) in [(1, 2, 'Ly-alpha'), (2, 3, 'Ba-alpha'), (1, 11, 'Ly n=11')]:
        lam = 1.0 / (R * float(wn(a, b)))
        lam_m[nm] = {'m': lam, 'nm': lam * 1e9, 'angstrom': lam * 1e10, 'micron': lam * 1e6}
    ratio_nm = lam_m['Ly-alpha']['nm'] / lam_m['Ba-alpha']['nm']
    ratio_A = lam_m['Ly-alpha']['angstrom'] / lam_m['Ba-alpha']['angstrom']
    exact_ratio = float(wn(2, 3) / wn(1, 2))
    # H7: DNA distances against the Bohr radius
    a0 = 0.52917721067   # angstrom
    dna = {'rise per base pair': 3.4, 'helix pitch': 34.0, 'helix diameter': 20.0,
           'base-pair width': 10.85, 'refined rise': 3.36, 'refined pitch': 33.5}
    devs = {}
    for k, v in dna.items():
        q = v / a0
        devs[k] = {'angstrom': v, 'multiples_of_a0': round(q, 4),
                   'nearest_int': round(q), 'frac_dev': round(abs(q - round(q)), 4)}
    mean_dev = sum(d['frac_dev'] for d in devs.values()) / len(devs)
    # chance baseline for |x - round(x)| of a uniform real is 0.25
    return {'N': N, 'n_transitions': len(trans),
            'H1_all_exact': all(t['exact_formula'] for t in trans),
            'H2_criterion_agrees': all(t['criterion_agrees'] for t in trans),
            'H3_five_limit_count': sum(1 for t in trans if t['five_limit']),
            'H3_spoiling_primes': dict(sorted(spoil.items(), key=lambda kv: -kv[1])),
            'H4_observed_rate': round(obs, 5), 'H4_base_rate': round(base, 5),
            'H4_enrichment': round(obs / base, 4) if base else None,
            'named_ratios': named,
            'H5_lyman_11': {'fraction': f'{f11.numerator}/{f11.denominator}',
                            'five_limit': smooth(f11.numerator, 5) and smooth(f11.denominator, 5),
                            'denominator_is_121': f11.denominator == 121},
            'H6_wavelengths': lam_m, 'H6_ratio_nm': ratio_nm, 'H6_ratio_angstrom': ratio_A,
            'H6_exact_ratio': exact_ratio,
            'H6_unit_invariant': abs(ratio_nm - ratio_A) < 1e-12,
            'H7_dna': devs, 'H7_mean_frac_dev': round(mean_dev, 4), 'H7_chance': 0.25}
if __name__ == '__main__':
    r = run(30, 200000)
    json.dump(r, open(sys.argv[1], 'w'), indent=1)
    print('transitions', r['n_transitions'], '5-limit', r['H3_five_limit_count'])
    print('spoiling primes', r['H3_spoiling_primes'])
    print('observed rate', r['H4_observed_rate'], 'base rate', r['H4_base_rate'], 'enrichment', r['H4_enrichment'])
    print('Lyman n=11:', r['H5_lyman_11'])
    print('DNA mean fractional deviation', r['H7_mean_frac_dev'], 'vs chance', r['H7_chance'])
