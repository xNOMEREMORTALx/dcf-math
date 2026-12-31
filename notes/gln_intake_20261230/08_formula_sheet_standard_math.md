# 08 · Formula Sheet: What the Repository States, in Standard Mathematical Notation

**Compiled for:** Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 30 December 2026

**Labels:** [REPO] formula appears in `Challenge.lean` (line given), copied or transcribed · [STANDARD] textbook statement of the named conjecture, written from general knowledge, **not extracted from the repository**; the repository's formal version may differ in hypotheses or normalisation · [VERIFIED] arithmetic I checked.
There are very few explicit numerical formulas in the file: it states structure (representations, L-functions, Galois groups). The numerals that occur are almost all 0, 1, 2 (see section 5).

## 1. Explicit formulas found in the file [REPO]

**Selberg-type lower bound for the Laplace eigenvalue on GL_n** (lines 4275, 22859, 30958):
  λ ≥ (n³ − n) / 24.
For n = 2 this is 6/24 = **1/4** (Selberg's eigenvalue conjecture λ₁ ≥ 1/4). [VERIFIED] (n³−n)/12 equals |ρ|² for GL_n (|ρ|² = Σᵢ((n+1)/2 − i)²: 1/2, 2, 5, 10, 35/2, 28, 42 for n = 2…8), so the bound is |ρ|²/2. Line 30958 counts at-least-this-many forms with weight (nr_real + 4·nr_complex)·((n³−n)/24).

**Casimir value** (line 22833):
  casimir(n, l) = Σ_{z ∈ l} z² − (n³ − n)/12, with l a multiset of complex numbers (infinitesimal-character parameters).
The second term is again |ρ|². Line 22862 uses the bound ((n³−n)/12 ≤ x) for the Casimir form of the same condition.

**Maass forms with eigenvalue 1/4 + t²** (line 20490): a Maass form with Laplace eigenvalue 1/4 + t²; the headline `eigenvalue_one_quarter_implies_artin` is the case t = 0 (λ = 1/4 exactly), line 24944: `IsMaassForm χ (1/4) f`; line 20561: `LapFn N (1/4 − s²) ψ`.

**Degree and conductor of a Selberg-class function** (lines 23774–23776, verbatim):
```
def degree : ℝ := 2 * (F.gamma.map Prod.fst).sum
def conductor : ℝ := (2 * Real.pi) ^ F.degree * F.Q ^ 2 * (F.gamma.map fun g => g.1 ^ (2 * g.1)).prod
```
In notation: with gamma factors Γ(λⱼ s + μⱼ), degree d = 2 Σ λⱼ and conductor 𝔮 = (2π)^d · Q² · Π λⱼ^{2λⱼ}.

**Riemann hypothesis for a Selberg-class function** (line 23778, verbatim):
```
def RiemannHypothesis : Prop := ∀ s, F.entire s = 0 → s.re = 1 / 2 ∨ ∃ g ∈ F.gamma, ∃ n : ℕ, g.1 * s + g.2 = -n
```
i.e. every zero of the completed-to-entire function F has Re s = 1/2 or sits at a gamma-factor pole λs + μ = −n.

**Grand Riemann clause `Model.Riemann`** (lines 23629–23631, structure transcribed): for a family ψ and a multiset T of reals, `Nice ε ψ T ∧ Root ε ψ ∧` for every auxiliary datum X and every entire function E: if for all s with Re s > 1 there is x with `HasCompletedEulerProduct X ψ s x` and `E s = pol(edge T) s · x` (a polynomial factor built from T times the completed Euler product), then `OrderLeOne E ∧ ∀ s, E s = 0 → s.re = 1/2`. In words: any entire function agreeing with (polynomial) × (completed L-function) on Re s > 1 has order ≤ 1 and all its zeros on the critical line.

**Ramanujan** (line 23632): for cuspidal unitary π: π is tempered, every local parameter is tempered, and every Satake parameter z has ‖z‖ = 1.

## 2. Standard statements behind the 29 headlines [STANDARD]
(Notation: F number field, 𝔸_F adeles, π automorphic representation of GL_n(𝔸_F), v a place, q_v residue field size, α_{v,i} Satake parameters, ρ Galois representation.)

1. **Euler product and L-function:** L(s,π) = Π_v Π_{i=1}^{n} (1 − α_{v,i} q_v^{−s})^{−1}, convergent for Re s > 1; completed Λ(s,π) = L(s,π_∞) L(s,π), functional equation Λ(s,π) = ε(s,π) Λ(1−s, π̃).
2. **Langlands reciprocity for GL_n:** regular algebraic cuspidal π ↔ ℓ-adic Galois representations ρ_π : Gal(F̄/F) → GL_n(Q̄_ℓ) with L(s,π) = L(s,ρ_π), i.e. det(1 − ρ(Frob_v) q_v^{−s}) = Π_i(1 − α_{v,i} q_v^{−s}) at unramified v, and local–global compatibility at every place (`galois_to_automorphic`, `automorphic_to_galois`, `words`).
3. **Ramanujan–Petersson:** unitary cuspidal π unramified at v is tempered: |α_{v,i}| = 1 for all i (`ramanujan`).
4. **Selberg's eigenvalue conjecture:** cuspidal Maass forms for congruence subgroups have Δf = λf with λ ≥ 1/4, λ = 1/4 + t² with t real. (`ramanujan_selberg`, first sum clause)
5. **Maass forms of eigenvalue exactly 1/4:** Hecke eigenvalues are algebraic and the form comes from an even Artin representation (Maass–Langlands) (`eigenvalue_one_quarter_implies_artin`).
6. **Grand Riemann hypothesis:** for every cuspidal π (and Rankin–Selberg pairs), Λ(s,π) is entire (π ≠ trivial) and all its zeros satisfy Re s = 1/2; for ζ: ξ(s) = ½ s(s−1) π^{−s/2} Γ(s/2) ζ(s), ξ(s) = ξ(1−s), zeros have Re = 1/2. Mathlib: `RiemannHypothesis := ∀ s, riemannZeta s = 0 → (¬∃ n : ℕ, s = −2(n+1)) → s ≠ 1 → s.re = 1/2` (the last clause of `riemann_hypothesis_standard_and_pairs`).
7. **Artin conjecture:** for irreducible non-trivial Artin representation ρ, L(s,ρ) is entire (`artin_type_implies_artin`, `base_change_induction_strong_artin`).
8. **Sato–Tate:** for an elliptic curve without CM, the normalised Frobenius angle θ_p = arccos(a_p/(2√p)) equidistributes on [0,π] with density (2/π) sin²θ dθ; in general Frobenius classes equidistribute for Haar measure on the compact group (`riemann_hypothesis_automorphic_and_sato_tate`).
9. **Weight–monodromy (Deligne):** for the monodromy operator N on ℓ-adic cohomology Hⁱ, N^k : Gr^W_{i+k} → Gr^W_{i−k} is an isomorphism (`weight_monodromy_theorem`).
10. **Fontaine–Mazur:** an irreducible ρ : G_K → GL_n(Q̄_p) unramified outside a finite set and de Rham at places above p comes from geometry (`arithmetic_representations_de_rham`, `weights_zero_one_iff_abelian_varieties` for weights 0 and 1).
11. **Hasse–Weil / Serre:** L(s, Hⁱ(X)) of a smooth projective variety has meromorphic continuation and functional equation `s ↔ i+1−s` (`hasse_weil_smooth_proper`; see audit issue #235 about projectivity).
12. **Grothendieck–Katz p-curvature conjecture:** for a connection (E,∇) on a variety over a number field, if the p-curvature ψ_p = (∇_∂)^p − ∇_{∂^{(p)}} vanishes for almost all p then (E,∇) has full set of algebraic solutions (finite monodromy) (`p_curvature_theorem`).
13. **Grothendieck's section conjecture:** for a hyperbolic curve X over a number field K, the map X(K) → {sections of π₁(X) → G_K}/conjugacy is a bijection (proper case); the repository states 62 related clauses (`section_conjecture_theorem`).
14. **Arthur-form Ramanujan for split groups:** parameters of tempered representations lie in the unit-modulus spectrum (`arthurForm`); generic Iwahori-fixed representations are tempered (`genericTempered`).

## 3. What the formal statements add to the textbook ones [GLOSS]
- They are stated for **every number field and every rank n** at once, under the hypothesis `IsLocalLanglandsData a ε rec` (local Langlands data and epsilon factors), whose existence is asserted by `LLC`.
- The Grand Riemann clause is a statement about **multisets of zeros** `T` with prescribed multiplicities (counting how many constituents/pairs are 'absolute/contra' at each point), not merely "all zeros on the line".
- The repository defines its own supporting notions (733 structures/classes) rather than using only Mathlib definitions, which is why statement fidelity is the central open question (see `06`).

## 4. Weights, orders, constants named in headlines
- Weights 0 and 1 (`weights_zero_one_iff_abelian_varieties`), weight zero implies finite image (`artin_type_implies_artin`).
- Laplace eigenvalue 1/4; order of growth ≤ 1 (`OrderLeOne`).
- p-curvature theorem proved in five steps (atlas, issue #206).
- No explicit L-function value, special value or numerical zero is stated anywhere in the challenge file.

## 5. Numeric literals in `Challenge.lean` [VERIFIED by my scan]
After removing comments: 5,508 numeric tokens, **22 distinct values**. Counts: `1` 2,451 · `0` 1,971 · `2` 900 · `4` 50 · `3` 44 · `5` 6 · `24` 4 · `12` 2 · `6` 1; the doubled-struck digits `𝟙` (52) and `𝟭` (9) are Lean notation for identity maps, not numbers. Values ≥ 100: 100 (×3), 450 (×1, in `genus := 450 * c.S.C₀ ^ 2`), 1000, 2000 (×3), 10000, 200000, 400000 (×2), 1200000, 4000000 — all of these except 450 are option/heartbeat or size limits.
The numbers 7, 9, 11, 17, 19, 37, 60, 73, 79, 89, 108, 109, 137, 197, 216, 298, 324, 401, 1201, 2701 appear **zero** times.
