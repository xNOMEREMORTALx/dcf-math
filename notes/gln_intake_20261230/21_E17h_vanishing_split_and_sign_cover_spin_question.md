# 21 · Lead E17h (split of the L4189 vanishing cases) and the Question: Does the Sign Cancellation Connect to Spin?

**Author:** Gary NOMEREMORTAL Mason · DCF · 31 December 2026 · development, not graded; not a round; record unchanged. Script: `tools/dcf_E17h_L4189_vanishing_split.py` (reruns the L4189 range: bases 2–16, n = 400…1500, block size a ≤ 6, c = L/a even).

## 1. Split of the vanishing cases [VERIFIED; reproduces the L4189 totals exactly: 20,668 cases, 5,676 with S = 0, 2,503 Midy-complementary]
| class | cases | T = 0 (S = 0) | share |
|---|---|---|---|
| c ≡ 0 (mod 4), complementary (n ∣ q^{c/2}+1) | 2,503 | 2,503 | **1.000** |
| c ≡ 0 (mod 4), not complementary | 7,412 | 1,698 | 0.229 |
| c ≡ 2 (mod 4), complementary | 3,774 | 177 | 0.047 |
| c ≡ 2 (mod 4), not complementary | 6,979 | 1,298 | 0.186 |
The 3,173 "unexplained" vanishings of L4189 are 1,698 + 177 + 1,298. So:
- complementary with c ≡ 0 (mod 4) forces T = 0 (the proved Midy case, 100%);
- complementary with c ≡ 2 (mod 4) vanishes only 4.7% of the time (there pairing gives T = 2Σ_{k<c/2}(−1)^k r_k − n, which rarely cancels);
- the other cases vanish at 18.6–22.9%, a rate that I did not compare with a random-orbit model, so I cannot say whether it is above chance.

## 2. The spin question
**Short answer: there is a precise mathematical structure here that has the same shape as the spin-½ / integer-spin split, but nothing in this repository or my checks supports a physical connection, and it can only mimic the parity of 2s, not the difference between spin 1 and spin 2.**

What is exact:
- The sign (−1)^k is a character of ℤ. It descends to ℤ/c only if c is even. If the remainder orbit has odd period m, the sign is not single-valued on the orbit: going once round the orbit changes the sign. It becomes single-valued only on the doubled orbit of length 2m (a double cover of ℤ/m by ℤ/2m). Over the doubled orbit, summing a sign-twisted function gives 0 (note 20; this is orthogonality of a non-trivial character of ℤ/2).
- Spin-½ has the same shape: a rotation by 2π acts as −1, the state is single-valued only on the double cover SU(2) → SO(3), and averaging a sign-twisted quantity over the full double cover gives 0.
- So "odd orbit period ↔ sign needs a double cover ↔ cancellation over two periods" is a clean analogue of "half-integer spin ↔ 2π gives −1 ↔ need 4π". For even period, the sign is single-valued, like integer spin.

What is not supported:
- This structure appears for **any** sequence with a ±1 grading (a ℤ/2 character); it is not special to 1/n or to DCF. Physics-side parity (spin-statistics, Berry phase, spinors) is a different object that shares the group ℤ/2.
- Distinguishing spin 1 from spin 2 needs characters of order larger than 2 (phases e^{ijθ} with j = 1, 2) and an actual rotation group acting; the alternating sum is only the j = c/2 (Nyquist) Fourier mode of the period, which is a ℤ/2 character. The other Fourier modes of the period (the "spectral Midy" modes of earlier rounds) are the natural place to look for a j-labelled family, but I have no result connecting them to helicity or to a specific spin.
- To make it a testable DCF claim one needs: a defined physical quantity with a ℤ/2 grading, a map from n (or its period) to that quantity stated before computing, and a pre-registered prediction; none of these exists yet.

## Summary
The L4189 vanishing cases split as complementary c ≡ 0 (mod 4) (always vanish, 2,503), complementary c ≡ 2 (mod 4) (4.7%) and non-complementary (18.6–22.9%). The sign cancellation is the ℤ/2 double-cover structure, formally parallel to the half-integer / integer spin dichotomy, but the parallel is generic to ℤ/2 gradings and says nothing about spin 1 versus spin 2.

## Potential leads for future research
- **[E17i Random-orbit baseline]** compare the 18.6–22.9% non-complementary vanishing rates with a random-orbit model of the same cycle lengths.
- **[E17j Fourier modes]** compute the DFT of the 1/n period at every index j for the full-reptend primes and test (pre-registered) whether the class-number law extends to the other odd characters (the Bernoulli numbers B₁,χ for χ of order > 2 appear in Girstmair-type formulas for higher index; this is the real number-theoretic route to "higher j").
- **[E17k Spin hypothesis]** only if a physical ℤ/2-graded quantity and a prior map to n are stated; otherwise leave as analogy.
