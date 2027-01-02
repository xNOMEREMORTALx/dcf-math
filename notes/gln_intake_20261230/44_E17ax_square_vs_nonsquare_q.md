# 44 — E17ax: the decline split by whether q = bᵃ is a perfect square
*Gary NOMEREMORTAL Mason · DCF · 2 Jan 2027 · development, not graded; nothing enters the record*

Cases with n ∣ (q^c−1)/(q+1), c even, n sampled near 10⁴ (1,500 n), 10⁵ (1,500 n) and 10⁶ (400 n), bases 2–16, a ≤ 6. "Square q" means bᵃ is a perfect square (b a square, or a even).

| n ≈ | q | cases | share T = 0 (all) | complementary: share (cases) | non-complementary: share (cases) |
|---|---|---|---|---|---|
| 10⁴ | non-square | 12,333 | **0.295** | 0.481 (3,812) | 0.211 (8,521) |
| 10⁴ | square | 9,902 | **0.250** | 0.442 (2,076) | 0.199 (7,826) |
| 10⁵ | non-square | 13,424 | **0.224** | 0.475 (3,418) | 0.138 (10,006) |
| 10⁵ | square | 10,927 | **0.173** | 0.467 (1,929) | 0.110 (8,998) |
| 10⁶ | non-square | 3,826 | **0.174** | 0.516 (742) | 0.091 (3,084) |
| 10⁶ | square | 3,596 | **0.109** | 0.457 (477) | 0.055 (3,119) |

**Reading.**
- Both classes decline with n, but **square q declines faster**: from 10⁴ to 10⁶ the overall share keeps 59% of its value for non-square q (0.295 → 0.174) and 43% for square q (0.250 → 0.109). The gap between them grows from 0.045 to 0.065.
- The complementary families (which include the always-vanishing c ≡ 0 mod 4 and the never-vanishing odd-n c ≡ 2 cases) hold steady at about 0.45–0.52 in both classes. The decline therefore sits in the non-complementary cases: non-square 0.211 → 0.091 (×0.43), square 0.199 → 0.055 (×0.28).
- The complementary fraction of cases is higher for non-square q (31% at 10⁴, 19% at 10⁶) than for square q (21%, 13%), consistent with note 43 (0.202 vs 0.137 for ω = 2).
- The combined curve of note 41 is therefore a mixture of two curves that decline at different rates, and a fit to the mixture depends on the mix of (b, a) used: the bases 2–16 with a ≤ 6 contain 6 squares of b and all even a.

## Summary
The decline of the vanishing share is present for both square and non-square q = bᵃ but is steeper for squares, almost entirely through the non-complementary cases (non-square ×0.43, square ×0.28 from 10⁴ to 10⁶). The shape fitted in note 41 belongs to the particular (b, a) mix and should not be read as universal.

## Potential leads for future research
- **[E17ay Fit per class]** fit the best form (a + b/ln n) separately for square and non-square q and check whether the slopes b differ; the graded round at n ≈ 10⁵ should state its predictions per class (0.224 non-square, 0.173 square at n ≈ 10⁵; these are development values).
- **[E17az Why squares fall faster]** for square q the order c of q in each prime factor has 2-adic valuation below its maximum, so fewer factorisations match (note 43); test a direct count of matching valuations.
- **[E17aw / E17av / E17aq]** reciprocity correction, ω = 2 non-complementary decline, graded round near 10⁵.
- **[E17z / E17s / E17an]** 2∥n case, split structure, cofactor mechanism.
