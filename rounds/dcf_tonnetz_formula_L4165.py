"""dcf_tonnetz_formula_L4165.py - closed-form prediction of f(n), the number of torus pairs (n; a, b), 1 <= a <= b <= n-1.
Gary NOMEREMORTAL Mason, DCF. MIT. Uses NO torus computation: only Jordan/Euler totients and local counts mod 2^e.
Derivation (L4165 report): torus <=> gcd(a,b,n)=1 and the linear forms 2a, 2b, 2(a+b), a-b, 2a+b, a+2b are all nonzero mod n.
Ordered count T(n) = N(n) - 2*phi(n), N(n) = #{primitive (a,b) mod n : 2a, 2b, 2(a+b), a-b nonzero}, f = T/2.
N(n) by inclusion-exclusion over the 4 forms; each term is multiplicative; at odd primes any two forms vanish only at 0."""
import sys
from itertools import combinations
from math import gcd
def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def phi(n):
    r = n
    for p in factor(n): r -= r // p
    return r
def J2(n):
    r = n * n
    for p in factor(n): r = r // (p * p) * (p * p - 1)
    return r
FORMS = [(2, 0), (0, 2), (2, 2), (1, -1)]
def M_local(S, q):
    """# primitive vectors mod q (q a prime power) on which every form in S vanishes."""
    p = min(factor(q))
    cnt = 0
    for a in range(q):
        for b in range(q):
            if a % p == 0 and b % p == 0: continue
            if all((u * a + v * b) % q == 0 for (u, v) in S): cnt += 1
    return cnt
def N_formula(n):
    fac = factor(n); tot = 0
    for k in range(5):
        for S in combinations(FORMS, k):
            term = 1
            for p, e in fac.items():
                q = p ** e
                if p == 2 or q <= 64: term *= M_local(S, q)          # exact local count (small moduli)
                else: term *= {0: J2(q), 1: phi(q)}.get(k, 0)         # odd p: proved local values
                if term == 0: break
            tot += (-1) ** k * term
    return tot
def f_formula(n):
    if n < 7: return None
    return (N_formula(n) - 2 * phi(n)) // 2
def f_closed(n):
    """explicit form for n not a power of 2: n = 2^e m, m odd > 1."""
    e = 0; m = n
    while m % 2 == 0: m //= 2; e += 1
    if m == 1: return None
    c = {0: 6, 1: 12}.get(e, 9)
    return (J2(n) - c * phi(n)) // 2
if __name__ == '__main__':
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    for n in range(lo, hi + 1):
        print(n, f_formula(n), f_closed(n))

def f_closed_all(n):
    """the pre-registered closed form, all n >= 7: (J2(n) - c phi(n))/2, c = 6 odd, 12 if n = 2 mod 4, 9 if 4 | n."""
    c = 6 if n % 2 else (12 if n % 4 == 2 else 9)
    return (J2(n) - c * phi(n)) // 2
