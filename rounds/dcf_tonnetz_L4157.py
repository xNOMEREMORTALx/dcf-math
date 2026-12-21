"""dcf_tonnetz_L4157.py - [T2] generalised n-TET Tonnetz scan. Gary NOMEREMORTAL Mason, DCF. MIT.
Definitions are those of PREREGISTERED_L4157_generalised_tonnetz.txt, verbatim. Exact integer arithmetic.
Usage: python3 -I dcf_tonnetz_L4157.py [NMAX] > L4157_tool_output.txt"""
import sys
from math import gcd
from itertools import combinations

def analyse(n, a, b):
    c = (a + b) % n
    gens = [g for g in (a, b, c) if g % n != 0]
    E = set()
    for x in range(n):
        for g in gens:
            y = (x + g) % n
            if y != x:
                E.add(frozenset((x, y)))
    cand = []
    for x in range(n):
        cand.append(frozenset((x, (x + a) % n, (x + c) % n)))
        cand.append(frozenset((x, (x + b) % n, (x + c) % n)))
    nondeg = [t for t in cand if len(t) == 3]
    F = set(nondeg)
    deg = {v: 0 for v in range(n)}
    for e in E:
        for v in e:
            deg[v] += 1
    # connectivity
    adj = {v: set() for v in range(n)}
    for e in E:
        u, v = tuple(e)
        adj[u].add(v); adj[v].add(u)
    seen, stack = {0}, [0]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v); stack.append(v)
    connected = len(seen) == n
    # edge-face incidence
    inc = {e: 0 for e in E}
    for t in F:
        for e in (frozenset(p) for p in combinations(sorted(t), 2)):
            if e in inc:
                inc[e] += 1
    all_edges_2 = all(v == 2 for v in inc.values()) and len(E) > 0
    deg6 = all(d == 6 for d in deg.values())
    chi = n - len(E) + len(F)
    torus = connected and deg6 and all_edges_2 and chi == 0
    regular = (len({a % n, b % n, c}) == 3 and 0 not in (a % n, b % n, c)
               and all((2 * g) % n != 0 for g in (a % n, b % n, c))
               and gcd(gcd(a, b), n) == 1
               and len(nondeg) == 2 * n and len(F) == 2 * n)
    # graph triangles (for T2-1): all 3-cliques
    gtri = 0
    for t in combinations(range(n), 3):
        u, v, w = t
        if frozenset((u, v)) in E and frozenset((v, w)) in E and frozenset((u, w)) in E:
            gtri += 1
    return dict(n=n, a=a, b=b, c=c, V=n, E=len(E), F=len(F), chi=chi, deg6=deg6,
                conn=connected, e2=all_edges_2, torus=torus, regular=regular, gtri=gtri)

if __name__ == '__main__':
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    rows = []
    print("# dcf_tonnetz_L4157 raw output. columns: n a b c V E F chi deg6 conn edge2 torus regular graphtri")
    for n in range(3, NMAX + 1):
        for a in range(1, n):
            for b in range(a, n):
                r = analyse(n, a, b)
                rows.append(r)
                print(f"{r['n']} {r['a']} {r['b']} {r['c']} {r['V']} {r['E']} {r['F']} {r['chi']} "
                      f"{int(r['deg6'])} {int(r['conn'])} {int(r['e2'])} {int(r['torus'])} {int(r['regular'])} {r['gtri']}")
    tot = len(rows)
    print(f"# TOTALS pairs={tot} torus={sum(r['torus'] for r in rows)} regular={sum(r['regular'] for r in rows)}")
    print(f"# REGULAR_not_TORUS={sum(1 for r in rows if r['regular'] and not r['torus'])}")
    print(f"# TORUS_not_REGULAR={sum(1 for r in rows if r['torus'] and not r['regular'])}")
    print(f"# chi_nonzero={sum(1 for r in rows if r['chi'] != 0)} share={sum(1 for r in rows if r['chi'] != 0)/tot:.6f}")
    ns = sorted({r['n'] for r in rows if 7 <= r['n'] <= NMAX})
    missing = [n for n in ns if not any(r['torus'] for r in rows if r['n'] == n)]
    print(f"# n_in_7..{NMAX}_with_no_torus={len(missing)} list={missing}")
    print(f"# conn_deg6_not_torus={sum(1 for r in rows if r['conn'] and r['deg6'] and not r['torus'])}")
    r12 = [r for r in rows if (r['n'], r['a'], r['b']) == (12, 3, 4)][0]
    print(f"# N12_3_4 V={r12['V']} E={r12['E']} F={r12['F']} chi={r12['chi']} deg6={int(r12['deg6'])} "
          f"edge2={int(r12['e2'])} graphtri={r12['gtri']} nonface={r12['gtri'] - r12['F']}")
