# Changelog — dcf-math

All notable changes to this repository. Rounds are numbered L####, in steps of 4; pre-registrations and SHA-256 hashes are in `preregistrations/LEDGER.md`.

## Unreleased

### Added
- **L4309** — Gary's figure of two 12-note tori verified: the Tonnetz T(3,4,5) and Lutz's cluster/sus torus A6(12) are non-isomorphic (12,36,24) tori; the semitone shift is a translation in one and a glide in the other. Blind on Lutz's series n = 16–40: the shift is always a glide, |Aut| = 4n, no hollow triangles, but **the prediction that A6(n) is never a Tonnetz failed** — it has a cyclic translation group exactly when 8 | n, and is then T(1, n/2−2, n/2+1). A6(12) is the regular map {3,6}₂,₂. Blind 4 of 5. Prior art: Lutz, arXiv:1001.2779.
- **L4249** — the Riemann result checked by search, not memory (Alpöge with Claude, 20 Nov 2026, Lean-certified, includes GRH for Dirichlet L-functions; not yet digested in prose). **This project was not close to RH** — but full reptend primes are Artin's conjecture, which Hooley proved in 1967 *assuming GRH*, so **every full-period density claim here has been GRH-conditional all along**. Base 10 measures 0.375815 against Artin's 0.373956; perfect powers give exactly 0. **My pre-registered correction formula was wrong** — the Möbius factor μ(d) was dropped, putting base 5 off by 0.039 in the wrong direction; with μ(d) restored all eight bases match to 0.0019. Blind 2 of 4.
- **L4245** — closes E46 negatively: hydrogen's 56 five-limit transitions give 22 distinct Tonnetz points in **5 components**, against a size-matched control mean of 5.57 and fill enrichment **0.9886** — indistinguishable from random lattice points. 11 of 12 pitch classes hit (scatter, not structure). The exact ratios from L4241 survive; no geometric reading of them does. Blind 3 of 4.
- **L4241** — hydrogen's spectrum is exactly rational, so Tonnetz representability is a precise arithmetic question: a transition is 5-limit iff n₁, n₂, n₂−n₁ and n₂+n₁ are all 5-smooth (435/435). Exact intervals Ly-β/Ly-α = 32/27 and Ly-γ/Ly-α = 5/4; spoiling primes 7, 11, 13; the n=11 line is exactly 120/121 and **not** representable. H4's apparent 3.69 enrichment shown to be a size artefact of my own control (1.42 when size-matched). No Bohr-radius quantisation in DNA (mean deviation 0.339 vs 0.25 chance). Implements the E44 separability guard. Blind 6 of 7.
- **L4237** — closes E43 (transition duration correlates with quantum-number distance, r = 0.52, a storyboard signature) and finds **E42 undecidable**: across 7 n-transitions the five-model spread is 0.042–0.074 against a 0.1395 noise floor, and radial vs linear differ by 0.004–0.016, so the model ranking is noise. Blind 2 of 3.
- **L4233** — closes E41: the hydrogen animation's interpolation is **linear** (14 of 24 component fits, lowest mean residual), and no physical population transfer is linear, so the failed prediction settles the question more decisively than a pass would have — cosine ease and Rabi population being the same function, a limit recorded before fitting. Balls move synchronously (3/4 within 2 frames) and 5 of 18 steps are dipole-forbidden including Δℓ = −3. Verdict: cosmetic. Blind 1 of 3.
- **L4229** — Ben Bartlett's hydrogen animation read frame by frame: 14 eigenstates visited, n never above 6, so it contains no 121 (as PoorLeno's plate does not). **62% of its 197 frames are mid-transition superpositions** — the indicator balls slide rather than jump, confirming it interpolates coefficients. Blind 1 of 4: three predictions failed on my own measurement apparatus (an 18-pixel centre error and a marker detector that could not follow sliding balls); fix shipped as development-only amendment a.
- **L4225** — PoorLeno's hydrogen plate identified and tested: it covers n ≤ 4 and holds 30 panels, and 121 is not a square pyramidal number, so the image is not a 121-cell object. But hydrogen's n = 11 shell holds exactly 121 states, and its SO(4) symmetry makes shell n the (j,j) rep of SU(2)×SU(2), so the states are naturally an n × n grid of (m₁,m₂) pairs — a third independent route saying 121 is 11 × 11, not a 121-cycle. Records the honest negative that shell degeneracy makes any constant-sum structure vacuous. Blind 5 of 5.
- **L4221** — the ℤ_p quantum double separates the 121-cell torus from the 121-cell Klein bottle at every odd prime (p² against p), with p = 2 the unique blind spot; this one mechanism (−1 ≡ +1 mod 2) explains the GF(2) blindnesses found in L4197 and L4217. Closes E35. **Lead A6 failed and is reframed**: all 447 complexes tested give 𝔽₃ dimension 2, and the 63 "non-tori" turn out not to be closed surfaces at all. Blind 3 of 4.
- **L4217** — twists, spirals and non-orientable surfaces on the 121-cell triangular complex. A twisted gluing makes the quotient cyclic ℤ/m², so the 11×11 grid becomes a single 121-cycle; but ℤ/121 has no primitive cube root of unity (11 ≡ 2 mod 3), so the twisted torus cannot be hexagonal — a choice forced at 121 but not at 49 or 169. **My prediction that no 121-cell Klein bottle exists failed**: the lattice ⟨(22,0),(11,11)⟩ with glide (y+1, x+10) gives a verified non-orientable closed surface, V = 121, E = 363, F = 242, χ = 0, all degree 6. Möbius strips confirmed at every width. Blind 4 of 5.
- **L4213** — pandiagonality and the 122-complement pairing shown compatible: the first is a property of the matrix, the second of the constants, which always exist and are unique mod n. Exhibits an 11×11 square with all 44 lines at 671, all 121 cells pairing to 122, and 61 at centre; counts exactly `(n−3)(n−4)·φ(n)²` such constructions (5600 at n = 11). Closes E30 and **retracts the L4209 caveat**. Blind 6 of 6.
- **L4209** — classification of realisable constant-direction sets: a unit-determinant construction excludes exactly two projective directions per prime, so there is no linear magic square of even order, none with a constant diagonal when 3 | n, and a fully pandiagonal one for every order coprime to 6. Closes E29 (permutation iff gcd(D,n) = 1) and **refutes my own lead E28**. Exhibits a fully pandiagonal 11×11 square, matrix (1,2,1,3), with all 44 lines summing to 671. Blind 6 of 6.
- **L4205** — closed-form count of constant-sum directions: exactly `φ(n)` for the de la Loubère square (its determinant is 1), and `φ(n)²·∏_{ℓ|gcd(D,n)} ℓ/(ℓ−1)` for any linear construction with determinant D. Closes leads E24 and E25. The `gcd(n,6) = 1` pandiagonality condition falls out, and (1,−1) is shown constant for no n. Blind 4 of 4 over 440 (matrix, order) cases.
- **L4201** — closed form of the de la Loubère square, `A(i,j) = n·((i+j+(n+1)/2) mod n) + ((i+2j+1) mod n) + 1`; the direction rule (a loop sum is offset-independent iff `gcd(p+q,n) = gcd(p+2q,n) = 1`), closing lead E21; the `−n, 0, +n` deviation law proved, closing E22. Blind 4 of 4 over 210 (order, direction) cases.
- **L4197** — homology of the Eisenstein torus computed; rows, columns and diagonals confirmed as non-trivial cycles, but **retired as the explanation** of the square's constant sums, since GF(2) homology cannot separate (1,1) from (1,−1). Blind 4 of 6; two forecasts failed.
- **L4193** — the star number 121 realised as the Eisenstein torus ℤ[ω]/(11) = GF(121), additive group (ℤ/11)²; 61 splits and gives a cyclic Tonnetz torus; 671 is not Loeschian. Lead E15 closed by a divisor criterion. Blind 5 of 5.
- **L4189** — the exact identity `n·S = T·(bᵃ+1)`, superseding L4181's divisibility statement; `S = 0 ⟺ T = 0`; Midy complementation shown to explain only 44% of vanishings. Blind 6 of 6.
- **L4185** — the master weighted-digit-sum law, one congruence containing Midy, Martin, casting out nines and both alternating laws; BBP digit extraction verified as the same modular exponentiation. Blind 3 of 3.
- **L4181** — alternating block sums and the `bᵃ+1` companion to Midy–Martin. Blind 6 of 7.
- **L4177** — alternating digit sums; four theorems; the 382/47 position verified and the −1/φ² monodromy reading retired. Blind 7 of 7.
- `notes/DCF_collision_register_20261224.md` — register of numbers arriving twice by unrelated routes, each with both origins named.
- `rounds/RECORD_reconciliation_L4201.md` — itemised reconciliation of L4141–L4201 against the previous record line.

