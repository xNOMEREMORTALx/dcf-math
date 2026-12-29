#!/usr/bin/env python3
# DCF L4313 - relabelling law for Lutz's A6(n), 8 | n (Gary NOMEREMORTAL Mason). MIT.
# Pre-registration: preregistrations/PREREGISTERED_L4313_A6_relabelling.txt
# Usage (from rounds/): python3 -I dcf_relabel_L4313.py > ../rounds_out/L4313_tool_output.txt
import itertools, importlib.util, os
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("l4309", os.path.join(HERE, "dcf_lutzA6_L4309.py"))
h = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(h)   # frozen L4309 functions, unchanged

def canon(tr, n):
    best = None
    for u in range(1, n):
        if gcd(u, n) != 1:
            continue
        a, b, c = [(u * z) % n for z in tr]
        if (a + b + c) % n or 0 in (a, b, c):
            continue
        for perm in itertools.permutations((a, b, c)):
            if best is None or perm < best:
                best = perm
    return best

def study(label, n, gens, law):
    F = h.complex_from(n, gens); r = h.analyse(n, F)
    assert r['closed'] and r['orientable'], (label, n)
    A = h.automorphisms(n, F); t0 = F[0]
    def pres(p):
        s = tuple(p[v] for v in t0); return h.same_orientation(s, r['ori'][frozenset(s)])
    trans = [p for p in A if h.order(p) == n and pres(p) and all(p[i] != i for i in range(n))]
    m = n // 2
    tau = tuple((x + 1 + (m if x % 2 else 0)) % n for x in range(n))
    tau_ok = tau in A and pres(tau)
    types = None
    if trans:
        u = trans[0]; lab = {}; v = 0
        for k in range(n):
            lab[v] = k; v = u[v]
        assert len(lab) == n
        shapes = set()
        for f in F:
            x = sorted(lab[a] for a in f)
            shapes.add(canon((x[1] - x[0], x[2] - x[1], n - (x[2] - x[0])), n))
        types = sorted(shapes)
    lawc = canon(law, n) if law else None
    print(f"{label} n={n} aut={len(A)} order_n_translations={len(trans)} phi={sum(1 for k in range(1, n) if gcd(k, n) == 1)} "
          f"tau_ok={tau_ok} types={types} law={lawc} match={types == [lawc] if types else None}", flush=True)

if __name__ == "__main__":
    print("DCF L4313 tool output - A6(n) relabelling law")
    for n in (16, 24, 32, 40):
        study("GATE0 A6", n, [(0, 1, 2), (0, 2, n // 2 + 1)], (1, n // 2 - 2, n // 2 + 1))
    study("GATE1 TONNETZ", 12, [(0, 4, 7), (0, 3, 7)], (3, 4, 5))
    for n in (68, 72, 76, 80, 84, 88):
        study("TEST A6", n, [(0, 1, 2), (0, 2, n // 2 + 1)], (1, n // 2 - 2, n // 2 + 1))
    print("END")
