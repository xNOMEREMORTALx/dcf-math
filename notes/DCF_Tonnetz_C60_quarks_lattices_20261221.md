# Buckyball tuning, quark ratios, and the lattice chain from the Tonnetz to the 600-cell and E8
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 21 December 2026
**Status: DEVELOPMENT, NOT GRADED.** No pre-registration; nothing here enters the 720 / 1,001 record. Labels: **[P]** proved, **[V]** verified by computation this session, **[L]** from a source I looked up (named), **[G]** general knowledge, not checked, **[D]** description only.
Scripts and raw outputs: `notes/dev_lattice_20261221/` (`c60_modes.py`, `tuning_null.py`, `su3_weights.py`, `lattice_chain.py` and their `_output.txt`).

## 0. Pending leads closed first
- **L4165 graded: 3 of 3** (`rounds_out/L4165_grade_output.txt`). All four frozen files matched their ledger hashes first. K1: the closed form f(n) = (J₂(n) − c(n)φ(n))/2 has 0 violations over n = 126…400. K2: the six-residue criterion has 0 disagreements in 10,341,100 pairs. K3: the χ ≠ 0 share is 0.005262, inside [0.0025, 0.0065].
- **[T2-lit] done: prior art.** Altshuler (1973) classified the 6-regular triangulations of the torus (all of the form T(r, s, t)) **[L]**, and a degree-regular-triangulation paper (arXiv math/0403433) states that an n-vertex torus triangulation exists for every n ≥ 7 **[L]**. So the n ≥ 7 existence result and the circulant-graph form are classical. **Do not claim novelty** for the six-residue criterion or the count; at most it is a convenient restatement for ℤ/n with generators a, b, a + b. One curiosity from the same literature: the 6-regular Cayley graph Γ(ℤ₃₇, {1, 10, 11}) has 1 + 10 = 11, so it is a "37-note Tonnetz" **[L, D]**.

## 1. What tuning can a buckyball have?
**C60 is not tuned to anything; it has a fixed set of vibrational modes set by symmetry and bond stiffness.**
- **The mode count [V].** C60 has 60 atoms, so 3 × 60 − 6 = 174 vibrations. A simple icosahedral spring model with four different random force-constant sets gave, every time, exactly **6 zero modes, 174 vibrations, 46 distinct frequencies, with multiplicities {1: 3, 3: 16, 4: 12, 5: 15}**. That is the group-theory result (2A_g + 3T₁g + 4T₂g + 6G_g + 8H_g + A_u + 4T₁u + 5T₂u + 6G_u + 7H_u). The pattern comes from symmetry alone, not from the force constants.
- **The frequencies [L].** A published model gives 46 values from 162.1 to 1579.3 cm⁻¹ (arXiv:1105.0775 Table I, *calculated, not measured*): 4.9 to 47.3 THz **[V arithmetic]**, a span of 3.28 octaves. Ten Raman and four infrared lines are measured; Raman 273, 437, 496, 710, 774, 1099, 1250, 1428, 1470, 1575 and infrared 527, 577, 1183, 1428 cm⁻¹ (Latham 1992 table, Bethune 1990 and Meijer et al.) **[L]**.
- **Time scale.** One cycle of the 496 cm⁻¹ breathing mode lasts 67 fs; 17 cycles last 1.1 ps **[V arithmetic]**.
- **Not a harmonic series.** The modes are not integer multiples of a fundamental. The one ratio that looks musical, A_g(2)/A_g(1) = 1470/496 = 2.964, is 21.1 cents flat of 3:1 **[V]**. A single ratio proves nothing.

**Does the spectrum sit on a musical grid more than chance? No (matched null, 4,000 draws each).**

| set | 12-TET best-anchor RMS | null median | P(null ≤ observed) | pairs within 10 cents of a 5-limit just interval | null mean |
|---|---|---|---|---|---|
| 46 calculated modes | 24.3 cents | 26.3 | 0.077 | 191 of 1,035 | 189.2 |
| 14 measured first-order lines | 21.9 cents | 24.2 | 0.192 | 10 of 91 | 16.6 |

Any set of notes is within 50 cents of some 12-TET grid, so only the comparison with random frequencies over the same range means anything. Both sets are indistinguishable from chance; the measured lines have *fewer* just-interval pairs than chance. The 0.077 is not significant and is one of five tests in this note.

