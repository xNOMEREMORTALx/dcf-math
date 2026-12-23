"""L4173 amendment a (DEVELOPMENT, NOT GRADED): part C re-run with the face-detection bug fixed.
Bug: faces_from_graph rejected the closing vertex of every cycle, because its chord test excluded
any neighbour adjacent to an earlier path vertex - including path[0], which is what closes the cycle.
N5 stands as FAIL in the graded record; this file only reports the corrected numbers."""
import sys, json
sys.path.insert(0, '/home/claude/dcf-math/rounds')
from dcf_anyon_L4173 import c60, flux_system, nanotorus_dual, six_ok, gcd
def faces_fixed(edges, V, lengths=(5, 6)):
    adj = {v: set() for v in range(V)}
    for u, w in edges: adj[u].add(w); adj[w].add(u)
    out = set()
    def walk(path, L):
        if len(path) == L:
            if path[0] in adj[path[-1]]: out.add(frozenset(path))
            return
        last = len(path) + 1 == L
        for nxt in adj[path[-1]]:
            if nxt in path: continue
            earlier = path[:-1] if not last else path[1:-1]   # at the last step, adjacency to path[0] is the closure
            if any(nxt in adj[p] for p in earlier): continue
            walk(path + [nxt], L)
    for v in range(V):
        for L in lengths: walk([v], L)
    return sorted(out, key=lambda f: (len(f), sorted(f)))
pts, edges = c60()
def coplanar(f):
    V = [pts[i] for i in sorted(f)]
    o = V[0]; u = [a - b for a, b in zip(V[1], o)]; w = [a - b for a, b in zip(V[2], o)]
    nx = [u[1]*w[2]-u[2]*w[1], u[2]*w[0]-u[0]*w[2], u[0]*w[1]-u[1]*w[0]]
    return all(abs(sum(n_*(a-b) for n_, a, b in zip(nx, p, o))) < 1e-6 for p in V[3:])
cyc = faces_fixed(edges, 60)
faces = [f for f in cyc if coplanar(f)]
p5 = [f for f in faces if len(f) == 5]; p6 = [f for f in faces if len(f) == 6]
res = {'cycles': len(cyc), 'coplanar_faces': len(faces), 'pentagons': len(p5), 'hexagons': len(p6),
       'euler': 60 - len(edges) + len(faces)}
rk, aug, nul, solv = flux_system(edges, p5 + p6, [1]*len(p5) + [0]*len(p6))
res['c60'] = {'rank': rk, 'nullity': nul, 'solvable': bool(solv), 'gauge': 59, 'extra_holonomies': nul - 59}
rk0, aug0, nul0, solv0 = flux_system(edges, p5 + p6, [0]*len(faces))
res['c60_trivial_rhs'] = {'rank': rk0, 'nullity': nul0, 'solvable': bool(solv0)}
# an all-hexagon flux (flux 1 on every pentagon) is the only consistent frustration; check the odd-flux obstruction
rk1, aug1, nul1, solv1 = flux_system(edges, p5 + p6, [1]*len(p5) + [1]*len(p6))
res['c60_all_faces_flux1'] = {'solvable': bool(solv1), 'parity_of_rhs_sum': (len(p5)+len(p6)) % 2}
de, df, nf = nanotorus_dual(30, 1, 2)
rk2, aug2, nul2, _ = flux_system(de, df, [0]*len(df))
res['nanotorus_30_1_2'] = {'V': 2*30, 'E': len(de), 'F': len(df), 'rank': rk2, 'nullity': nul2,
                           'gauge': 2*30 - 1, 'extra_holonomies': nul2 - (2*30 - 1)}
print(json.dumps(res, indent=1))
json.dump(res, open('L4173a_partC_output.txt', 'w'), indent=1)
