# 32 — E17ad: is period 3 special among periodic neutral weightings?
*Gary NOMEREMORTAL Mason · DCF · 31 Dec 2026 · development, not graded, record unchanged*

## 1. Setup and closed form
For weights w of period m summing to 0 on the remainders r_k = q^k mod n (m ∣ c): T_w = Σ_{k<c} w_{k mod m} r_k ≡ P(q)·(q^c−1)/(q^m−1) (mod n), P(q) = Σ w_i q^i. This is the same geometric-series argument as note 27, and it held in every one of the cases below (assertion in the script, 0 failures). So T_w = 0 requires n ∣ P(q)(q^c−1)/(q^m−1).
Weights: A = (1,−1,0,…,0); B = (1,…,1,−(m−1)).

## 2. Data [development; n = 400…1000, bases 2–12, a ≤ 6; all cases with m ∣ c]
| m | w | cases | vanish share | condition holds | share when it holds | vanishings when it fails |
|---|---|---|---|---|---|---|
| 2 | A=B | 8,464 | 0.286 | 0.664 | 0.431 | 0 |
| 3 | A | 5,680 | 0.327 | 0.657 | 0.499 | 0 |
| 3 | B | 5,680 | 0.271 | 0.738 | 0.367 | 0 |
| 4 | A | 4,022 | 0.247 | 0.541 | 0.456 | 0 |
| 4 | B | 4,022 | 0.174 | 0.557 | 0.312 | 0 |
| 5 | A | 3,340 | 0.354 | 0.678 | 0.522 | 0 |
| 5 | B | 3,340 | 0.251 | 0.733 | 0.343 | 0 |
| 6 | A | 3,512 | 0.181 | 0.393 | 0.459 | 0 |
| 6 | B | 3,512 | 0.117 | 0.459 | 0.254 | 0 |
| 7 | A | 2,041 | 0.432 | 0.757 | 0.570 | 0 |
| 7 | B | 2,041 | 0.297 | 0.808 | 0.368 | 0 |
| 8 | A | 1,611 | 0.275 | 0.503 | 0.546 | 0 |
| 8 | B | 1,611 | 0.175 | 0.525 | 0.333 | 0 |

## 3. Reading
- **m = 3 is not special.** Its shares (0.33 and 0.27) sit between m = 2 (0.29) and m = 5 (0.35, 0.25), and well below m = 7 (0.43).
- The pattern is by arithmetic of m, not by m = 3: prime m give the highest shares, composite m (4, 6, 8) the lowest, with m = 6 the lowest of all. This follows the condition column: for composite m, q^m − 1 has more factors, so n ∣ P(q)(q^c−1)/(q^m−1) holds less often. Within each m, A (two nonzero weights) vanishes more often than B (all weights nonzero), as expected since A gives a sparser sum.
- In all 13 rows, **0** vanishings occur when the congruence condition fails, so the necessary condition is the common gate for every period.
- Consequence for the colour question (note 31): a triality reading would need m = 3 to stand out. It does not, so the colour analogy stays heuristic.

## Summary
For neutral period-m weights the same geometric-series congruence gates vanishing for every m = 2…8 (0 exceptions), and the vanishing share is set by the arithmetic of m (prime above composite, sparse weights above dense) with period 3 sitting in the middle. Period 3 is not distinguished, so these sums give no support for a triality-specific structure.

## Potential leads for future research
- **[E17ae Cube-root eigenmode]** test exact eigenmode sums in ℤ[ω]/(p), p ≡ 1 mod 3, where ω exists mod p; the only integer-free version of ℤ/3.
- **[E17af Prime m and c]** explain why prime m give a higher "condition holds" fraction: quantify P(m ∣ c) and the gcd(q^m−1, n) structure.
- **[E17ab / E17ac]** 1/√c spread of t; blind round L4325 on n = 5001–7000.
- **[E17z / E17s]** 2∥n case; split structure.
