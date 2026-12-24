"""dcf_homology_L4197.py - DCF L4197 harness: are the magic square's rows, columns and diagonals the homology
cycles of the Eisenstein torus, and along which lattice directions is a Siamese square constant-sum?
Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic; GF(2) linear algebra by bitmask elimination."""
import sys, json
def rank2_masks(masks):
    rank = 0; piv = []
    for v in masks:
        for b, pv in piv:
            if v >> b & 1: v ^= pv
        if v:
            b = (v & -v).bit_length() - 1
            piv.append((b, v)); rank += 1
    return rank, piv
def reduce_by(v, piv):
    for b, pv in piv:
        if v >> b & 1: v ^= pv
    return v
def complex_of(m):
    """the Eisenstein / triangular complex on (Z/m)^2: undirected edge directions 1, w, 1+w."""
    V = [(x, y) for x in range(m) for y in range(m)]
    dirs = [(1, 0), (0, 1), (1, 1)]
    edges = set()
    for (x, y) in V:
        for (dx, dy) in dirs: edges.add(tuple(sorted([(x, y), ((x + dx) % m, (y + dy) % m)])))
    edges = sorted(edges); idx = {e: i for i, e in enumerate(edges)}
    eset = set(edges)
    def ed(u, v): return tuple(sorted([u, v]))
    faces = []
    for (x, y) in V:
        a = (x, y); b = ((x + 1) % m, y); c = ((x + 1) % m, (y + 1) % m); d = (x, (y + 1) % m)
        for tri in [(a, b, c), (a, d, c)]:
            es = [ed(tri[0], tri[1]), ed(tri[1], tri[2]), ed(tri[2], tri[0])]
            if all(e in eset for e in es): faces.append(es)
    return V, edges, idx, eset, faces, ed
def loop_mask(m, start, step, idx, eset, ed):
    """the loop from start in direction step; returns its edge bitmask, or None if any edge is absent."""
    v = 0; cur = start
    for _ in range(m):
        nxt = ((cur[0] + step[0]) % m, (cur[1] + step[1]) % m)
        e = ed(cur, nxt)
        if e not in eset: return None
        v ^= 1 << idx[e]; cur = nxt
    return v if cur == start else None
def boundary_vertex(mask, edges, V):
    """GF(2) boundary: set of vertices with odd incidence. Empty set means it is a cycle."""
    cnt = {}
    i = 0; mm = mask
    while mm:
        if mm & 1:
            for v in edges[i]: cnt[v] = cnt.get(v, 0) + 1
        mm >>= 1; i += 1
    return sorted(v for v, c in cnt.items() if c % 2)
def siamese(n):
    sq = [[0] * n for _ in range(n)]
    i, j = 0, n // 2
    for k in range(1, n * n + 1):
        sq[i][j] = k
        ni, nj = (i - 1) % n, (j + 1) % n
        if sq[ni][nj]: i = (i + 1) % n
        else: i, j = ni, nj
    return sq
def dir_sums(sq, step):
    """the n loop sums in direction step, one per starting offset."""
    n = len(sq)
    out = []
    for s in range(n):
        tot = 0; x, y = 0, s
        for _ in range(n):
            tot += sq[x][y]; x, y = (x + step[0]) % n, (y + step[1]) % n
        out.append(tot)
    return out
def analyse(m):
    V, edges, idx, eset, faces, ed = complex_of(m)
    # boundary space from faces
    fmasks = []
    for f in faces:
        v = 0
        for e in f: v ^= 1 << idx[e]
        fmasks.append(v)
    _, bpiv = rank2_masks(fmasks)
    res = {'m': m, 'V': len(V), 'E': len(edges), 'F': len(faces), 'chi': len(V) - len(edges) + len(faces)}
    classes = {}
    for name, step in [('row', (1, 0)), ('col', (0, 1)), ('diag', (1, 1))]:
        masks = [loop_mask(m, (0, s), step, idx, eset, ed) for s in range(m)]
        res[name + '_all_present'] = all(x is not None for x in masks)
        res[name + '_all_cycles'] = all(x is not None and boundary_vertex(x, edges, V) == [] for x in masks)
        reds = [reduce_by(x, bpiv) for x in masks if x is not None]
        res[name + '_all_nontrivial'] = all(r != 0 for r in reds)
        res[name + '_all_homologous'] = len({reduce_by(reds[0] ^ r, bpiv) for r in reds}) == 1 and \
                                        all(reduce_by(reds[0] ^ r, bpiv) == 0 for r in reds)
        classes[name] = reds[0]
    res['diag_equals_row_plus_col'] = reduce_by(classes['row'] ^ classes['col'] ^ classes['diag'], bpiv) == 0
    res['H1_dim'] = rank2_masks([reduce_by(loop_mask(m, (0, 0), s, idx, eset, ed), bpiv)
                                 for s in [(1, 0), (0, 1), (1, 1)]])[0]
    # the (1,-1) direction: not a lattice direction, so its loop has no edges in the complex
    am = loop_mask(m, (0, 0), (1, m - 1), idx, eset, ed)
    res['antidiag_is_a_lattice_loop'] = am is not None
    # the square
    if m % 2 == 1:
        sq = siamese(m); M = m * (m * m + 1) // 2
        res['magic_constant'] = M
        for name, step in [('row', (1, 0)), ('col', (0, 1)), ('diag', (1, 1)), ('antidiag', (1, m - 1))]:
            s = dir_sums(sq, step)
            res['sq_' + name + '_constant'] = len(set(s)) == 1 and s[0] == M
            res['sq_' + name + '_distinct'] = len(set(s))
    return res
if __name__ == '__main__':
    out = {'homology': [analyse(m) for m in [5, 7, 11, 13, 17, 19, 23]],
           'square_only': []}
    for m in [15, 21, 25, 27, 33]:
        sq = siamese(m); M = m * (m * m + 1) // 2
        e = {'m': m, 'div_by_3': m % 3 == 0, 'magic_constant': M}
        for name, step in [('row', (1, 0)), ('col', (0, 1)), ('diag', (1, 1)), ('antidiag', (1, m - 1))]:
            s = dir_sums(sq, step)
            e['sq_' + name + '_constant'] = len(set(s)) == 1 and s[0] == M
            e['sq_' + name + '_distinct'] = len(set(s))
        out['square_only'].append(e)
    json.dump(out, open(sys.argv[1], 'w'), indent=1)
    print(json.dumps(out['square_only'], indent=1)[:900])
