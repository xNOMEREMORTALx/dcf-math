# 22 · Lead E17i: The Non-Complementary Vanishing Is Far Above Chance and Only Occurs for Composite n

**Author:** Gary NOMEREMORTAL Mason · DCF · 31 December 2026 · development, not graded; not a round; record unchanged. Scripts: `tools/dcf_E17i_null_baseline.py`, `tools/dcf_E17i_prime_vs_composite.py` (same L4189 range: bases 2–16, n = 400…1500, a ≤ 6, c = L/a even).

## Results [VERIFIED by script; exploratory, null seed fixed 20261231]
1. **Baseline.** For each non-complementary case I shuffled the same c remainder values 20 times and counted how often the alternating sum was 0.
| class | cases | observed T = 0 share | permutation-null share |
|---|---|---|---|
| c ≡ 0 (mod 4) | 7,412 | **0.2291** | 0.0138 |
| c ≡ 2 (mod 4) | 6,979 | **0.1860** | 0.0031 |
The observed vanishing is roughly 17× (c ≡ 0) and 60× (c ≡ 2) the shuffle rate, so it is **not chance**: the orbit has structure beyond Midy complementation.
2. **Where it lives.** All 14,391 non-complementary cases have **composite n**: 2,996 of them vanish (0.2082). This is not an accident: for a prime n and even order c, q^c − 1 = (q^{c/2} − 1)(q^{c/2} + 1) forces n ∣ q^{c/2} + 1 (complementarity), so non-complementary even-order cases cannot occur for prime n.

## Reading
The "unexplained" part of L4189's vanishing is a composite-modulus phenomenon: n = n₁·n₂ with the orbit complementary modulo a factor but not modulo n. A candidate explanation is a Chinese-remainder pairing of the orbit, but I have not derived it or tested it; the finding here is the empirical size (above shuffle chance) and the exact composite-only fact.

## Summary
Non-complementary vanishing of the alternating block sum is 17–60 times a shuffle baseline and occurs only for composite n (20.8% of 14,391 cases); for prime n every even-order case is complementary.

## Potential leads for future research
- **[E17l CRT pairing]** test, pre-registered, whether T = 0 in non-complementary cases iff for some proper divisor d of n the orbit mod d is complementary and the quotient condition holds (e.g. n = d·e with q^{c/2} ≡ −1 mod d); derive the exact criterion.
- **[E17m Prime powers]** check n = p^k separately (orbit lifting).
- **[E17j]** Fourier modes of the period (higher Bernoulli numbers).