### Changed
- **L4233's claim that "the n ball is the only eased component" is retracted by L4237.** Those model separations were ~0.01 against residuals of ~0.19 — never distinguishable from a straight line. Lead E42 was opened on an artefact; what survives from L4233 is the aggregate linear win, the synchronised balls and the five dipole-forbidden steps.
- **L4209's caveat retracted by L4213**: the pandiagonal 11×11 square does *not* lose the 122-pairing or the central 61. That report's square was built with zero constants; with the correct constants all 121 cells pair and the centre is 61.
- **L4205's "coincidence" wording amended by L4209**: within the linear family, pandiagonality holds *exactly* when `gcd(n,6) = 1` — derived, not observed. The classical theorem, which concerns all squares, is still not claimed.
- **Running record reconciled** from 720 of 1,001 (at L4137) to **778 of 1,067, plus 3 split** (at L4201). See the reconciliation file for the per-round tally and the eight failures.
- `handoff/H2_FORMULAS_THEOREMS.md` — the master law, its exact form, the complementation correction and the literature verdict added to section A3.

### Fixed
- **L4181** corrected L4177's base-general hypothesis: the condition is `gcd(n, b+1) = 1`, not "b+1 does not divide n". Base 10 hid the difference because 11 is prime; bases 5, 7, 8, 9, 11, 13, 14 and 15 all violate the weaker wording. No base-10 statement changed.

