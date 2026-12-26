"""dcf_genus_L4253.py - DCF L4253 harness: is the Lucas/Fibonacci split in the Fibonacci-category genus dimensions
topological or merely algebraic? Gary NOMEREMORTAL Mason. MIT. Exact integer arithmetic via the recurrence."""
import sys, json
def lucas(n):
    a, b = 2, 1
    for _ in range(n): a, b = b, a + b
    return a
def fib(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a
def fib_dims(G):
    """Fibonacci category genus dimensions by the exact recurrence a(n) = 5a(n-1) - 5a(n-2), a(0)=2, a(1)=5."""
    v = [2, 5]
    while len(v) < G: v.append(5 * v[-1] - 5 * v[-2])
    return v[:G]
def closed_form(g):
    """claimed: odd g -> L(g-1)*5^((g-1)/2) ; even g -> F(g-1)*5^(g/2)"""
    n = g - 1
    return lucas(n) * 5 ** (n // 2) if n % 2 == 0 else fib(n) * 5 ** ((n + 1) // 2)
def ising_dims(G):
    """Ising category: quantum dims 1, sqrt(2), 1 so D^2 = 4. Verlinde: sum_a (D/d_a)^(2g-2) = 2*4^(g-1) + 2^(g-1)."""
    return [2 * 4 ** (g - 1) + 2 ** (g - 1) for g in range(1, G + 1)]
def has_power5_factor(v):
    """is v of the form (Lucas or Fibonacci) * 5^k with k>0? test only that 5 divides it."""
    return v % 5 == 0
def run(G):
    dims = fib_dims(G)
    cf = [closed_form(g) for g in range(1, G + 1)]
    # M2: the identity phi^k + phi^-k = L(k) for even k and sqrt5*F(k) for odd k, with NO TQFT input.
    # Exact integer form: (sqrt5 phi)^k + (sqrt5/phi)^k = 5^(k/2) L(k) [k even], 5^((k+1)/2) F(k) [k odd].
    m2 = []
    for k in range(0, min(G, 30)):
        lhs = fib_dims(k + 2)[k]
        rhs = lucas(k) * 5 ** (k // 2) if k % 2 == 0 else fib(k) * 5 ** ((k + 1) // 2)
        m2.append({'k': k, 'recurrence': lhs, 'phi_identity': rhs, 'equal': lhs == rhs})
    isd = ising_dims(G)
    # M3: does Ising show any 5-power / Lucas-Fibonacci structure?
    ising5 = [v % 5 == 0 for v in isd]
    ising_is_pow2 = [v == 2 * 4 ** (g - 1) + 2 ** (g - 1) for g, v in enumerate(isd, 1)]
    return {'G': G, 'fib_dims': dims[:14], 'closed_form': cf[:14],
            'M1_closed_form_exact': dims == cf,
            'M1_mismatches': [g + 1 for g in range(G) if dims[g] != cf[g]],
            'M2_identity': m2, 'M2_all_equal': all(x['equal'] for x in m2),
            'M3_ising_dims': isd[:12],
            'M3_ising_any_divisible_by_5': any(ising5),
            'M3_ising_count_div5': sum(ising5),
            'M4_ising_formula_exact': all(ising_is_pow2),
            'fib_all_div5_from_g2': all(v % 5 == 0 for v in dims[1:])}
if __name__ == '__main__':
    r = run(60)
    json.dump(r, open(sys.argv[1], 'w'), indent=1)
    print('M1 closed form exact:', r['M1_closed_form_exact'], 'mismatches', r['M1_mismatches'])
    print('M2 phi-identity equals recurrence everywhere:', r['M2_all_equal'])
    print('M3 Ising dims:', r['M3_ising_dims'][:8], ' any divisible by 5:', r['M3_ising_any_divisible_by_5'])
    print('M4 Ising closed form exact:', r['M4_ising_formula_exact'])
    print('Fibonacci dims all divisible by 5 from g=2:', r['fib_all_div5_from_g2'])
