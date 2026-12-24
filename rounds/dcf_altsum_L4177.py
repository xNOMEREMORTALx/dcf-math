"""dcf_altsum_L4177.py - DCF L4177 harness: alternating digit sums of reciprocal periods.
Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic only.
Convention (Gary's, from -1+4-2+8-5+7 = 11 for 1/7): A(period) = sum_i (-1)^i d_i with i = 1..L,
i.e. the FIRST digit of the period carries a minus sign. The opposite convention negates A."""
import sys, json, statistics as st
def period(n):
    r, ds, seen = 1, [], {}
    while r and r not in seen:
        seen[r] = len(ds); r *= 10; ds.append(r // n); r %= n
    if not r: return ''
    return ''.join(map(str, ds[seen[r]:]))
def A(p): return sum((-1) ** (i + 1) * int(c) for i, c in enumerate(p))
def is_midy(b):
    L = len(b)
    return L % 2 == 0 and all(int(b[j]) + int(b[j + L // 2]) == 9 for j in range(L // 2))
def run(lo, hi):
    v1 = v2 = v3 = v4 = 0; ex = []
    zs = []; m2pos = m2tot = 0; m2_longL = m2_long11 = 0; zero = tot = 0
    for n in range(lo, hi + 1):
        if n % 2 == 0 or n % 5 == 0: continue
        b = period(n); L = len(b)
        if not b or L % 2: continue
        a = A(b); md = is_midy(b); nz = (n % 11 == 0)
        if not nz:
            if a % 11: v1 += 1; ex.append(['D1', n, a])
            tot += 1; zero += (a == 0); zs.append(a / L ** 0.5)
        if md and L % 4 == 0 and a != 0: v2 += 1; ex.append(['D2', n, a])
        if md and L % 4 == 2 and not nz:
            if a % 11 or a % 2 == 0: v3 += 1; ex.append(['D3', n, a])
            m2tot += 1; m2pos += (a > 0)
            if L >= 100: m2_longL += 1; m2_long11 += (abs(a) == 11)
        if A(b[::-1]) != -a: v4 += 1; ex.append(['D4', n, a])
    return {'range': [lo, hi], 'D1_violations': v1, 'D2_violations': v2, 'D3_violations': v3,
            'D4_violations': v4, 'examples': ex[:20], 'even_L_cases': tot,
            'sd_A_over_sqrtL': round(st.pstdev(zs), 6), 'mean_A_over_sqrtL': round(st.mean(zs), 6),
            'share_A_zero': round(zero / tot, 6), 'midy2_cases': m2tot,
            'midy2_share_A_positive': round(m2pos / m2tot, 6) if m2tot else None,
            'midy2_longL_cases': m2_longL,
            'midy2_longL_share_absA_11': round(m2_long11 / m2_longL, 6) if m2_longL else None}
if __name__ == '__main__':
    json.dump(run(int(sys.argv[1]), int(sys.argv[2])), open(sys.argv[3], 'w'), indent=1)
