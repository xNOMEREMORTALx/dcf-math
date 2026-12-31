# 25 · Lead E17o: The "4 | d" Exclusion Is a Theorem (T ≡ c mod 4), Proved in Lean

**Author:** Gary NOMEREMORTAL Mason · DCF · 31 December 2026 · development, not graded; not a round; record unchanged

## Result [P; Lean kernel, standard axioms only, no `sorry`; file `lean/mathlib/DCF_alt_block_identity.lean`]
- **`T_mod_four`:** if 4 ∣ n and q = bᵃ ≡ 3 (mod 4), then T = Σ_{k<c}(−1)^k (q^k mod n) ≡ c (mod 4).
  Proof: since 4 ∣ n, r_k ≡ q^k ≡ (−1)^k (mod 4), so every term (−1)^k r_k ≡ (−1)^k(−1)^k = 1 (mod 4); summing c terms gives c.
- **`T_ne_zero_of_c_two_mod_four`:** if c = 2h with h odd, T ≡ 2 (mod 4), so **T ≠ 0**, and by L4189 S ≠ 0 as well.

## What it settles
- The development rule of note 23 ("c ≡ 2 (mod 4) and 4 ∣ d never vanishes", 0 of 802 cases) is a special case: 4 ∣ d forces 4 ∣ n, and q^h ≡ −1 (mod 4) with h odd forces q ≡ 3 (mod 4). The theorem is **more general**: it needs only 4 ∣ n, q ≡ 3 (mod 4) and c ≡ 2 (mod 4), with no split condition.
- Empirical check (not a test of the theorem): over bases 2–16, n = 400…3000 with 4 ∣ n and q ≡ 3 (mod 4): 3,347 even-c cases, T ≡ c (mod 4) in all 3,347; the 1,575 cases with c ≡ 2 (mod 4) have 0 vanishings.
- So the E17o blind round is **not needed**: a proof replaces a test. The unexplained vanishing is therefore confined further: no vanishing if 4 ∣ n, q ≡ 3 (mod 4), c ≡ 2 (mod 4).

## Limits
- This explains one 2-adic obstruction, not why the remaining roughly 20% of split cases vanish. The analogous obstructions at 8 and higher powers of 2, or modulo 3, have not been looked for yet.

## Summary
An exact mod-4 congruence T ≡ c explains and generalises the "4 | d never vanishes" observation; it is machine-checked.

## Potential leads for future research
- **[E17t Other small-modulus obstructions]** search for congruences of T modulo 3, 8, 5 given the residues of q and the divisibility of n (a systematic search with a proof for each hit; each found congruence is a proved exclusion rule).
- **[E17r Sign asymmetry]** B > 0 versus B < 0.
- **[E17p]** recursive 2-adic pairing criterion.