### Notes on prior art
- **L4165** — the Tonnetz torus criterion is Catanzaro (2011) Theorems 15 and 23; enumeration is Altshuler (1973). The novelty claim was withdrawn; the blind confirmations stand.
- **L4189** — the alternating *divisibility rule* is classical. The alternating *Midy theorem* is absent from the Ginsberg → Gupta–Sury → Lewittes → Martin → Tripathi (2021) chain, which treats only plain block sums. No priority is claimed.

## v1.4.0 — 2026-12-12
- Phone bundle 6.24 (gene finder v2.35, self-test 270/270); Manuscripts 1–3; rounds up to L4109. Zenodo: 10.5281/zenodo.25116756.

## L4269-L4277 (26 December 2026)
- **L4269 (3 of 3)**: proved and blind-confirmed the bound **10^w > k*p** under which a clean window pair A = k*B
  has offset dlog10(k). 25,190 in-bound pairs, zero violations. Explains L4265's 0 of 3 as a dropped hypothesis;
  k = 2 was never special.
- **L4273 (1 of 3, failure stands)**: base-general test failed on a missing `w <= L` guard in my harness; all 4
  violations at p = 127 (period 7 in bases 4 and 8). Harness defect, not grader, so no amendment permitted.
- **L4277 (3 of 3)**: corrected harness, fresh range. **The bound is base-general: b^w > k*p.** 427,403 in-bound
  pairs across bases 2-16 with zero violations; 3,497,559 of 3,622,946 out-of-bound pairs fail. Composite bases
  show no asymmetry. Amendment a (disclosed): harness syntax fixed before it had ever executed.
