# 42 — E17at: which families lose share, and why the complementary part declines
*Gary NOMEREMORTAL Mason · DCF · 2 Jan 2027 · development, not graded; nothing enters the record*

Cases: n sampled at random near 10⁴, 10⁵, 10⁶ (1500, 1500, 400 n; bases 2–16, a ≤ 6), keeping n ∣ (q^c−1)/(q+1).

## 1. Share and weight of each family
| family | n ≈ 10⁴: fraction / share | n ≈ 10⁵ | n ≈ 10⁶ |
|---|---|---|---|
| complementary, c ≡ 0 mod 4 | 0.121 / **1.000** | 0.078 / 1.000 | 0.048 / 1.000 |
| complementary, c ≡ 2, odd n | 0.115 / **0.000** | 0.095 / 0.000 | 0.056 / 0.000 |
| complementary, c ≡ 2, 2∥n | 0.030 / 0.268 | 0.024 / 0.140 | 0.019 / 0.092 |
| non-complementary, ω(n) = 2 | 0.374 / 0.164 | 0.304 / 0.113 | 0.305 / 0.076 |
| non-complementary, ω = 3 | 0.297 / 0.239 | 0.363 / 0.138 | 0.389 / 0.075 |
| non-complementary, ω ≥ 4 | 0.062 / 0.273 | 0.136 / 0.172 | 0.183 / 0.102 |
(n ≈ 10⁵ and 10⁶ rows have 24,351 and 7,413 cases; 10⁴: 22,424 cases. The ω ≥ 4 share and the 2∥n counts at 10⁶ rest on 141–1,356 cases, so errors up to ±0.03.)

## 2. Two components of the decline
1. **The fully vanishing family thins out.** The complementary c ≡ 0 mod 4 family (always vanishes) falls from 12.1% of cases to 7.8% to 4.8%. That alone accounts for 0.121 − 0.048 = 0.073 of the total drop (0.270 → 0.144 = 0.126), i.e. 58%.
2. **Every other family also declines** (ω = 2: 0.164 → 0.113 → 0.076; ω = 3: 0.239 → 0.138 → 0.075; the 2∥n family 0.268 → 0.092). This part, the remaining 42%, is still unexplained.

## 3. Why the complementary fraction thins out (explained)
Probability that an n ∣ M case is complementary, by number of distinct prime factors ω(n) (sampled n ≈ 10⁵ and 10⁶, 3000 and 800 n):
| ω(n) | P(complementary), n ≈ 10⁵ | n ≈ 10⁶ | P(compl. and c ≡ 0 mod 4) at 10⁵ / 10⁶ |
|---|---|---|---|
| 1 | 1.000 | 1.000 | 0.473 / 0.490 |
| 2 | 0.175 | 0.184 | 0.072 / 0.076 |
| 3 | 0.035 | 0.030 | 0.012 / 0.011 |
| 4 | 0.008 | 0.007 | 0.002 / 0.002 |
- For fixed ω these probabilities are **the same at 10⁵ and 10⁶**: the complementary family does not depend on the size of n, only on how many prime factors n has. They are close to 0.18^(ω−1) (0.18, 0.033, 0.006).
- For prime-power n (ω = 1) complementarity is automatic when c is even (q^{c/2} is a square root of 1 ≠ 1 mod a prime power), so 100%; for each extra prime factor the condition "q^{c/2} ≡ −1 modulo every prime-power factor" requires matching 2-adic valuations of the orders (roughly a 1 in 5 event).
- The mix of ω in n moves slowly upward with n (ω = 1: 8.9% → 7.5% of n from 10⁵ to 10⁶; ω ≥ 4: 21% → 27%), as expected since the mean of ω(n) grows like ln ln n. So the complementary part of the decline follows ln ln n, which is why forms in ln ln n (a + A/ln ln n, χ² 22) fit the fifteen points as well as a + b/ln n (note 41).

## Summary
The vanishing share falls for two reasons. The always-vanishing complementary family (c ≡ 0 mod 4) shrinks because its probability is about 0.18^(ω−1) and the typical number of prime factors of n grows like ln ln n (58% of the drop, and explained). The other families lose share for a reason not yet found (42%).

## Potential leads for future research
- **[E17au Derive 0.18]** compute P(complementary | ω = 2) exactly: n = p·r, need v₂(ord_p q) = v₂(ord_r q) and the order condition; expect a value from a sum over 2-adic valuations of orders (for random primes, P(v₂ match) = Σ 2^(−2j) style ≈ 1/3 times the n ∣ M condition).
- **[E17av Non-complementary decline]** study the ω = 2 non-complementary family (0.164 → 0.076) through the cofactor classes of note 37 at n ≈ 10⁶.
- **[E17aq Graded round]** use the ω-resolved predictions (family fractions from the table, shares by family) as the pre-registered bands at n ≈ 10⁵.
- **[E17z / E17s / E17an]** 2∥n case, split structure, cofactor mechanism.
