# 33 — E17ae: the exact ℤ/3 eigenmode vanishes because of the ℤ/2 pairing
*Gary NOMEREMORTAL Mason · DCF · 31 Dec 2026 · development, not graded, record unchanged*

## 1. The test
The true cube-root-of-unity mode of the remainders is Σ ω^k r_k in ℤ[ω]; it vanishes iff the three class sums R_j = Σ_{k≡j (3)} r_k (j = 0,1,2) are equal. [Development: n = 400…1500, bases 2–16, a ≤ 6, 3 ∣ c; 14,207 cases.]
- Eigenmode vanishes in 3,199 cases (0.2252); shuffle null 15 (0.0011).
- Among cases with both single-weight conditions of note 31 holding (9,622), 0.3325 vanish; 0 vanish when they fail.

## 2. Where the vanishing comes from
| class | cases | R₀=R₁=R₂ |
|---|---|---|
| c even, **ℤ/2-complementary** (q^{c/2} ≡ −1 mod n) | 2,312 | **2,312 (100%)** |
| c even, not ℤ/2-complementary | 6,443 | 611 (0.095) |
| c odd | 5,452 | 276 (0.051) |
Splitting also by "cube-complementary" (1 + x + x² ≡ 0 mod n, x = q^{c/3}) changes nothing in the first row (all 1,342 and 970 vanish) and gives only 0.089 and 0.095 in the second.

**Proof of the 100% row.** Let c = 6j and x = q^{3j} ≡ −1 (mod n). Then r_k + r_{k+3j} = n for all k (note 29, `pair_sum`). The shift by 3j preserves k mod 3, so each class j is a union of c/6 such pairs and R_j = (c/6)·n for every j. Hence R₀ = R₁ = R₂. ∎ (pen-and-paper; not formalised.)

So **most of the ℤ/3 vanishing is the ℤ/2 pairing again**, seen through a coarser lens; the cube-complementary structure, the genuinely ℤ/3 one, adds nothing in this data. The remaining residual (0.05–0.095, far above the 0.001 null) is real but small and unexplained.

## Summary
The exact ℤ/3 eigenmode of the remainders vanishes in 22.5% of cases, but 2,312 of the 3,199 vanishings are forced by ℤ/2 complementation (proved), and the cube-complementary condition contributes nothing beyond it. With note 32 (period 3 not special) this removes the one place where triality might have shown up: no ℤ/3-specific structure is visible in these sums.

## Potential leads for future research
- **[E17ag Residual 0.05–0.095]** explain the ℤ/3 eigenmode vanishings that are not ℤ/2-complementary (611 + 276 cases): inspect whether they come from other pairings (r_{k+c/m} relations for m = 2·3 or 4·3).
- **[E17ah Generalisation]** prove: x = q^{c/2} ≡ −1 and m ∣ c/2 ⇒ every period-m class sum equal; Lean statement via `pair_sum`.
- **[E17ab / E17ac]** 1/√c; blind round L4325 on n = 5001–7000.
- **[E17z / E17s]** 2∥n case; split structure.
