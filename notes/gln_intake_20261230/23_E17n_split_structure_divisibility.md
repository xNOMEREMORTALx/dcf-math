# 23 · Lead E17n: Structure of the "Split" Cases: T Is Divisible by d or e (Proved), and a Second Structure Is Still Missing

**Author:** Gary NOMEREMORTAL Mason · DCF · 31 December 2026 · development, not graded; not a round; record unchanged. Script: `tools/dcf_E17n_split_structure.py`. **All of n = 400…3000 is now seen data (L4317 used 1501…3000), so everything below is development.**

## 1. A proved divisibility [P, Lean kernel; standard axioms only]
Let c = 2h, q = bᵃ, r_k = q^k mod n, T = Σ_{k<c}(−1)^k r_k. In a 'split' case write d for the product of the prime-power factors of n where x = q^h ≡ −1, and e for those where x ≡ +1 (n = d·e, coprime).
`T_dvd_of_half` (in `lean/mathlib/DCF_alt_block_identity.lean`): if m ∣ n and q^h ≡ (−1)^(h+1) (mod m) then m ∣ T. So:
- c ≡ 0 (mod 4) (h even): **d ∣ T**, since r_k + r_{k+h} ≡ 0 (mod d);
- c ≡ 2 (mod 4) (h odd): **e ∣ T**, since r_k − r_{k+h} ≡ 0 (mod e).
Proof: T = Σ_{k<h}(−1)^k (r_k + (−1)^h r_{k+h}) and each bracket is ≡ 0 modulo m.
Checked empirically on all 32,983 split cases of n = 400…3000: **0 exceptions** (17,301 with c ≡ 0, 15,682 with c ≡ 2 mod 4).
This explains complementarity (d = n) as the extreme case and shows the vanishing sum T/m is an alternating sum of h integers.

## 2. What does **not** explain the vanishing [exploratory]
- A random-walk model predicts the vanishing share should fall as the other factor grows (more possible step values). It does not: for the cofactor ≥ 51 the share is 0.243 (c ≡ 0) and 0.248 (c ≡ 2), the same as for small cofactors. So the vanishing is **structural, not a random-walk coincidence**, which fits the 58× shuffle result of L4317.
- Hypothesis (untested): the cofactor orbit has its own pairing at a deeper level (a recursion through the 2-adic valuation of the orbit lengths).

## 3. A new candidate rule [development; not tested blind]
For c ≡ 2 (mod 4) and 4 ∣ d: **0 of 802 cases vanish** (and 0 of 178 with 8 ∣ d); the other c ≡ 2 cases vanish 2,987 of 14,880 (0.2007). It has no proof yet. A blind round on n > 3000 (or a new base range) would test it.

## Summary
Proved that in every split case T is divisible by d (c ≡ 0 mod 4) or e (c ≡ 2 mod 4), checked on 32,983 cases; the remaining vanishing is not random-walk-like, and a new candidate exclusion (c ≡ 2 mod 4 with 4 ∣ d never vanishes, 0 of 802) is ready for a blind test.

## Potential leads for future research
- **[E17o Blind round for the 4 | d rule]** pre-register on n = 3001…5000: for c ≡ 2 (mod 4), 4 ∣ d, T ≠ 0 in all cases; prove it if it holds.
- **[E17p Recursive pairing]** derive a criterion from the 2-adic structure of the orbit lengths modulo d and e.
- **[E17m]** prime powers pᵏ.
