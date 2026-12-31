# 18 · Lead E17 / G-1h: T Is a Class-Number Sum for Full-Reptend Primes (Known: Girstmair 1994)

**Author:** Gary NOMEREMORTAL Mason · DCF · 31 December 2026 · development, not graded; not a round; record unchanged

## Result [VERIFIED numerically; the identity itself is a published theorem]
Take base 10, block size a = 1, n = p a prime with 10 a primitive root (full-reptend prime), r_k = 10^k mod p, T = Σ_{k<p−1}(−1)^k r_k (the L4189 quantity).
- Because 10 is a primitive root, k ↦ (−1)^k is a character on (ℤ/p)^×; it is the quadratic (Legendre) character. So T = Σ_{a=1}^{p−1} (a/p)·a = p·B₁,χ, a generalised Bernoulli number.
- For p ≡ 1 (mod 4) the character is even and T = 0. For p ≡ 3 (mod 4), p > 3, T = −p·h(−p), with h(−p) the class number of ℚ(√−p).
- With the L4189 identity n·S = T·(10+1): the alternating digit sum S = Σ(−1)^k d_k of the period of 1/p equals **−11·h(−p)** for p ≡ 3 (mod 4) and **0** for p ≡ 1 (mod 4).
- Checked by script `tools/dcf_E17_girstmair_check.py` against an independent class-number count (reduced binary quadratic forms) for **all 218 full-reptend primes below 4000: 0 mismatches**; also T·11 = p·S and S equals the directly computed digit alternating sum for each. Examples: p = 7 gives T = −7 (h = 1); 19 gives −19; 23 gives −69 (h = 3); 131 gives −655 (h = 5).

## Literature [L]
This is Girstmair's theorem (Acta Arith. 67 (1994)): for p ≡ 3 (mod 4), p ≥ 7, and g a primitive root, Σ(−1)^n x_n = (g+1)·h(−p) for the g-adic digits x_n of 1/p (his sign convention starts the index at n = 1, so it is the negative of my k-from-0 convention). Later work extends it (Murty–Thangadurai, 2011, and Girstmair's recent arXiv papers on digit frequencies). **So E17 is closed as "known"; my contribution is only the link to the L4189 remainder-orbit sum T.** The DCF reading "the vanishing of S is a remainder-orbit property" gets a number-theoretic explanation here: for full-reptend primes, S = 0 exactly when p ≡ 1 (mod 4), and otherwise S ≠ 0 measures the class number.

## Limits
- Full-reptend primes only. For primes where 10 has smaller even order, T is a sum over a subgroup and is not a full Bernoulli number; Girstmair and later authors treat order (p−1)/2, which is not tested here.
- Not formalised in Lean (class numbers are not available in a usable form in Mathlib); the derivation T = p·B₁,χ is standard and I did not machine-check it.

## Summary
For full-reptend primes the L4189 quantity T is p times a Bernoulli number of the quadratic character, which gives S = −11·h(−p) (p ≡ 3 mod 4) or 0 (p ≡ 1 mod 4); verified on 218 primes and identified with Girstmair's 1994 theorem.

## Potential leads for future research
- **[E17b Index-2 case]** primes where 10 has order (p−1)/2: test T against h(−p) and h(−5p) (Girstmair's recent frequency theorems use these two class numbers).
- **[E17c Other bases]** repeat with base 2, 3, 7 full-reptend primes and S = −(b+1)·h(−p).
- **[E17d Digit sum DR]** the class number h(−p) is odd for prime p ≡ 3 (mod 4); check whether this explains the parity of S/11 across the 218 primes.
