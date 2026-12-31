# 30 — E17aa: how the vanishing share among n ∣ (q^c−1)/(q+1) falls with n
*Gary NOMEREMORTAL Mason · DCF · 31 Dec 2026 · development, not graded, record unchanged*

## 1. Data [bases 2–16, a ≤ 6, even-c cases, n = 500…4999; bins of 500 (the 3000–4999 bins include the L4321 cases, so they are no longer blind)]
Among cases with n ∣ M (M = (q^c−1)/(q+1)), the share with T = 0:

| n bin | even-c cases | n∣M | vanish | share | non-compl. n∣M | share·ln(n_mid) |
|---|---|---|---|---|---|---|
| 500–999 | 9224 | 6189 | 2640 | 0.4266 | 3750 | 2.824 |
| 1000–1499 | 9586 | 6541 | 2492 | 0.3810 | 4199 | 2.717 |
| 1500–1999 | 9586 | 6501 | 2407 | 0.3703 | 4364 | 2.765 |
| 2000–2499 | 9941 | 6891 | 2331 | 0.3383 | 4645 | 2.611 |
| 2500–2999 | 9834 | 6790 | 2339 | 0.3445 | 4681 | 2.728 |
| 3000–3499 | 10105 | 7068 | 2421 | 0.3425 | 4931 | 2.770 |
| 3500–3999 | 9999 | 6939 | 2163 | 0.3117 | 4929 | 2.565 |
| 4000–4499 | 10260 | 7248 | 2287 | 0.3155 | 5119 | 2.636 |
| 4500–4999 | 10110 | 7074 | 2194 | 0.3101 | 5079 | 2.626 |

Fit share = -0.099 + 3.460/ln n, R² = 0.956; the one-parameter form share ≈ 2.7/ln n is within ±0.1 of share·ln n at every bin; fit extrapolation to n = 6000: 0.299.

## 2. Reading
- The share declines monotonically in broad terms: 0.43 (n ≈ 750) → 0.31 (n ≈ 4750). It is **not** a constant.
- It is roughly proportional to 1/ln n: share·ln n stays between 2.57 and 2.82 over a ninefold range of n. Fit R² = 0.956 for share against 1/ln n. This is a descriptive fit on nine bins; I have no derivation, and the 1/ln n form competes with, e.g., a slow power law n^(−0.1). Nine points over one decade cannot separate them.
- Heuristic that would make sense of a slowly falling share (not tested): T = n·t with t an integer of typical size growing with the number of terms c; vanishing is the event t = 0, whose probability falls as the spread of t grows.

## Summary
The vanishing share among n ∣ M cases falls from 0.43 at n ≈ 750 to 0.31 at n ≈ 4750, tracking about 2.7/ln n (fit R² 0.956). The two fits predict about 0.30 for n = 5001–7000; a new pre-registered round on that range would distinguish a continued decline from a plateau at 0.31.

## Potential leads for future research
- **[E17ab Spread of t]** tabulate the distribution of t = T/n (earlier: 0 for 12,751, ±1, ±2, ±3 …) against c; test whether P(t = 0) ∝ 1/√c, which would explain the decline from the size of c rather than n.
- **[E17ac Blind round L4325]** n = 5001–7000: predict the n ∣ M vanishing share in [0.27, 0.33] and that it is below the L4321 value 0.3200.
- **[E17z]** 2∥n, c ≡ 2: U = n/2 criterion.
- **[E17s]** CRT-twisted sums for the split class.
