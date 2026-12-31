# 13 · Lead G-1b: Digital Root 9 of the Period Digit Sum, Kernel-Checked for Primes 7–397

**Author:** Gary NOMEREMORTAL Mason · DCF · 30 December 2026 · **development, not graded; not a round; record unchanged**

## Result
`lean/DCF_DR9_finite.lean` (Lean 4.34.1, core only): for **all 75 primes 7 ≤ p < 400**, the digit sum S_p of one period of 1/p is positive and divisible by 9, so its digital root is 9. Odd-period primes are included (37: S=9, T=3; 31: T=15, S=54), and (S,T) = (360, 81) for p = 163. A variant with `% 9 == 1` was rejected by the kernel, and the list length is 75 (= π(400) − 3).
My first draft used `10^k % p`; Lean printed a warning that an exponent above 256 was not evaluated, so I rewrote it as long division (no exponentiation) and rechecked; the committed file is the rewrite.

## Reading
This is the finite check of the result already proved in the digit-sum report (DR(S_p) = 9 for every prime > 5, so the "framework prime has DR 9" rule selects nothing). It adds a machine check up to 400 only.

## Summary
Kernel-checked DR = 9 for 75 primes; finite, no general theorem.

## Potential leads for future research
- **[G-1a General Midy / G-1b' general DR=9]** Mathlib proof for all primes; needs Mathlib.
- **[G-1e Larger bound]** extend to p < 10,000 once a faster checker (e.g. compiled `#eval` with an independent kernel replay) is justified.
