"""dcf_artin_L4249.py - DCF L4249 harness: full reptend primes and Artin's constant - the one place the
Riemann/GRH news touches this project's decimal-period work. Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic.
A prime p is FULL REPTEND in base a when 1/p has period exactly p-1, i.e. a is a primitive root mod p.
Hooley (1967) proved Artin's primitive root conjecture ASSUMING GRH, so these densities are GRH-conditional."""
import sys, json
ARTIN = 0.3739558136192022880547280543464164151116
def sieve(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    i = 2
    while i * i <= n:
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
        i += 1
    return [i for i in range(n + 1) if s[i]]
def factor_set(m, small):
    fs = set()
    for q in small:
        if q * q > m: break
        while m % q == 0: fs.add(q); m //= q
    if m > 1: fs.add(m)
    return fs
def is_primitive_root(a, p, fs):
    if a % p == 0: return False
    for q in fs:
        if pow(a, (p - 1) // q, p) == 1: return False
    return True
def is_perfect_power(a):
    for e in range(2, 21):
        r = round(a ** (1.0 / e))
        for c in (r - 1, r, r + 1):
            if c > 1 and c ** e == a: return True
    return False
def squarefree_part(a):
    d = 1; m = a; p = 2
    while p * p <= m:
        e = 0
        while m % p == 0: m //= p; e += 1
        if e % 2: d *= p
        p += 1
    if m > 1: d *= m
    return d
def predicted_density(a):
    """Artin with the Heilbronn-Lehmer correction: if the squarefree part d of a has d = 1 (mod 4),
    multiply by (1 - prod_{q | d} 1/(q^2 - q - 1)). Perfect powers give 0."""
    if is_perfect_power(a): return 0.0, 'perfect power'
    d = squarefree_part(a)
    if d % 4 != 1: return ARTIN, 'no correction'
    prod = 1.0; m = d; q = 2
    qs = []
    while q * q <= m:
        if m % q == 0:
            qs.append(q)
            while m % q == 0: m //= q
        q += 1
    if m > 1: qs.append(m)
    for q in qs: prod *= 1.0 / (q * q - q - 1)
    return ARTIN * (1.0 - prod), f'corrected by (1 - prod 1/(q^2-q-1)) over q | {d}'
def run(limit, bases):
    primes = sieve(limit)
    small = sieve(int(limit ** 0.5) + 1)
    fsets = {}
    out = []
    for a in bases:
        cnt = 0; tot = 0
        for p in primes:
            if p <= 2 or a % p == 0: continue
            tot += 1
            if p not in fsets: fsets[p] = factor_set(p - 1, small)
            if is_primitive_root(a, p, fsets[p]): cnt += 1
        pred, why = predicted_density(a)
        out.append({'base': a, 'primes_tested': tot, 'full_reptend': cnt,
                    'observed_density': round(cnt / tot, 6) if tot else None,
                    'predicted_density': round(pred, 6), 'rule': why,
                    'abs_error': round(abs(cnt / tot - pred), 6) if tot else None})
    return {'limit': limit, 'artin_constant': ARTIN, 'results': out}
if __name__ == '__main__':
    r = run(1000000, [2, 3, 5, 6, 7, 10, 11, 13, 4, 9])
    json.dump(r, open(sys.argv[1], 'w'), indent=2)
    for x in r['results']:
        print(f"  base {x['base']:3d}: observed {x['observed_density']:.6f}  predicted {x['predicted_density']:.6f}  err {x['abs_error']:.6f}  [{x['rule']}]")
