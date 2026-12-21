"""dcf_tonnetz_L4161.py - [T2b] blind test of the six-residue Tonnetz criterion on n = 61..120.
Gary NOMEREMORTAL Mason, DCF. MIT. Definitions from PREREGISTERED_L4157; predictions from PREREGISTERED_L4161.
Usage: python3 -I dcf_tonnetz_L4161.py LO HI > L4161_tool_output.txt"""
import sys
from math import gcd
from itertools import combinations

def totient(n):
    r, m = n, n
    p = 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0: m //= p
            r -= r // p
        p += 1
    if m > 1: r -= r // m
    return r

def analyse(n, a, b):
    c = (a + b) % n
    E = set()
    for x in range(n):
        for g in (a, b, c):
            if g % n == 0: continue
            y = (x + g) % n
            if y != x: E.add(frozenset((x, y)))
    cand = []
    for x in range(n):
        cand.append(frozenset((x, (x + a) % n, (x + c) % n)))
        cand.append(frozenset((x, (x + b) % n, (x + c) % n)))
    F = {t for t in cand if len(t) == 3}
    deg = [0] * n
    adj = [set() for _ in range(n)]
    for e in E:
        u, v = tuple(e); deg[u] += 1; deg[v] += 1; adj[u].add(v); adj[v].add(u)
    seen, stack = {0}, [0]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen: seen.add(v); stack.append(v)
    inc = dict.fromkeys(E, 0)
    for t in F:
        for p in combinations(sorted(t), 2):
            e = frozenset(p)
            if e in inc: inc[e] += 1
    chi = n - len(E) + len(F)
    torus = (len(seen) == n and all(d == 6 for d in deg)
             and bool(E) and all(v == 2 for v in inc.values()) and chi == 0)
    S = [a % n, (-a) % n, b % n, (-b) % n, c, (-c) % n]
    crit = gcd(gcd(a, b), n) == 1 and 0 not in S and len(set(S)) == 6
    return torus, crit, chi

def Nord(n):
    k = 0
    for a in range(1, n):
        for b in range(1, n):
            c = (a + b) % n
            if len({a, b, c}) == 3 and c != 0 and all((2 * g) % n != 0 for g in (a, b, c)) \
               and gcd(gcd(a, b), n) == 1: k += 1
    return k

if __name__ == '__main__':
    LO, HI = int(sys.argv[1]), int(sys.argv[2])
    print("# dcf_tonnetz_L4161 raw output. per-n columns: n f(n) N(n) phi(n) N/2-phi pairs chi_nonzero disagreements")
    tot = dis = chinz = pairs = 0
    for n in range(LO, HI + 1):
        f = d = cz = pr = 0
        for a in range(1, n):
            for b in range(a, n):
                t, cr, chi = analyse(n, a, b)
                pr += 1; f += t; d += (t != cr); cz += (chi != 0)
        Nn, ph = Nord(n), totient(n)
        print(f"{n} {f} {Nn} {ph} {Nn // 2 - ph} {pr} {cz} {d}")
        tot += f; dis += d; chinz += cz; pairs += pr
        sys.stdout.flush()
    print(f"# TOTALS range={LO}..{HI} pairs={pairs} torus={tot} disagreements={dis} "
          f"chi_nonzero={chinz} share={chinz / pairs:.6f}")
