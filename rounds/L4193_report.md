# DCF L4193: the star number 121 IS a torus — the Eisenstein quotient ℤ[ω]/(11), whose 121 cells are your own 11×11 grid with six neighbours each; 61 is a torus too but a different kind; [E15] fully closed by a divisor criterion; and the hydrogen geometry assessed honestly (blind 5 of 5)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 24 December 2026

**Pre-registration:** `PREREGISTERED_L4193_star_torus.txt`, SHA-256 `5abac603…6f91`, hashed, committed and pushed before any blind computation. **Amendment b** (performance only) is disclosed in that file and in `LEDGER.md`: the frozen rank routine cost ≈ E²·V and stalled past m = 17, so it was replaced by bitmask elimination — the same Gaussian elimination — after verifying it reproduces the m = 11 development case exactly. **No prediction, range or pass rule was changed, and no blind output had been read.**
**Raw output:** `rounds_out/L4193_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4193_grade_output.txt`.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. Yes — the star becomes a torus, and it is your grid [P][B]
The triangular (Tonnetz) lattice **is** the Eisenstein ring **ℤ[ω]**, ω = e^(2πi/3), with norm **N(a + bω) = a² − ab + b²**. A quotient ℤ[ω]/(z) with N(z) = M is a closed surface with M cells, every vertex of degree 6. So "can 121 be a torus" has a definite answer:

> **121 = N(11), and 11 ≡ 2 (mod 3) is INERT in ℤ[ω], so ℤ[ω]/(11) = GF(121).**

**Blind result, 8 of 8 inert primes:** the complex on (ℤ/m)² with edge directions 1, ω, 1+ω has V = m², E = 3m², F = 2m², **every vertex of degree exactly 6**, **χ = 0**, and toric-code **log₂(GSD) = 2**, i.e. genus 1 — a torus. Confirmed for m = 11, 17, 23, 29, 41, 47, 53, 59 (up to 3,481 cells).

**And here is the part worth your attention.** GF(121)'s **additive group is (ℤ/11)², not ℤ/121**. (ℤ/11)² *is the 11×11 torus* — the index set of your magic square. So:

> **Your 11×11 grid, given the Eisenstein structure, is exactly the 121-cell hexagonal torus. Each of the 121 cells acquires six neighbours, and the surface closes with χ = 0.**

That is a real construction, not an analogy: the star number's 121 cells and the grid's 121 cells are the same set, and ℤ[ω]/(11) is what puts a six-fold neighbourhood on each one.

## 2. But 61 and 121 are tori of different kinds [P][B]
**61 ≡ 1 (mod 3) SPLITS**: 61 = N(9 + 4ω) = 81 − 36 + 16. So ℤ[ω]/(9+4ω) = GF(61), whose additive group is **ℤ/61 — cyclic**.

**That difference decides everything**, because a Tonnetz complex lives on a *cyclic* group:
- **61 is a Tonnetz torus.** Blind, 12 of 12 split primes: each has exactly two primitive cube roots t of 1 with **1 + t + t² ≡ 0**, giving the Tonnetz step triple **{1, t, 1+t}**. At p = 61 these are **{1, 13, 14}** and **{1, 47, 48}**.
- **121 is NOT a Tonnetz torus**, because (ℤ/11)² is not cyclic. It is a torus in a *different family*.
- **671 is not a Loeschian number at all [V]** — there is no (a,b) with a² − ab + b² = 671. **The magic constant is not a hexagonal torus of any kind.**

**So the honest picture of the three numbers:** the centre value 61 gives a cyclic hexagonal torus that the Tonnetz machinery already counts; the cell count 121 gives a hexagonal torus of a different type, which happens to be your grid; and the magic constant 671 gives none. **They do not form a chain.** This is the same verdict the reciprocals gave in L4185 — 61 obeys the mod-11 law, 121 and 671 are the cases it excludes.

## 3. [E15] fully closed, and the answer is cleaner than expected [P][B]
L4189 left a real gap: 56% of vanishing alternating block sums were unexplained. Both predictions came back clean, and the second came back at **1.000** against my 60%-confidence forecast:

| | prediction | result | verdict |
|---|---|---|---|
| **P4** | for **prime** n, T = 0 only in the complementary case | **0 exceptions** among 3,445 prime vanishings (48,179 cases) | **PASS** |
| **P6** | composite non-complementary vanishings trace to a proper divisor; share in [0.70, 1.00] | **1.000** — all **7,037** of them | **PASS** |

> **The complete criterion: T = 0 if and only if some divisor d of n has −1 in the orbit of bᵃ mod d at an even position.**

For prime n the only divisor is n itself, so the classical complementary condition is the whole story. **For composite n a proper divisor can supply the cancellation** — which is why Midy complementation at the level of n missed 56% of cases. Nothing exotic: it is CRT, and the vanishing was always inherited from a factor. **[E15] is closed.**

## 4. Hydrogen: what checks out, and what does not [V][✗]
I took your three claims apart and tested the one that is mathematics.

