# DCF L4225: PoorLeno's plate is 30 panels, not 121 — but hydrogen's n = 11 shell holds exactly 121 states, and its SO(4) symmetry makes them an 11×11 grid of (m₁, m₂) pairs, agreeing with the Eisenstein (ℤ/11)² and not with the twisted ℤ/121. The "motion" is circulation with no change in the picture (blind 5 of 5)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 24 December 2026

**Pre-registration:** `PREREGISTERED_L4225_hydrogen.txt`, SHA-256 `d4c4b5ef…5977`, hashed, committed and pushed before the harness ran.
**Raw output:** `rounds_out/L4225_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4225_grade_output.txt`.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. What you are watching [L]
The chart you traced in October is **PoorLeno's "Hydrogen Density Plots"**, a public-domain Wikimedia plate. Its own description states it covers **n up to 4**, and that brighter areas represent a higher probability of finding the electron. It is used on the Wikipedia articles for atomic orbital, electron, energy level, quantum state, the Schrödinger equation and wave function.

**It is a grid of stationary states, not a recorded motion sequence.**

## 2. The direct reading fails [✗][B]
> **The plate holds 1 + 4 + 9 + 16 = 30 panels. And 121 is not a square pyramidal number**, so **no** cumulative hydrogen panel grid — at any cut-off — contains 121 panels. The counts run 1, 5, 14, 30, 55, 91, 140, 204…

**So the image itself is not a 121-cell object, and nothing about its panel layout connects to the grid.** That had to be settled first, and it settles negative.

## 3. But the shell does — and the structure is the interesting part [P][B]
**Hydrogen's shell n holds exactly n² states**, since Σ_{ℓ<n}(2ℓ+1) = n². So **shell n = 11 holds exactly 121.** Recorded plainly: **n² = 121 iff n = 11, so this is the same statement as 11² = 121 — determined, not discovered.**

**What is not automatic is how those 121 states are organised.** Hydrogen has a hidden **SO(4)** symmetry — the Runge–Lenz vector — making shell n the **(j, j) representation of SU(2) × SU(2)** with j = (n−1)/2. Blind, 15 of 15 shells:

> Under the diagonal SU(2) — physical rotations — **(j) ⊗ (j) = ⊕_{L=0}^{2j} (L)**, giving exactly **ℓ = 0 … n−1** with multiplicities 2ℓ+1 and total dimension n².

**Therefore the natural label of a shell state is a PAIR (m₁, m₂), each running over n values — an n × n grid.** For n = 11 that is literally an **11 × 11 grid of 121 states**.

**And this agrees with where the mathematics already pointed [P].** Two independent routes now say the 121 is a **product of two 11s, not a single 121-cycle**:

| route | verdict |
|---|---|
| **L4193**, Eisenstein: 11 is inert in ℤ[ω], so ℤ[ω]/(11) = GF(121) with additive group **(ℤ/11)²** | a product |
| **L4217**, the twist: a twisted gluing gives **ℤ/121**, but then no primitive cube root exists and the hexagonal structure dies | the cycle costs you the structure |
| **L4225**, hydrogen: shell 11 is the (5,5) rep of SU(2)×SU(2), naturally **11 × 11** | a product |

**That is the real content of this round.** Not that 121 appears — it was always going to, since 11² = 121 — but that **the physics organises those 121 states as a product of two 11s, the same way the lattice does.**

## 4. The honest negative, recorded before computing [✗]
**Hydrogen's energy depends only on n.** All 121 states of shell 11 are degenerate. **So every row, column and diagonal sum over that grid is trivially equal, and carries no information whatsoever.**

**The magic-square constant-sum structure has no physical content here.** I pre-registered this so it could not later be read as a confirmation. If a future note claims hydrogen "reproduces the 671 sums", the answer is that it reproduces them the way any constant function does.

## 5. The motion [V][B]
This is what "watching it move" actually means, and it is subtler than the picture suggests. For a state of definite m, blind-confirmed on 7 states:

- **the probability density is independent of φ** — the picture does not rotate;
- **the azimuthal current is j_φ ∝ m·|ψ|² / (r sin θ)** — nonzero whenever m ≠ 0, zero when m = 0;
- **it reverses sign with m** — ±m give identical pictures and opposite circulation.

> **A hydrogen ring can carry a steady current while its image never changes.** At n = 11, ℓ = 10, m = ±10 the currents are exactly equal and opposite with identical density.

**So "motion" in that plate is circulation, not displacement.** Any animation showing brightness travelling around a ring is showing either a *superposition* (two states beating) or a *phase colouring*, not the stationary state itself. That distinction is the thing to hold onto.

**And the six-pointed figure is reconfirmed [V][B]:** the real harmonic with azimuthal number m has exactly **2m** equatorial lobes — 5 of 5 on fresh values — so **m = 3 gives six**, as L4193 found. That remains the one place a six-pointed figure genuinely lives in hydrogen.

## Summary
- **The plate is not the link.** PoorLeno's image covers n up to 4 and holds **30 panels**; **121 is not a square pyramidal number**, so no cumulative hydrogen panel grid ever has 121.
- **The shell is.** Shell n = 11 holds exactly **121** states — determined, since n² = 121 iff n = 11.
- **The structure is what matters:** hydrogen's SO(4) symmetry makes shell n the (j,j) rep of SU(2)×SU(2), so its states are naturally a **pair (m₁, m₂) over an n × n grid**. Blind, 15 of 15 shells. For n = 11, an 11 × 11 grid.
- **Three independent routes agree that 121 is 11 × 11, not a 121-cycle** — Eisenstein inertness, the twist obstruction, and now hydrogen's SO(4).
- **But the sums are vacuous.** All 121 shell states are degenerate in energy, so any constant-sum structure over that grid is trivially satisfied and means nothing. Recorded before computing.
- **The motion is circulation without change.** Density is φ-independent; current ∝ m and reverses with m. A ring can flow while the picture stands still. Six equatorial lobes at m = 3, reconfirmed.

## Potential leads for future research
- **[E38 a non-vacuous function on the shell]** Degeneracy makes energy useless on the grid. **Something that varies across the shell is needed before any sum means anything** — the Stark effect is the obvious candidate, since an electric field splits shell n into 2n−1 levels indexed by m₁ − m₂, which is a genuine function on the (m₁, m₂) grid and is constant along one diagonal direction. **Pre-register whether the Stark splitting's level structure matches any of the L4205 constant directions before computing.** This is the only route I can see that would make the correspondence more than an index-set match.
- **[E39 which grid]** The SO(4) labels (m₁, m₂) are weights, not group elements. Check whether the Weyl group action on them has anything to do with the (ℤ/11)² translations of the Eisenstein torus, or whether the match really is only of index sets. My expectation is the latter, and it should be recorded either way.
- **[E37 carried, now more pointed]** The ℤ₃ redo of the L4197 magic-square question — ℤ₃ is now known to be the smallest code that sees orientation.
- **[A6 reframed, E34, E32, E36, E16, E17, E4, E19, E20, A7, A8 carried]** As listed in `LEADS_consolidated_20261224.md`.

## Sources
- File:Hydrogen Density Plots.png, Wikimedia Commons — PoorLeno, 17 August 2008, public domain. Described as "Hydrogen density plots for n up to 4"; brighter areas represent higher probability of finding the electron.
