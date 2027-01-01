#!/usr/bin/env python3
"""dcf_chat_export_verify.py - exact checks behind notes/chat_export_20241017_20250129/00_REPORT.md
Gary NOMEREMORTAL Mason / DCF. Development, not graded. Needs mpmath and sympy. No input files.
Convention A: position 1 = first digit after the decimal point; mp.dps is set before any constant is evaluated."""
import itertools, collections, mpmath, sympy
mpmath.mp.dps = 12000
D = lambda x: mpmath.nstr(x, 10000, strip_zeros=False).split('.')[1]
pi, phi = D(mpmath.pi), D((1 + mpmath.sqrt(5)) / 2)
ds = lambda s: sum(map(int, s)); sq = lambda s: sum(int(c)**2 for c in s)
slots = lambda k: sum(9*10**(L-1)*L for L in range(1, len(str(k)))) + (k-10**(len(str(k))-1)+1)*len(str(k))
N = [0, 0]
def ck(name, got, want):
    N[0] += got == want; N[1] += 1; print('PASS' if got == want else 'FAIL', name, '=', got if len(str(got)) < 90 else '...')
# A. pi and phi
for a, b, s in ((1, 144, 666), (145, 209, 277), (1, 246, 1111), (1, 611, 2701), (1, 165, 737), (1, 17, 82), (165, 176, 39), (210, 246, 168), (1, 41, 198)): ck(f'digit sum pi[{a}..{b}]', ds(pi[a-1:b]), s)
for S, p in (('5665', 210), ('2701', 165), ('111', 153), ('555', 177), ('703', 407), ('197', 37), ('401', 1197)): ck(f"first '{S}' in pi", pi.find(S)+1, p)
ck('squared digits pi[1..82]', sq(pi[:82]), 2701); ck('squared digits pi[1..165]', sq(pi[:165]), 4699); ck('127*37 = 2701+3*666', (127*37, 2701+1998), (4699, 4699))
ck("first '703' in phi", phi.find('703')+1, 225); ck("first '225' in phi", phi.find('225')+1, 2611)
ck('pi digits at even / odd places up to 74', (ds(pi[1:74:2]), ds(pi[0:74:2])), (197, 160))
# B. integers
for k, v in ((100, 192), (148, 336), (210, 522), (270, 702), (401, 1095), (702, 1998), (2701, 9697), (1170, 3573), (343, 921)): ck(f'D({k})', slots(k), v)
rev = lambda i: int(str(i)[::-1])
ck('reversals of 1..37, 1..73', (sum(map(rev, range(1, 38))), sum(map(rev, range(1, 74)))), (1279, 3043))
ck('digit sum of 1..100', sum(ds(str(i)) for i in range(1, 101)), 901); ck('first 56 composites', sum(sympy.composite(i) for i in range(1, 57)), 2368)
ck('sum 298..6328', sum(range(298, 6329)), 19980703); ck('prime(25), prime(440), prime(441)', (sympy.prime(25), sympy.prime(440), sympy.prime(441)), (97, 3079, 3083))
# C. wheel of 60 and the 216-digit cube
F = [0, 1]
while len(F) < 60: F.append((F[-1]+F[-2]) % 10)
ck('half turn: F(n+30) = -F(n) mod 10', all((F[i]+F[(i+30) % 60]) % 10 == 0 for i in range(60)), True)
ck('quarter turn: F(n+15) = 7F(n) mod 10', all(F[(i+15) % 60] == 7*F[i] % 10 for i in range(60)), True)
ck('quarter-turn quartet sums', {sum(F[(i+15*k) % 60] for k in range(4)) for i in range(60)}, {0, 20})
ix = [i for i in range(60) if F[i]]; arc = lambda s: [F[ix[(ix.index(s)+k) % 56]] for k in range(18)]
ST = [1, 51, 11, 1, 21, 11, 31, 21, 41, 31, 51, 41]; cube = [arc(s) for s in ST]
ck('cube column sums', {sum(r[j] for r in cube) for j in range(18)}, {60}); ck('cube total', sum(map(sum, cube)), 1080)
cross = [(r, c) for r in range(12) for c in range(18) if r in (5, 6) or c in (8, 9)]
ck('cross: cells, sum', (len(cross), sum(cube[r][c] for r, c in cross)), (56, 298))
cn = collections.Counter(120+sum(cube[a])+sum(cube[b])-sum(cube[a][8:10])-sum(cube[b][8:10]) for a, b in itertools.permutations(range(12), 2))
ck('row orders giving cross 298', (cn[298], sum(cn.values())), (8, 132))
# D. column rule for reciprocal grids
def block(m):
    T = int(sympy.n_order(10, m)); return str(10**T//m).zfill(T)
def cols(p, w): return {sum(int(p[i+j]) for i in range(0, len(p), w)) for j in range(w)}
for m, w, v in ((89, 11, 18), (109, 27, 18), (541, 30, 81), (541, 27, 90), (61, 30, 9), (49, 7, 27), (149, 37, 18)): ck(f'1/{m} in rows of {w}', cols(block(m), w), {v})
b298 = str(10**149//298).zfill(149)[1:]; ck('1/298: period, sum, columns of 37', (len(b298), ds(b298), cols(b298, 37)), (148, 666, {18})); ck('1/109 in rows of 36 is NOT constant', len(cols(block(109), 36)) > 1, True)
ok = bad = 0
for m in range(3, 1001):
    if m % 2 == 0 or m % 5 == 0: continue
    T = int(sympy.n_order(10, m))
    if T % 2 or pow(10, T//2, m) != m-1: continue
    p = block(m)
    for w in sympy.divisors(T//2):
        if cols(p, w) == {9*(T//w)//2}: ok += 1
        else: bad += 1
ck('column rule, every m <= 1000 and width: failures', bad, 0); print('     cases checked', ok)
# E. the 11x11 square
A = [[11*((6*i+5*j+5) % 11)+((6*i+6*j) % 11)+1 for j in range(11)] for i in range(11)]
ck('middle row', A[5], [31, 81, 21, 71, 11, 61, 111, 51, 101, 41, 91]); ck('middle column', [r[5] for r in A], [97, 37, 109, 49, 121, 61, 1, 73, 13, 85, 25])
ck('uses 1..121 once', sorted(sum(A, [])), list(range(1, 122)))
ck('rows, columns, two diagonals', {sum(r) for r in A} | {sum(c) for c in zip(*A)} | {sum(A[i][i] for i in range(11)), sum(A[i][10-i] for i in range(11))}, {671})
ck('cells opposite the centre sum to 122', all(A[i][j]+A[10-i][10-j] == 122 for i in range(11) for j in range(11)), True)
Q = [sum(A[i][j] for i in R for j in C) for R in (range(5), range(6, 11)) for C in (range(5), range(6, 11))]
ck('quadrants', (Q, sum(Q)), ([1516, 1426, 1624, 1534], 6100)); ck('perimeter', sum(A[i][j] for i in range(11) for j in range(11) if i in (0, 10) or j in (0, 10)), 2440)
RED = '29189786756 73129189784 58423129169 16953423827 82716451493 49382736251 25149184736 73623129584 58453423169 16756453427 89786756453'.split()
ck('reduces to the project grid', [''.join(str((x-1) % 9+1) for x in r) for r in A], RED)
orb = collections.defaultdict(set)
for i in range(11):
    for j in range(11):
        o = frozenset((a, b) for x, y in ((i, j), (j, i)) for a in (x, 10-x) for b in (y, 10-y)); orb[o] |= o
c47 = collections.Counter((len(o), sum(int(RED[a][b]) for a, b in o)) for o in orb); print('     orbit (size, sum): count', sorted(c47.items()))
print(f'{N[0]}/{N[1]} passed')