**What tuning knobs does C60 have?**
- **Isotopes: an exact transposition [P, harmonic model].** Replacing all ¹²C with ¹³C scales every frequency by √(12/13), a uniform shift of −69.3 cents. Every interval is preserved, so the whole spectrum is transposed. A partial ¹³C substitution breaks the symmetry and splits or activates modes instead **[L]** (Martin et al., cond-mat/9411032).
- **Symmetry breaking:** a crystal field, charging, doping or pressure shifts modes unequally, so it detunes rather than transposes **[G]**.
- **Every fullerene has 12 pentagons [P].** With V − E + F = 2 and all vertices of degree 3, p₅ = 12 regardless of size; for C60 the face count gives p₅ = 12, p₆ = 20 **[V]**. This is the exact opposite of the Tonnetz torus: 12 pentagon defects supply the curvature of a sphere, and the flat {3,6} torus needs none.

## 2. Quarks
- **Mass ratios against 12-TET [V].** With PDG 2024 masses **[L]** (u 2.16, d 4.70, s 93.5, c 1273, b 4183, t 172,570 MeV), the 15 pairwise ratios deviate from the nearest semitone by an RMS of 29.7 cents against a null median of 30.5 (6 log-uniform masses, same extremes; 100,000 draws): **P = 0.37**, nothing there.
- **The value is not stable [V].** With 5% scatter per mass, the RMS ranges from 20.7 to 32.6 cents (5th to 95th percentile). PDG quotes u, d and s as MS-bar at 2 GeV, c and b as MS-bar at their own mass, and t from direct measurement **[L]**, so ratios between them mix schemes and mean no fixed number. A 12% change in one mass moves a ratio by two semitones.
- **A real lattice link [V].** The quark model's SU(3) irreps are drawn on the same triangular A₂ lattice as the Tonnetz. The number of distinct weights of the irrep (n, n) is **H_{n+1}** (7, 19, 37, 61, 91 for n = 1…5, checked to n = 11) and of (n, 0) is T_{n+1}; the octet has 8 states on 7 weights and the decuplet is a triangle of 10. These are the same centred hexagonal numbers as the Tonnetz balls of §A2, because both are hexagonal regions of one lattice. That is a shared geometry, not a physical link between music and quarks.
- **Not tested here:** the project's earlier claims about quarks and the numbers 1–12 (e.g. `QUARK GENERATION THEOREM.txt`) remain unverified.

## 3. The lattice chain (all [V] unless marked)
| structure | what it is | nearest-neighbour count |
|---|---|---|
| A₂, the triangular lattice | the Tonnetz plane; SU(3) weights | 6 |
| A₃ = D₃, face-centred cubic | gold's crystal lattice **[G]** | 12 |
| D₄ | its 24 roots are the vertices of the 24-cell | 24 |
| E₈ | 240 roots | 240 |
| Leech lattice | 24 dimensions | 196,560 (from E₄³ − 720Δ) |

- **A₂ sits inside E₈.** Roots orthogonal to an A₂ pair: 72, the E₆ roots; the rest split as 6 (A₂) + 72 (E₆) + 162 (= 2 × 3 × 27) = 240.
- **The 600-cell.** 120 unit icosians form a group: 720 edges, 12 neighbours per vertex, **600 tetrahedral cells**; element orders 1, 2, 3, 4, 5, 6, 10 with counts 1, 1, 20, 30, 24, 20, 24. The vertices split into **12 planar decagons** (cosets of a cyclic subgroup of order 10). The 12 is Lagrange's 120/10, the same 12 as the vertices of an icosahedron.
- **E₈ = 600-cell ∪ φ · 600-cell.** In exact Q(√5) arithmetic, the 120 unit icosians, each paired with a conjugate block scaled by φ, together with 120 φ-multiples, give 240 vectors of equal length with all inner products in {−2, −1, 0, 1, 2} (after scaling), closed under reflection, rank 8: the E₈ root system. The first four coordinates give 120 unit vectors and 120 of length φ. This agrees with Conway–Sloane, Moxness (arXiv:2311.01486) and Koca et al. **[L]**.
- **Where 240 meets moonshine.** E₈'s theta series is E₄ = 1 + 240q + 2160q² + …. Then j = E₄³/Δ = q⁻¹ + 744 + 196884q + 21493760q² + …, with 196884 = 1 + 196883. The E₈ level-1 character E₄/η⁸ = 1 + 248q + 4124q² + …, and its **cube equals j**; 248 = 240 + 8. The Leech lattice count 196,560 is the q² coefficient of E₄³ − 720Δ. The Monster group itself is tied to the Leech lattice construction (not E₈) **[G]**; the 240 reaches moonshine through E₄, not through a Monster-E₈ structure.
- **Crystals [V].** A lattice can have n-fold rotation symmetry only for n = 1, 2, 3, 4, 6. Five-fold symmetry (the 600-cell, C60) cannot tile space periodically, so it appears in quasicrystals, which can be built by projecting a higher-dimensional lattice **[G]**; an E₈ to 4D quasicrystal construction is reported by Elser and Sloane (1987) **[G, unchecked]**.
- **The Tonnetz torus is a crystal supercell [P].** The map (a, b) ↦ 3a + 4b mod 12 from the triangular lattice onto ℤ/12 is onto, so the 12-note torus is the plane lattice modulo an index-12 sublattice: a 12-site cell with periodic boundaries.

