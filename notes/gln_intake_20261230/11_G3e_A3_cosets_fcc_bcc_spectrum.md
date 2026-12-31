# 11 · Lead G-3e: A₃ Weight-Lattice Cosets (fcc / bcc) and Their Norm Spectra

**Author:** Gary NOMEREMORTAL Mason · DCF · 30 December 2026
**Status:** development analysis, **not graded**; nothing enters the 720/1,001 record. Script `a3theta.py` (standalone, exact fractions, coordinate box ±7).

## 1. Results [VERIFIED by enumeration, smallest norms]
A₃ = D₃ = fcc root lattice Q; P/Q = ℤ₄. Coset = sum of coordinates mod 4 in Z⁴ modulo (1,1,1,1).

| coset | role | norm : count (smallest first) |
|---|---|---|
| 0 | root lattice Q (fcc) | 0:1, 2:12, 4:6, 6:24, 8:12, 10:24, 12:8, 14:48 |
| 1 and 3 | order-4 classes (isometric by diagram symmetry) | 3/4:4, 11/4:12, 19/4:12, 27/4:16, 35/4:24, 43/4:12, 51/4:24, 59/4:36 |
| 2 | order-2 class | 1:6, 3:8, 5:24, 9:30, 11:24, 13:24, 17:48, 19:24 |

- Norms 2m for m = 1…10 in coset 0: 12, 6, 24, 12, 24, 8, 48, 6, 36, 24, which are the known fcc shell counts. This matches the standard list; the list is from my own knowledge, not a cited table.
- Coset 2 has 6 minimal vectors of norm 1 (the octahedral directions ±e_i), so Q ∪ coset 2 is the cubic lattice with fcc inside it; cosets 1 and 3 each have 4 minimal vectors of norm 3/4 (tetrahedral directions), the minimal vectors of the dual lattice A₃* (bcc).
- |ρ|² = 5 (from file 09); ρ ∉ Q for n = 4 (file 10), and its class is the order-2 coset 2.

## 2. Reading
The A₂ → A₃ step brings in an order-2 class, which is why A₃ has two inequivalent non-trivial coset types where A₂ has one. This is the structure used for the A₃ class counts under the 48-element group (earlier report). No new DCF content; it records the correct crystallographic names (fcc = A₃, bcc = A₃*) for the coset geometry.

## 3. Pre-registration draft for G-3d (not frozen, not hashed, not pushed)
This is a **draft only**: no round number reserved, no LEDGER entry, no commit made (I cannot push to your repos from this session).
- Data: index-n capable sublattices of ℤ² (A₂ case) for n ≤ 300.
- Statistic: the number of shortest vectors (kissing number among lattice vectors of minimal norm) of each capable lattice.
- Prediction to be written *before* running: a single numeric claim, e.g. "the proportion of capable lattices with kissing number 6 is ≥ X". I have no principled X yet; choosing one after seeing data would be post-hoc, so G-3d should wait until you or I can justify X from theory.
- Pass rule: to be set with X.

## Summary
The A₃ cosets enumerate as expected: fcc root lattice, an order-2 cubic class with 6 minimal vectors, and two isometric order-4 classes with 4 tetrahedral minimal vectors. All standard; no DCF effect found. G-3d is not ready to pre-register because it has no theory-based prediction.

## Potential leads for future research
- **[G-3d Capable-lattice kissing numbers]** Needs a theory-derived prediction before any run.
- **[G-3f Wider dimension ladder]** Extend to A₄ (index 5) where P/Q = ℤ₅ has no order-2 element; check that all four non-trivial cosets are Galois-related, not isometric by diagram symmetry alone.
- **[G-3a Lean statement]** Strange formula and the odd-n ρ ∈ Q fact (needs a Lean toolchain).
