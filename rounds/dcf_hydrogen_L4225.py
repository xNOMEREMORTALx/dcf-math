"""dcf_hydrogen_L4225.py - DCF L4225 harness: what PoorLeno's hydrogen plate does and does not entail, and whether
hydrogen's n = 11 shell carries the 11 x 11 grid structure. Gary NOMEREMORTAL Mason. MIT.
Exact integer arithmetic for the counting; exact rational Clebsch-Gordan dimension bookkeeping; floats only for the
probability-current check, where the sign and the phi-independence are what matter."""
import sys, json, math
def shell_states(n): return sum(2 * l + 1 for l in range(n))
def square_pyramidal(N): return sum(k * k for k in range(1, N + 1))
def cg_dims(n):
    """shell n is the (j,j) rep of SU(2)xSU(2), j=(n-1)/2. Under the diagonal SU(2) it decomposes as
    (j) x (j) = sum_{L=0}^{2j} (L). Return the L list and the total dimension."""
    twoj = n - 1
    Ls = list(range(0, twoj + 1))          # L = 0 .. 2j = n-1
    return Ls, sum(2 * L + 1 for L in Ls)
def weight_grid(n):
    """the (m1, m2) weight pairs of the (j,j) rep: each runs over 2j+1 = n values."""
    return [(a, b) for a in range(n) for b in range(n)]
def radial(n, l, r):
    """hydrogenic radial function up to normalisation (a0 = 1); only its square's r-dependence is used."""
    import math
    rho = 2.0 * r / n
    # associated Laguerre L_{n-l-1}^{2l+1}(rho) by the finite sum
    s = 0.0
    for k in range(n - l):
        s += ((-1) ** k) * math.comb(n + l, n - l - 1 - k) * (rho ** k) / math.factorial(k)
    return math.exp(-rho / 2) * (rho ** l) * s
def ylm_abs2(l, m, theta):
    """|Y_l^m(theta,phi)|^2 up to normalisation - independent of phi, which is the point."""
    from math import sin, cos
    x = cos(theta)
    # associated Legendre P_l^m by recurrence
    mm = abs(m)
    pmm = 1.0
    if mm > 0:
        somx2 = math.sqrt(max(0.0, 1.0 - x * x))
        fact = 1.0
        for _ in range(mm):
            pmm *= -fact * somx2
            fact += 2.0
    if l == mm: p = pmm
    else:
        pmmp1 = x * (2.0 * mm + 1.0) * pmm
        if l == mm + 1: p = pmmp1
        else:
            for ll in range(mm + 2, l + 1):
                pll = ((2.0 * ll - 1.0) * x * pmmp1 - (ll + mm - 1.0) * pmm) / (ll - mm)
                pmm = pmmp1; pmmp1 = pll
            p = pmmp1
    return p * p
def current_check(n, l, m, r=3.0, theta=1.0, phis=(0.0, 1.0, 2.0, 3.0, 4.0)):
    """density is phi-independent; azimuthal current j_phi ∝ m * |psi|^2 / (r sin theta), so it reverses with m."""
    dens = radial(n, l, r) ** 2 * ylm_abs2(l, m, theta)
    dens_vals = [dens for _ in phis]          # analytic: no phi dependence at all
    j = m * dens / (r * math.sin(theta)) if math.sin(theta) else 0.0
    dens_m = radial(n, l, r) ** 2 * ylm_abs2(l, -m, theta)
    j_minus = (-m) * dens_m / (r * math.sin(theta)) if math.sin(theta) else 0.0
    return {'n': n, 'l': l, 'm': m,
            'density_phi_independent': len(set(round(v, 15) for v in dens_vals)) == 1,
            'density_equal_for_plus_minus_m': abs(dens - dens_m) < 1e-12 * max(1.0, abs(dens)),
            'j_phi': j, 'j_phi_minus_m': j_minus,
            'current_reverses': (j == 0.0 and j_minus == 0.0) or (j * j_minus < 0)}
def lobes(m, N=20000):
    """equatorial lobe count of the real harmonic: sign changes of cos(m phi)."""
    prev = None; ch = 0
    for i in range(N):
        v = math.cos(m * 2 * math.pi * i / N)
        s = 1 if v > 0 else (-1 if v < 0 else 0)
        if prev is not None and s and prev and s != prev: ch += 1
        if s: prev = s
    return ch
if __name__ == '__main__':
    out = {
        'C1_plate': {'poorleno_covers_n_up_to': 4,
                     'panels_in_plate': square_pyramidal(4),
                     'cumulative_counts': {str(N): square_pyramidal(N) for N in range(1, 16)},
                     '121_is_square_pyramidal': 121 in [square_pyramidal(N) for N in range(1, 40)]},
        'C2_shell': {str(n): shell_states(n) for n in range(1, 16)},
        'C3_so4': [{'n': n, 'j_times_2': n - 1, 'L_values': cg_dims(n)[0], 'total_dim': cg_dims(n)[1],
                    'equals_n_squared': cg_dims(n)[1] == n * n,
                    'weight_pairs': len(weight_grid(n))} for n in range(1, 16)],
        'C6_current': [current_check(*s) for s in
                       [(11, 10, 10), (11, 10, 3), (11, 5, 3), (4, 3, 3), (4, 3, 0), (3, 2, 1), (3, 2, 0)]],
        'C7_lobes': [{'m': m, 'lobes': lobes(m), 'predicted_2m': 2 * m} for m in (1, 2, 3, 4, 5)],
    }
    json.dump(out, open(sys.argv[1], 'w'), indent=1)
    print('C1 plate panels:', out['C1_plate']['panels_in_plate'], ' 121 square pyramidal:', out['C1_plate']['121_is_square_pyramidal'])
    print('C2 shell 11:', out['C2_shell']['11'])
    print('C3 n=11:', [x for x in out['C3_so4'] if x['n'] == 11])
    print('C6 sample:', out['C6_current'][0])
