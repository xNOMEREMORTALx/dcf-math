# 15 · Lead G-1d: Weyl-Vector Facts Proved for All n

**Author:** Gary NOMEREMORTAL Mason · DCF · 31 December 2026 · development, not graded; not a round; record unchanged

## Result [VERIFIED by the Lean kernel; Lean 4.34.1 + Mathlib v4.34.1; standard axioms only; no `sorry`]
File `lean/mathlib/DCF_weyl_vector_general.lean`, for GL_n (root system A_{n−1}) with doubled Weyl-vector coordinates 2ρ_i = n−1−2i, i = 0…n−1:
1. `strange_formula`: 3·Σ(n−1−2i)² = n(n²−1) for every n ∈ ℕ, i.e. |ρ|² = n(n²−1)/12 (the Freudenthal–de Vries value for sl_n, h = n, dim = n²−1). Proof: closed form of Σ(c−2i)² by induction, then c = n−1 and `ring`.
2. `rho_in_root_lattice_iff`: for n ≥ 1, every 2ρ_i is even ⇔ n is odd. So ρ lies in the root lattice Q (integer coordinates, sum zero) exactly for odd n, matching the n = 2…11 enumeration of file 10.
3. `rho_sum_zero`: the coordinates sum to 0, so ρ is in the root hyperplane.

## Reading
This is the formal version of the arithmetic behind `Challenge.lean`'s bounds (n³−n)/24 = |ρ|²/2 and (n³−n)/12 = |ρ|². It proves the identity, not that the repository's formal statements use it correctly; I did not trace those statements' proofs.

## Summary
The Weyl-vector norm and parity facts used in the gln intake now hold for all n by machine-checked proof.

## Potential leads for future research
- **[G-1g]** Formalise "ρ ∈ root lattice" as membership in the integer sum-zero lattice and the full weight/root coset statement P/Q = ℤ_n.
- **[G-1c]** Triality theorem (needs a formal Tonnetz-torus definition).
- **[G-1e/G-1f]** Master weighted-digit-sum law and n·S = T·(bᵃ+1).
