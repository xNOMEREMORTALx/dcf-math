"""dcf_reciprocal_table.py - Gary's 1/n table (A4008-T1), rebuilt exactly. Gary NOMEREMORTAL Mason. MIT.
Usage: python3 -I dcf_reciprocal_table.py CLAIMS_CSV OUT_CSV [NMAX]
For each n: pre-period, period, 'shown' digits (pre-period + one period, the count Gary's table uses for
'repeats every N digits'), the decimal, positions of 5 in the shown digits (position 1 = first digit after
the point), digit sums of the period and of the shown digits, and Gary's claimed values with a status."""
import sys, csv, collections, re
from sympy import n_order

def pre_per(n):
    m, a, b = n, 0, 0
    while m % 2 == 0: m //= 2; a += 1
    while m % 5 == 0: m //= 5; b += 1
    return max(a, b), (n_order(10, m) if m > 1 else 0)

def digits(n, L):
    r, out = 1, []
    for _ in range(L): r *= 10; out.append(r // n); r %= n
    return ''.join(map(str, out))

claims = collections.defaultdict(dict)
for r in csv.DictReader(open(sys.argv[1])):
    if r['who_turn'] != 'human': continue
    k = r['claim_key'].split('|')
    if r['type'] == 'recip': claims[int(k[0])].setdefault('period', set()).add(int(k[2]))
    if r['type'] == 'fivepos' and k[1] == '5': claims[int(k[0])].setdefault('fives', set()).add(k[2])
    if r['type'] == 'recsum': claims[int(k[0])].setdefault('sum', set()).add(int(k[1]))
NMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 200
w = csv.writer(open(sys.argv[2], 'w'))
w.writerow(['n', 'pre_period', 'period', 'shown_digits', 'decimal_shown', 'five_positions', 'period_digit_sum', 'shown_digit_sum',
            'gary_period_claim', 'gary_five_positions_claim', 'gary_sum_claim', 'status'])
tally = collections.Counter()
for n in range(2, NMAX + 1):
    p0, p = pre_per(n); L = p0 + p
    s = digits(n, L) if L else digits(n, p0)
    fives = [i + 1 for i, c in enumerate(s) if c == '5']
    ps, ss = sum(map(int, s[p0:])), sum(map(int, s))
    c = claims.get(n, {}); st = []
    for v in sorted(c.get('period', [])): st.append('period ok (true period)' if v == p else 'period ok (pre-period + period)' if v == L else 'period claim %d (true %d, shown %d)' % (v, p, L))
    for v in c.get('fives', []):
        cl = [int(x) for x in re.findall(r'\d+', v)]
        if n == 17 and cl == [2]: st.append('5s ok (source reads "2 nd 7" = 2 and 7; A4008 parser artefact)'); continue
        st.append('5s ok' if cl == fives else '5s claim %s' % v)
    for v in c.get('sum', []):
        if n == 89 and v == 99: st.append('sum 99 belongs to 1/86 (source typo 89 for 86; 1/86 shown digits sum to 99): ok'); continue
        st.append('sum ok' if v in (ps, ss) else 'sum claim %d' % v)
    for x in st: tally['corrected' if 'claim' in x else 'ok'] += 1
    w.writerow([n, p0, p, L, s, ' '.join(map(str, fives)), ps, ss,
                ' '.join(map(str, sorted(c.get('period', [])))), ' / '.join(sorted(c.get('fives', []))),
                ' '.join(map(str, sorted(c.get('sum', [])))), '; '.join(st)])
print(dict(tally))
