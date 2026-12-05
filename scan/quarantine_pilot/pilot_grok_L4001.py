"""Quarantine pilot (L4001): 20 numerical claims copied from 'Grok GARY'S DCF progress.txt'.
Every position uses the project rule (mpmath, dps 12000, 1-based after the point).
Period/sum claims use exact long division. Output: PASS/FAIL per claim."""
import mpmath
from sympy import n_order
mpmath.mp.dps = 12000
def pos(n, S):
    X = mpmath.mpf(1)/n                       # computed AFTER dps is set
    return mpmath.nstr(X, 10000, strip_zeros=False).split('.')[1][:9000].find(S) + 1
def per(n):
    L = int(n_order(10, n)); r = 1; d = []
    for _ in range(L): d.append(10*r//n); r = 10*r % n
    return L, sum(d), d
def fivepos(n):
    L, s, d = per(n); return [i+1 for i, x in enumerate(d) if x == 5]
claims = [  # (line in source, description, claimed, function)
 (192, "'44' at 19 in 1/49", 19, lambda: pos(49,'44')),
 (2335,"1/127 period", 42, lambda: per(127)[0]),
 (2335,"1/127 digit sum", 189, lambda: per(127)[1]),
 (2335,"'937' at 40 in 1/127", 40, lambda: pos(127,'937')),
 (2335,"'401' at 6 in 1/127", 6, lambda: pos(127,'401')),
 (2335,"'314' at 14 in 1/127", 14, lambda: pos(127,'314')),
 (2335,"5s of 1/127 at 9,27,32,37", [9,27,32,37], lambda: fivepos(127)),
 (2337,"1/71 period", 35, lambda: per(71)[0]),
 (2337,"1/71 digit sum", 126, lambda: per(71)[1]),
 (2337,"5s of 1/71 at 7,14,16,25", [7,14,16,25], lambda: fivepos(71)),
 (4337,"'126' first at 19 in 1/71", 19, lambda: pos(71,'126')),
 (2340,"1/133 period", 18, lambda: per(133)[0]),
 (2340,"1/133 digit sum", 81, lambda: per(133)[1]),
 (2341,"1/9697 digit sum", 43632, lambda: per(9697)[1]),
 (2341,"'937' at 916 in 1/9697", 916, lambda: pos(9697,'937')),
 (2342,"1/937 digit sum", 4212, lambda: per(937)[1]),
 (2342,"'937' at 528 in 1/937", 528, lambda: pos(937,'937')),
 (4392,"1/563 period", 281, lambda: per(563)[0]),
 (4396,"'12611' at 156 (0-based) in 1/563 -> 157", 157, lambda: pos(563,'12611')),
 (5330,"1/229 digit sum", 1026, lambda: per(229)[1]),
]
ok = 0
for line, desc, want, f in claims:
    got = f(); good = (got == want); ok += good
    print(f"line {line:5d} | {desc:42s} | claimed {str(want):16s} | found {str(got)[:30]:30s} | {'PASS' if good else 'FAIL'}")
print(f"\nPASS {ok}/{len(claims)}")
