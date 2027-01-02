"""dcf_sunit_hydrogen.py - complete harmonic hydrogen lists from the S-unit equation x + y = z.
Gary NOMEREMORTAL Mason. MIT. Usage: python3 -I tools/dcf_sunit_hydrogen.py [5|7]
Prints the solution count (must equal 17 / 63, de Weger), the primitive pairs (Theorem A) and all series' own lines (Theorem B)."""
import sys, heapq
from math import gcd
from fractions import Fraction as Fr
P = (2, 3, 5) if (sys.argv[1:] or ['7'])[0] == '5' else (2, 3, 5, 7)
def sm(n):
    for p in P:
        while n % p == 0: n //= p
    return n == 1
h, seen, L = [1], {1}, []
while h:
    x = heapq.heappop(h); L.append(x)
    for p in P:
        y = x * p
        if y <= 10**13 and y not in seen: seen.add(y); heapq.heappush(h, y)
S = set(L)
sols = [(x, z - x, z) for z in L for x in L if 2 * x <= z and (z - x) in S and gcd(x, z - x) == 1]
print('S =', P, ' coprime solutions of x + y = z:', len(sols), '(de Weger: 17 for {2,3,5}, 63 for {2,3,5,7})')
prim = sorted({(a, z) for x, y, z in sols for a in (x, y) if a < z and sm(z + a)}, key=lambda t: (t[1], t[0]))
print('Theorem A primitive pairs (n1, n2):', len(prim), prim)
own = set()
for x, y, z in sols:
    if y > x:
        if z % 2 == 0 and (y - x) % 2 == 0: own.add((z // 2, (y - x) // 2))
        own.add((z, y - x))
own = sorted({(n, k) for n, k in own if 0 < k < n and gcd(n, k) == 1 and sm(n - k) and sm(n) and sm(n + k)}, key=lambda t: (t[1], t[0]))
print('Theorem B own lines (series k, line n, limit:line):', len(own))
for n, k in own: print(f'  k={k:5d}  n={n:5d}  {Fr(n*n, n*n - k*k)}')
