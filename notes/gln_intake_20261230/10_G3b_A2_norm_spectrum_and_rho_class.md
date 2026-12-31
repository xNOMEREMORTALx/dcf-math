# 10 · Lead G-3b: A₂ Norm Spectrum by Coset, and When ρ Lies in the Root Lattice

**Author:** Gary NOMEREMORTAL Mason · DCF · 30 December 2026
**Status:** development analysis, **not graded**; nothing enters the 720/1,001 record. Script: `a2theta.py` (standalone, exact fractions).

## 1. Results [VERIFIED by enumeration]
**(a) A₂ root lattice Q (coset 0), vectors of norm 2m** (roots have norm 2), m = 1…12, counts 6, 0, 6, 6, 0, 0, 12, 0, 6, 0, 0, 6. These equal 6·Σ_{d|m} χ₃(d), where χ₃(d) = (d/3) (Legendre symbol), in every case m ≤ 12. This is the standard theta series of the hexagonal lattice (a weight-1 form for Γ₀(3), character χ₋₃); I checked it to norm 24 only.

**(b) The two nontrivial cosets of Q in the weight lattice P (index 3)** have identical norm spectra, as expected from the diagram symmetry: norm 2/3 ×3, 8/3 ×3, 14/3 ×6, 26/3 ×6, 32/3 ×3 (smallest norms listed). The minimal norm 2/3 is that of the fundamental weights.

**(c) Weyl vector class.** ρ = ((n+1)/2 − i) lies in the root lattice Q (integer coordinates) **exactly when n is odd**, for n = 2…11 tested; for n even its class in P/Q = ℤ_n has order 2. Reason: coordinates are half-integers iff n is even. At n = 3, ρ = α₁+α₂ ∈ Q has norm 2 (= |ρ|² from file 09).

## 2. Reading
- The repository's GL_n uses ρ-shifted parameters; for odd n the shift preserves the root-lattice class, for even n it moves to the order-2 class. That parity split is standard and is the same root-lattice-versus-weight-lattice distinction at the heart of the Tonnetz triality theorem (a Tonnetz colouring exists iff the lattice lies in Q). Both are shared Lie theory; neither is evidence for a DCF number pattern.
- I did not link these counts to the chord-triple counts (n/3)², because no hypothesis connects a theta series to those counts and a post-hoc match would be a chance search.

## Summary
The A₂ lattice counts follow the χ₃ divisor formula (checked to norm 24), the two non-trivial cosets are isometric, and ρ lies in the root lattice iff n is odd. All standard; no DCF-specific effect found.

## Potential leads for future research
- **[G-3d Theta of capable sublattices]** Compute theta series of the index-n capable Tonnetz sublattices (already enumerated) and test whether their short-vector counts predict the capable-triple fraction 2/9; pre-register first, since this has many degrees of freedom.
- **[G-3a Lean statement]** State the strange formula and the odd-n ρ ∈ Q fact in Lean (needs toolchain).
- **[G-3e A₃ cosets]** Repeat (a)–(b) for A₃ (index 4, cosets of order 2 and 4) using the existing A₃ class-count script.