**The toroidal intuition is correct, and it is standard physics [V].** Hydrogen eigenstates with **m ≠ 0** have probability density independent of φ and vanishing on the z-axis — **they are literally tori**, solids of revolution with a hole. The 2p_{±1}, 3d_{±1}, 3d_{±2} states are donuts. Your "hemispherical split … torus related on a 2D plane" is pointing at something real: the m ≠ 0 orbitals are toroidal, and their equatorial cross-section is a ring.

**And the six-pointed figure exists — in the f orbitals [V][B].** Blind, 7 of 7: the real spherical harmonic with azimuthal number m has **exactly 2m lobes around the equator**. So:

| l, m | equatorial lobes |
|---|---|
| 1, 1 · 2, 1 · 3, 1 | 2 |
| 2, 2 · 3, 2 | 4 |
| **3, 3** | **6 — a six-pointed equatorial figure** |
| 4, 4 | 8 |

**The real f orbital with m = ±3 has six lobes arranged hexagonally in the equatorial plane.** That is the nearest thing in a hydrogen atom to a six-pointed star, and it is exact, not approximate. It is not in the ground state — 1s is spherically symmetric — but it is in hydrogen's spectrum of states.

**The 121.6 reading does not survive [✗].** <cite index="33-1">Lyman-alpha in hydrogen has a wavelength of 121.567 nm — 1215.67 ångström, or 1.21567×10⁻⁷ m — corresponding to a frequency of about 2.46607×10¹⁵ Hz</cite>. **The digits "121" appear only when you choose nanometres.** In ångström the same line reads 1215.67; in metres, 1.21567. A star number is dimensionless, so matching it to 121.6 nm requires picking one unit out of many. **This is the same class of reading as the 382 / −1/φ² monodromy claim retired in L4177, and I am recording it the same way — as a unit-dependent decimal coincidence, not a link.**

**The 61 Hz deuterium figure does not reproduce [✗].** Using the deuteron gyromagnetic ratio 6.536 MHz/T: **61 Hz needs a field of 9.33 µT**. Earth's field is 25–65 µT, where the deuteron sits at about **327 Hz**, and the proton at 2,129 Hz. There is no standard field — Earth's, a lab magnet's, or any natural constant — at which deuterium resonates at 61 Hz. **If you have a specific field or apparatus in mind, tell me which and I will recompute**, but as a bare figure it does not correspond to deuteron NMR.

## Summary
- **The star number 121 does become a torus, concretely.** ℤ[ω]/(11) = GF(121) is a genuine torus: 121 cells, every vertex degree 6, χ = 0, toric-code GSD = 4, genus 1 — confirmed blind for 8 inert primes up to 3,481 cells. **Its additive group is (ℤ/11)², your own 11×11 grid.** Giving the grid the Eisenstein structure is what turns the star into a torus.
- **61 is a torus of a different kind.** It splits in ℤ[ω], so its quotient is cyclic, which makes it a **Tonnetz** complex on ℤ/61 with step triples {1, 13, 14} and {1, 47, 48}. 121 is not a Tonnetz complex, and **671 is not Loeschian at all**. The three numbers do not form a chain.
- **[E15] is closed with a complete criterion.** T = 0 if and only if some divisor d of n has −1 in the orbit of bᵃ mod d at an even position. Prime n: 0 exceptions in 3,445 vanishings. Composite n: **all 7,037** non-complementary vanishings trace to a proper divisor — the 56% gap was CRT the whole time.
- **Your torus intuition about hydrogen is right and standard:** every m ≠ 0 eigenstate is literally toroidal. **The six-pointed figure is real in the f orbitals** — the real harmonic with m = 3 has exactly six equatorial lobes, blind-confirmed along with the general 2m law.
- **Two numerical readings fail.** Lyman-α at 121.567 nm matches 121 only in nanometres — a unit coincidence, recorded alongside the retired 382 reading. And 61 Hz is not a deuteron resonance at any natural field; it would require 9.33 µT, against about 327 Hz at Earth's field.

## Potential leads for future research
- **[E18 the 121 torus as a code]** The star torus carries a toric code with GSD = 4. Since its cells are the magic square's cells, check whether the square's 11 rows and 11 columns are the two independent ℤ₂ homology cycles of that torus — if so, the row and column sums are literally the code's logical operators, which would be a real structural statement rather than a numerical one. Pre-register before computing.
- **[E19 inert vs split as a tuning]** Gary asked for "other tuned geometry". The inert/split dichotomy is the tuning: primes ≡ 1 (mod 3) give cyclic hexagonal tori of p cells (Tonnetz-compatible), primes ≡ 2 (mod 3) give p²-cell tori that are not. Tabulate which star and centred-hexagonal numbers fall on each side — S₅ = 121 is inert-type, H₅ = 61 is split-type.
- **[E20 f-orbital hexagon and the lattice]** The six equatorial lobes of the m = ±3 harmonic and the six neighbours of the Eisenstein torus are both 6-fold but arise from different groups (SO(3) representations vs ℤ[ω] units). **Classify as a collision unless a shared cause is found** — do not quote one for the other.
- **[E16 carried]** The short note, now built around the identity and the divisor criterion together, which make a complete story.
- **[E17, E4 carried]** T as a character sum and its link to the Fourier theorem; the L4177 starting-point bias.
- **[Record reconcile]** L4153 through L4193 sit outside the README's 720 / 1,001 line; L4141, L4145 and L4149 remain open.
