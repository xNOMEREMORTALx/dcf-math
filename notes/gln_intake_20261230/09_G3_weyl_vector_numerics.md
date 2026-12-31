# 09 · Lead G-3: Weyl-Vector Numerics Behind the (n³−n)/24 Bound

**Author:** Gary NOMEREMORTAL Mason · DCF · 30 December 2026
**Status:** development analysis, **not graded**, no round number used, nothing enters the 720/1,001 record.

## 1. Question
The gln statement file uses the bounds (n³−n)/24 (Laplace eigenvalue, n=2 gives 1/4) and (n³−n)/12 (Casimir shift). Where do 12 and 24 come from, and does the A₂ (n=3) case link to our Tonnetz work?

## 2. Result [VERIFIED, exact rational arithmetic, n = 2…12]
For GL_n (root system A_{n−1}, roots e_i−e_j, |root|² = 2) with Weyl vector ρ = ½Σ(positive roots) = ((n+1)/2 − i)_{i=1..n}:

  **|ρ|² = (n³ − n)/12 = n(n²−1)/12.**

This is the "strange formula" of Freudenthal–de Vries, |ρ|² = h·dim 𝔤 / 12 with Coxeter number h = n and dim sl_n = n²−1. So the 12 is the universal 1/12 of that formula, and 24 = 2·12 means the repository bound is **λ ≥ |ρ|²/2**. I asserted ρ equals half the sum of positive roots for each n in the script.

| n | rank | n³−n | \|ρ\|² | \|ρ\|²/2 |
|---|---|---|---|---|
| 2 | 1 | 6 | 1/2 | **1/4** |
| 3 | 2 | 24 | 2 | 1 |
| 4 | 3 | 60 | 5 | 5/2 |
| 5 | 4 | 120 | 10 | 5 |
| 6 | 5 | 210 | 35/2 | 35/4 |
| 7 | 6 | 336 | 28 | 14 |
| 8 | 7 | 504 | 42 | 21 |
| 9 | 8 | 720 | 60 | 30 |
| 10 | 9 | 990 | 165/2 | 165/4 |
| 11 | 10 | 1,320 | 110 | 55 |
| 12 | 11 | 1,716 | 143 | 143/2 |

Other types by the same formula (long roots norm² 2): A₁ 1/2, A₂ 2, B₂ 10/3, G₂ 7, A₃ 5, B₃=C₃ 21/2, D₄ 14, F₄ 52, E₆ 78, E₇ 399/2, E₈ 620.
Also n³−n = 6·C(n+1,3), so the bound equals C(n+1,3)/4.

## 3. Reading
- At n = 2 the bound 1/4 is the classical Selberg threshold: the Laplace eigenvalue of the trivial-parameter-free principal series boundary, λ = 1/4 + t² with t = 0 (the repository's headline `eigenvalue_one_quarter_implies_artin` concerns exactly this point).
- At n = 3, |ρ|² = 2 equals the squared norm of a root; ρ = α₁+α₂ is itself the highest root of A₂. This is the same A₂ weight/root lattice (index 3, P/Q = ℤ₃) used in the Tonnetz triality theorem. The link is **shared standard Lie theory**, not a new DCF result: our theorem says a Tonnetz torus is 3-colourable iff the lattice lies in Q; the Langlands side only uses ρ.
- The numbers 12 and 24 here are the 1/12 of the strange formula and its doubling. They are not evidence for the DCF 12/24 wheels; I recorded no statistical test because there is no hypothesis tying them.

## 4. What was not done
No Lean formalisation (no toolchain in this workspace); no check of how the repository's proof uses the bound; the claim is arithmetic only.

## Summary
The repository's (n³−n)/12 and /24 are |ρ|² and |ρ|²/2 for GL_n by the Freudenthal–de Vries strange formula, verified exactly for n=2…12. The A₂ case ties to our Tonnetz root lattice only through standard Lie theory.

## Potential leads for future research
- **[G-3a Lean statement]** State |ρ|² = n(n²−1)/12 in Lean/Mathlib (needs toolchain).
- **[G-3b Tonnetz norms]** Tabulate the norm spectrum of the A₂ and A₃ weight cosets against chord-triple counts already computed (development only).
- **[G-3c Repository bound]** Locate where the repository proves λ ≥ (n³−n)/24 (line 4275 area) and read its hypotheses once proof modules can be sparse-checked.
- **[G-4]** Recheck Sutherland's page for comparator completion.
