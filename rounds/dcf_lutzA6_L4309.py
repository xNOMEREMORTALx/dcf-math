#!/usr/bin/env python3
# DCF L4309 - Lutz's cyclic tori A6(n): orientation of the shift, translation group, automorphisms (Gary NOMEREMORTAL Mason). MIT.
# Pre-registration: preregistrations/PREREGISTERED_L4309_lutz_A6_glide.txt
# Usage: python3 -I dcf_lutzA6_L4309.py > L4309_tool_output.txt
import itertools
from collections import Counter

def complex_from(n, gens):
    F = set()
    for g in gens:
        for s in range(n):
            t = tuple(sorted((v + s) % n for v in g))
            if len(set(t)) == 3:
                F.add(t)
    return sorted(F)

def edges_of(t):
    return [(t[0], t[1]), (t[1], t[2]), (t[2], t[0])]

def analyse(n, F):
    E = Counter(frozenset(p) for f in F for p in itertools.combinations(f, 2))
    deg = Counter(v for e in E for v in e)
    closed = all(c == 2 for c in E.values()) and len(deg) == n
    links_ok = True
    for v in range(n):
        L = [tuple(x for x in f if x != v) for f in F if v in f]
        if not L:
            links_ok = False; break
        cnt = Counter(x for e in L for x in e)
        if any(c != 2 for c in cnt.values()):
            links_ok = False; break
        seen = {L[0][0]}; ch = True
        while ch:
            ch = False
            for a, b in L:
                if (a in seen) != (b in seen):
                    seen |= {a, b}; ch = True
        if len(seen) != len(cnt):
            links_ok = False; break
    by_edge = {}
    for i, f in enumerate(F):
        for p in itertools.combinations(f, 2):
            by_edge.setdefault(frozenset(p), []).append(i)
    ori = {0: tuple(F[0])}; stack = [0]; orientable = True
    while stack:
        i = stack.pop(); t = ori[i]
        for a, b in edges_of(t):
            for j in by_edge[frozenset((a, b))]:
                if j == i:
                    continue
                c = [x for x in F[j] if x not in (a, b)][0]; want = (b, a, c)
                if j in ori:
                    if set(edges_of(ori[j])) != set(edges_of(want)):
                        orientable = False
                else:
                    ori[j] = want; stack.append(j)
    chi = n - len(E) + len(F)
    Eset = set(E)
    tri3 = 0
    for t in itertools.combinations(range(n), 3):
        if all(frozenset(p) in Eset for p in itertools.combinations(t, 2)):
            tri3 += 1
    return dict(closed=closed and links_ok, chi=chi, orientable=orientable, deg=sorted(set(deg.values())),
                E=len(E), F=len(F), nonface3=tri3 - len(F), ori={frozenset(t): t for t in ori.values()}, by_edge=by_edge)

def same_orientation(t, u):
    return set(edges_of(t)) == set(edges_of(u))

def automorphisms(n, F):
    S = set(frozenset(f) for f in F)
    adj = {}
    for f in F:
        for p in itertools.combinations(f, 2):
            adj.setdefault(frozenset(p), []).append(frozenset(f))
    out = set()
    f0 = F[0]
    for g in F:
        for perm in itertools.permutations(g):
            m = dict(zip(f0, perm)); queue = [frozenset(f0)]; done = {frozenset(f0)}; ok = True
            while queue and ok:
                f = queue.pop()
                fimg = frozenset(m[x] for x in f)
                for p in itertools.combinations(sorted(f), 2):
                    for h in adj[frozenset(p)]:
                        if h in done:
                            continue
                        img = frozenset(m[x] for x in p)
                        tgt = [k for k in adj[img] if k != fimg]
                        if len(tgt) != 1:
                            ok = False; break
                        c = [x for x in h if x not in p][0]
                        ci = [x for x in tgt[0] if x not in img][0]
                        if c in m and m[c] != ci:
                            ok = False; break
                        m[c] = ci; done.add(h); queue.append(h)
                    if not ok:
                        break
            if ok and len(m) == n and len(set(m.values())) == n and set(frozenset(m[x] for x in f) for f in S) == S:
                out.add(tuple(m[i] for i in range(n)))
    return sorted(out)

def order(p):
    n = len(p); k, q = 1, p
    while q != tuple(range(n)):
        q = tuple(p[i] for i in q); k += 1
    return k

def report(label, n, gens):
    F = complex_from(n, gens)
    r = analyse(n, F)
    line = f"{label} n={n} closed={r['closed']} chi={r['chi']} orientable={r['orientable']} deg={r['deg']} E={r['E']} F={r['F']} nonface3={r['nonface3']}"
    if r['closed'] and r['orientable']:
        t = F[0]; s = tuple((v + 1) % n for v in t)
        shift = 'glide' if not same_orientation(s, r['ori'][frozenset(s)]) else 'translation'
        A = automorphisms(n, F)
        assert tuple(range(n)) in A
        def pres(p):
            s2 = tuple(p[v] for v in t)
            return same_orientation(s2, r['ori'][frozenset(s2)])
        transn = [p for p in A if order(p) == n and pres(p) and all(p[i] != i for i in range(n))]
        line += f" shift={shift} aut={len(A)} order_n_translations={len(transn)}"
    print(line, flush=True)
    return r

if __name__ == "__main__":
    print("DCF L4309 tool output - Lutz A6(n) series")
    report("GATE0 A6", 12, [(0, 1, 2), (0, 2, 7)])
    report("GATE1 TONNETZ", 12, [(0, 4, 7), (0, 3, 7)])
    for n in (10, 14):
        report("GATE2 A6", n, [(0, 1, 2), (0, 2, (n + 2) // 2)])
    for n in (16, 20, 24, 28, 32, 36, 40):
        report("TEST A6", n, [(0, 1, 2), (0, 2, (n + 2) // 2)])
    print("END")