**The 24s are a collision [V].** The Tonnetz transposition/inversion group acts simply transitively on the 24 triads, with **13** involutions (dihedral of order 24). The 24 vertices of the 24-cell form the binary tetrahedral group with **1** involution. Same order, different groups. This agrees with the earlier finding that the 24 in §A2's mod-24 table is a separate collision.

**Where 12, 24, 120 and 240 come from (so none is cited as a link):**
- 12 notes, ℤ/12 — Tonnetz vertices.
- 12 pentagons of any fullerene — Euler's formula.
- 12 neighbours in FCC — kissing number of A₃.
- 12 vertices of an icosahedron, and 12 decagons in the 600-cell — icosahedral group order 120.
- 24 triads, 24-cell, Leech's 24 dimensions, Δ = η²⁴ — four different origins.
- 240 E₈ roots = 2 × 120.
Small integers recur across mathematics, so a shared count is weak evidence. A link needs a map, and the only maps found here are the A₂ ones above.

## 4. What this gives and does not give
**Gives:** a map of which connections are real mathematics (A₂ in the Tonnetz, SU(3) and E₈; E₈ as two 600-cells; E₄ and j) and which are counting coincidences (the 24s and the 12s); a null for the C60 and quark "harmonic" ideas.
**Does not give:** any route from the Tonnetz to physical constants, hydrogen, the Monster or biology. T5 stays closed.

## Summary
L4165 passes 3 of 3, and the torus criterion is prior art (Altshuler 1973), so no novelty claim. C60 has 174 vibrations in 46 symmetry-fixed frequencies (multiplicities {1: 3, 3: 16, 4: 12, 5: 15}, verified), spanning 3.28 octaves; they are not harmonic, and against random frequencies the spectrum is no closer to 12-TET than chance (P = 0.077 and 0.19). The one exact "tuning" is isotope substitution, a uniform transposition of −69 cents. Quark mass ratios are null (P = 0.37) and unstable across mass schemes. The solid links are lattice ones: the Tonnetz is A₂, SU(3) weight counts are the centred hexagonal numbers, A₂ sits in E₈, E₈'s 240 roots are two 600-cells, and E₄ gives the 240 inside the moonshine j-function.

## Potential leads for future research
- **[C60-exp46]** Obtain the experimentally assigned 46 modes (Menéndez and Page; Martin et al. 1994) and rerun the same test, pre-registered, on blind data.
- **[Quark-one-scheme]** Run all six masses in one scheme and at one scale using renormalisation-group running before any ratio test. The test above cannot mean anything until then.
- **[SU3-Tonnetz dictionary]** A short note giving the explicit map between Tonnetz balls and the weights of (n, n); low novelty, useful for §A2.
- **[Elser-Sloane check]** Look up the E₈ to 4D quasicrystal construction and the Monster–Leech link, both currently [G].
- **[T2-cite]** Add Altshuler (1973) to the Tonnetz note and to H2 §A2 as prior art.
- **[Record reconcile]** L4157 (3 of 6), L4161 (5 of 6), L4165 (3 of 3) and L4153 (3 of 3) are not in the README record; L4141, L4145 and L4149 are also open. Your call whether Tonnetz rounds count.
- **[L4149 stages 2+]** Still waiting for a long session (about 5 hours).
- **[T5 stays closed]** None of this supports a physical role for the Tonnetz.
