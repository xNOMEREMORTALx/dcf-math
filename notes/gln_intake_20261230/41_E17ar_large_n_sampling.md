# 41 — E17ar: sampling the vanishing share at n = 10⁴, 3·10⁴, 10⁵, 10⁶
*Gary NOMEREMORTAL Mason · DCF · 2 Jan 2027 · development, not graded; predictions below were written into the script header before the run; nothing enters the record*

## 1. Method
For n drawn at random from a window (seed 20270102 + window start), bases 2–16, a ≤ 6, c = L/a even, keep cases with n ∣ (q^c−1)/(q+1) (tested as q^c ≡ 1 mod n(q+1)); T = Σ(−1)^k (q^k mod n), remainders built by vectorised doubling (checked against direct computation). Period L from `n_order`. Same case definition as note 30 and the graded rounds, but **all** n ∣ M cases (not only non-complementary).

## 2. Results and the forms' predictions (from note 40's fits, stated before the run)
| window | n sampled | n ∣ M cases | vanish | share | power law | a+b/ln n | a+b/√ln n | A/(ln n)^k | A/(ln n−c) |
|---|---|---|---|---|---|---|---|---|---|
| 9,000–11,000 | 1,500 | 22,003 | 5,936 | **0.2698** | 0.273 | 0.275 | 0.274 | 0.276 | 0.277 |
| 27,000–33,000 | 1,500 | 23,424 | 5,366 | **0.2291** | 0.228 | 0.235 | 0.229 | 0.238 | 0.241 |
| 90,000–110,000 | 1,500 | 24,440 | 4,679 | **0.1914** | 0.186 | 0.199 | 0.187 | 0.210 | 0.211 |
| 900,000–1,100,000 | 400 | 7,401 | 1,064 | **0.1438** | 0.127 | 0.148 | 0.122 | 0.162 | 0.171 |
Sampling errors are about 0.003 (10⁴–10⁵) and 0.004 (10⁶). The two forms that fit best through n = 9,000 (power law, √ln) were right at 3·10⁴ and close at 10⁵ (0.186 vs 0.191) but fell 4σ short at 10⁶; a + b/ln n was off by about 3σ at 10⁵ and within 1σ at 10⁶; the forms with a slow tail (A/(ln n)^k, A/(ln n − c)) were too high everywhere above 10⁵.

## 3. Refit with all fifteen points (χ² per 13 d.f.)
| form | parameters | χ² |
|---|---|---|
| a + b/ln n | a = −0.124, b = 3.652 | **21.0** |
| a + A/ln ln n | 1.940, −0.601 | 22.1 |
| A n^(−k) | 1.184, k = 0.1585 | 31.4 |
| A/(ln n)^k | 6.905, k = 1.459 | 32.9 |
| a + b/√ln n | −0.505, 2.368 | 33.6 |
| A/(ln n − c) | 1.763, c = 2.656 | 64.3 |
| A/(ln ln n)^k | 3.401, k = 3.183 | 66.1 |
| a + b/ln n + c/ln² n | third term −0.392 | 21.0 (12 d.f.; no gain) |
Through n = 10⁶ the best description is the three-number formula **share ≈ −0.124 + 3.65/ln n**, but this cannot hold forever (it reaches 0 at ln n ≈ 29, n ≈ 6·10¹²) and the fit still leaves χ² = 21 for 13 d.f. No form is derived; the conclusion is empirical: the share keeps falling, about 0.27 → 0.19 → 0.14 for each tenfold step from 10⁴ to 10⁶.

## Summary
Sampled n near 10⁴, 3·10⁴, 10⁵ and 10⁶ give vanishing shares 0.270, 0.229, 0.191 and 0.144. The slow-tail forms overestimate, the power law underestimates at 10⁶, and a + b/ln n fits the fifteen points best (χ² 21/13). The share continues to decline with no sign of a plateau.

## Potential leads for future research
- **[E17as Tail shape]** sample n near 10⁷ (c up to millions makes each case heavier; restrict to n with few large-c cases) to see whether the share keeps falling towards 0.10 (a + b/ln n: 0.103) or bends.
- **[E17at Why]** a falling share means the structural (pairing-type) vanishings thin out relative to n ∣ M cases; measure the composition of the vanishing set by type (complementary 2∥n, split by ω) at 10⁶ to see which families lose share.
- **[E17aq Graded round]** n = 9001–11000 now has a sampled value 0.270 (development) to compare with; a graded round could use sampled n at 10⁵ with the a + b/ln n prediction 0.199 and the power-law 0.186 as competing pre-registered bands.
- **[E17z / E17s / E17an]** 2∥n case, split structure, cofactor mechanism.
