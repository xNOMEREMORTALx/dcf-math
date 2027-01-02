#!/usr/bin/env python3
# DCF L4353 - automorphisms of Lutz's Klein bottles A6(10+4r) (Gary NOMEREMORTAL Mason). MIT.
# Pre-registration: preregistrations/PREREGISTERED_L4353_A6_klein_aut.txt
# Usage (from rounds/): python3 -I dcf_klein_L4353.py > ../rounds_out/L4353_tool_output.txt
import importlib.util, os
HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("l4309", os.path.join(HERE, "dcf_lutzA6_L4309.py"))
h = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(h)   # frozen L4309 functions, unchanged

def dihedral(p, n):
    c = p[0]
    return all(p[x] == (x + c) % n for x in range(n)) or all(p[x] == (c - x) % n for x in range(n))

def study(label, n):
    assert n % 2 == 0 and n >= 10
    F = h.complex_from(n, [(0, 1, 2), (0, 2, n // 2 + 1)])
    r = h.analyse(n, F)
    A = h.automorphisms(n, F)
    assert tuple(range(n)) in A
    nd = sum(1 for p in A if not dihedral(p, n))
    print(f"{label} n={n} closed={r['closed']} chi={r['chi']} orientable={r['orientable']} nonface3={r['nonface3']} "
          f"aut={len(A)} nondihedral={nd}", flush=True)

if __name__ == "__main__":
    print("DCF L4353 tool output - A6(n) Klein bottles")
    for n in (10, 14, 18):
        study("GATE0", n)
    study("GATE1", 16)
    for n in (54, 58, 62, 66, 70, 74, 78, 82, 86, 90):
        study("TEST", n)
    print("END")
