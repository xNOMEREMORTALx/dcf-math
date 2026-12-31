# 26 · Lead E17t: T ≡ c (mod gcd(n, bᵃ+1)), and a Proved Necessary Condition for Vanishing

**Author:** Gary NOMEREMORTAL Mason · DCF · 31 December 2026 · development, not graded; not a round; record unchanged. Script: `tools/dcf_E17t_gcd_congruence_check.py`.

## 1. Theorem [P; Lean kernel, standard axioms only, no `sorry`; `lean/mathlib/DCF_alt_block_identity.lean`]
Let q = bᵃ, r_k = q^k mod n, T = Σ_{k<c}(−1)^k r_k.
- **`T_mod_gcd`:** if m ∣ n and m ∣ q+1 then **T ≡ c (mod m)**. Proof: m ∣ n gives r_k ≡ q^k (mod m), and q ≡ −1 (mod m) gives (−1)^k r_k ≡ 1; sum c ones. With m = gcd(n, q+1) this is the strongest form.
- **`T_zero_imp_dvd`:** if T = 0 then **m ∣ c for every such m**, i.e. gcd(n, bᵃ+1) ∣ c is **necessary** for the alternating block sum (and by L4189 for S) to vanish.
This contains the mod-4 theorem of note 25 (m = 4).

## 2. Empirical check [development; n = 400…3000, bases 2–16, a ≤ 6, 50,029 even-c cases]
- T ≡ c (mod gcd(n, q+1)): **0 failures** (as the theorem requires).
- Cases with gcd(n, q+1) ∤ c: 11,722, **0 vanish**. Cases with gcd ∣ c: 38,307, of which 12,751 vanish (0.333).
- Overlap with the earlier exclusions: among 32,983 split cases, 9,119 are removed by gcd ∤ c, leaving 23,864; the 6,923 split vanishings (3,936 with c ≡ 0 and 2,987 with c ≡ 2 mod 4, from note 23's table) are all among these, so the split vanishing share among survivors is **0.290** (6,923/23,864), up from 0.21. Of the 3,049 'mixed' cases (L4317's zero-vanishing class), the gcd condition removes only 780, so the mixed exclusion is **not** subsumed by this theorem.

## 3. What remains
The surviving vanishing share (about 29% of split cases, 33% of all cases with the gcd dividing c) is still unexplained. The same method (reduction modulo a divisor m of n) can be tried for other residue patterns: here every obstruction came from q ≡ −1 mod m; the case q ≡ +1 (mod m) gives (−1)^k r_k ≡ (−1)^k, an alternating sum that is 0 or 1 (mod m) according to c's parity, which is consistent with c even and carries no information.

## Summary
The alternating remainder sum satisfies T ≡ c modulo every common divisor m of n and bᵃ+1, proved in Lean; so vanishing requires gcd(n, bᵃ+1) ∣ c, which rules out 11,722 of 50,029 cases (all with zero vanishings), leaving a vanishing share of 0.33 among the rest.

## Potential leads for future research
- **[E17u Other residues]** look for congruences of T modulo m when q has other residues mod m (for example q a primitive cube root of unity mod 3 or 9, q ≡ 2 or 5 mod 7); the geometric sum Σ(−q)^k has a closed form, so each case is a short proof.
- **[E17v Blind round]** pre-register on n = 3001…5000: "T = 0 implies gcd(n, bᵃ+1) ∣ c" is now proved, so the useful blind prediction is the survivor share (for example in [0.25, 0.40]).
- **[E17r / E17p]** sign asymmetry; 2-adic recursion.
