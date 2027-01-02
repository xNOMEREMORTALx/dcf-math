# 46 — E17be/E17bf: family attribution redone with intervals; where 0.123 came from
*Gary NOMEREMORTAL Mason · DCF · 2 Jan 2027 · DEVELOPMENT, not graded, no record entry*

Script `tools/dcf_E17be_family_bootstrap.py`: 4,000 n per range (fresh seeds 20270111, 20270112), bases 2–16, a ≤ 6, cases with c even and n ∣ M; 95% intervals by bootstrap over whole n (1,000 resamples).

## E17bf — the 0.123
Note 42's 10⁶ column used **400 n (7,413 cases)**, a different seed and the 0.123 was the sum of three complementary-family fractions (0.048 + 0.056 + 0.019). With bootstrap error ≈ 0.02 for 400 n, the fresh values (0.175 with 1,500 n; here 0.068 + 0.072 + 0.018 = 0.159 with 4,000 n) differ from it by about 2 sd. So it was a small-sample draw, not a different case definition. The complementary fraction near 10⁶ is ≈ 0.16–0.18.

## E17be — family table (n ∣ M cases)
| | n ≈ 10⁵ | n ≈ 10⁶ |
|---|---|---|
| cases | 65,896 | 71,639 |
| overall vanishing share | 0.1914 [0.182, 0.201] | 0.1379 [0.130, 0.147] |
| complementary c ≡ 0 mod 4 (always vanishes), fraction of cases | 0.0882 [0.078, 0.098] | 0.0681 [0.060, 0.077] |
| complementary c ≡ 2, odd n (never vanishes) | 0.0934 [0.087, 0.101] | 0.0723 [0.066, 0.078] |
| complementary c ≡ 2, 2∥n | 0.0239 [0.021, 0.027] | 0.0182 [0.016, 0.021] |
| non-complementary | 0.7944 [0.780, 0.809] | 0.8413 [0.829, 0.854] |
| vanishing share, 2∥n complementary | 0.185 [0.148, 0.226] | 0.139 [0.108, 0.173] |
| vanishing share, non-complementary | 0.1243 [0.119, 0.130] | 0.0799 [0.076, 0.084] |

## Decomposition of the drop (0.1914 → 0.1379 = 0.0535)
Share = Σ (family fraction × family vanishing share):
- complementary c ≡ 0 mod 4: 0.0882 → 0.0681, **−0.0201 (38%)**
- complementary c ≡ 2, 2∥n: 0.0044 → 0.0025, −0.0019 (4%)
- non-complementary: 0.0987 → 0.0672, **−0.0315 (59%)**

This **reverses note 42's attribution** (58% from the always-vanishing family, 42% other). Note 42's 10⁵/10⁶ values for that family (0.078, 0.048) were too low at 10⁶ (0.048 vs 0.068 here) for the small-sample reason above. The supported statement now: about 38% of the decline is the complementary c ≡ 0 mod 4 family thinning (interval roughly 20–55%, from the ±0.013 on its drop), and about 59% is the non-complementary vanishing share itself falling (0.124 → 0.080, a 36% relative drop, far outside its interval). The non-complementary decline is the main unexplained piece.

## Summary
The 0.123 was a 400-n draw. With 4,000 n per range and bootstrap over n, the decline from 10⁵ to 10⁶ (0.191 → 0.138) is attributed 38% to the thinning always-vanishing complementary family and 59% to a falling vanishing share inside non-complementary cases, reversing note 42.

## Potential leads for future research
- **[E17bh Non-complementary decline]** the dominant piece: vanishing share among non-complementary n∣M cases falls 0.124 → 0.080. Split by ω(n) and by c mod 4 with bootstrap intervals at 4,000 n to see which sub-class falls.
- **[E17bi Interval on the 38%]** bootstrap the attribution fraction itself, not just the components.
- **[E17bj Third point]** same analysis at n ≈ 10⁷ (cost grows; maybe 1,000 n) to test whether non-complementary share keeps falling.
- **[E17bg]** pre-register the next graded round with ±2 sd bands from these intervals.
