# 19 · Leads E17b / E17c: Other Bases (confirmed) and the Index-2 Case (no simple link)

**Author:** Gary NOMEREMORTAL Mason · DCF · 31 December 2026 · development, not graded; not a round; record unchanged. Script: `tools/dcf_E17bc_bases_and_index2.py`.

## E17c — other bases [VERIFIED numerically, exploratory]
For base b and primes p ≡ 3 (mod 4), p < 1500, with b a primitive root mod p, the alternating digit sum S = Σ_{k<p−1}(−1)^k d_k of the period of 1/p satisfies **S = −(b+1)·h(−p)** (k from 0; class number h by counting reduced forms).
| base | primes tested | mismatches |
|---|---|---|
| 2 | 43 | 0 |
| 3 | 38 | 0 |
| 5 | 46 | 0 |
| 6 | 49 | 0 |
| 7 | 45 | 0 |
| 10 | 45 | 0 |
| 11 | 43 | 0 |
| 12 | 36 | 0 |
This is Girstmair's theorem in each base (note 18). Nothing new.

## E17b — the index-2 case (10 has order (p−1)/2, p ≡ 3 mod 4) [exploratory, negative]
80 primes below 3000. The period length m = (p−1)/2 is odd, so L4189's even-c identity does not apply directly and S, T are defined over one period only. I tried a linear relation S = α·h(−p) + β·h(−5p) + γ:
- Least squares over all 80 primes: coefficients (0.476, −0.022, 3.235), **R² = 0.013**: no linear relation.
- (An exact 3-point fit generalised to 3 of 80 primes, as expected from a 3-parameter fit.)
Girstmair's results for this case concern digit **frequencies** in terms of h(−p) and h(−5p), not the alternating sum, so this negative says only that the alternating sum over one odd-length period is not a simple linear function of those two class numbers. It was not pre-registered and is not evidence about his theorems.

## Summary
The class-number formula for the alternating digit sum holds in every base tested (8 bases, 0 mismatches over 345 prime–base cases); the index-2 case has no simple linear class-number relation for the alternating sum (R² = 0.013, n = 80).

## Potential leads for future research
- **[E17e Frequencies]** test Girstmair's digit-frequency formulas for the index-2 case (needs the exact statement from his arXiv paper, which I have not read in full).
- **[E17f Two periods]** for odd m use c = 2m (two periods, even c) so the L4189 identity applies; compute T there and relate to h(−p).
- **[E17g Lean]** formalise T = Σ_{a<p}(a/p)·a for a primitive-root p once Mathlib has a usable quadratic Gauss-sum/Bernoulli bridge (not checked).
