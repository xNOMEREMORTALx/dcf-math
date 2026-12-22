# Anyon braiding, the Tonnetz and the fullerene: where they genuinely meet, and where they do not
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 22 December 2026

**Status: DEVELOPMENT, NOT GRADED.** No pre-registration; nothing here enters the record. Follows `rounds/L4165_report.md` and `DCF_Tonnetz_integration_20261220.md` v2.

**Labels:** **[P]** proved · **[V]** verified by computation this round · **[L]** from the literature · **[D]** description only · **[✗]** checked and false.

**Code and output:** `notes/dev_braid_20261222/dev_braid_tonnetz_fullerene.py`, `dev_output.txt`.

---

## 1. The honest summary first
All three objects live on a surface, and that is the whole of the connection:

| object | surface | what lives on it |
|---|---|---|
| **Tonnetz** (n; a, b) | **torus**, χ = 0 | a {3,6} triangulation; 12-TET has 12 vertices, 36 edges, 24 triads |
| **Fullerene C60** | **sphere**, χ = 2 | a {6,3}-type trivalent map; 12 pentagons + 20 hexagons |
| **Anyons** | any surface; the **torus** is the standard one | a Hilbert space whose dimension counts the anyon types |

**There is one real bridge and it is the modular group SL(2, ℤ).** Everything else below is either a theorem about Euler characteristic or a collision of numbers.

## 2. Fullerene and Tonnetz are the same tiling problem at two different χ [P] [V]
For a trivalent map whose faces are only pentagons and hexagons, counting gives **p₅ = 6χ**, with the hexagon count free.
- **Sphere (χ = 2): exactly 12 pentagons, always.** C60 verified: V − E + F = 60 − 90 + 32 = 2, and 12 + 20 = 32 faces.
- **Torus (χ = 0): zero pentagons.** Every face is a hexagon. The 12-TET Tonnetz verified: 12 − 36 + 24 = 0.

So "why does a fullerene need exactly 12 pentagons" and "why is the Tonnetz all hexagons" are **the same question with two answers**, set by the Euler characteristic. The 12 is a curvature count, not a musical 12.

## 3. The dual of a Tonnetz torus is a toroidal fullerene [P] [V]
Dualising the Tonnetz (n; a, b) swaps V ↔ F:

| Tonnetz | its dual |
|---|---|
| V = n vertices (pitch classes) | n hexagonal faces |
| E = 3n | E = 3n |
| F = 2n triangles (chords) | 2n trivalent vertices |

**The dual is an all-hexagon trivalent torus map: a carbon nanotorus with 2n atoms.** These are real molecules in the literature: <cite index="45-1">a nanotorus is a nanotube whose ends are connected, classified by a chiral vector C_h = nT₁ + mT₂ and a translational vector</cite>, and <cite index="44-1">any toroidal carbon nanotube with all faces hexagonal can be formed by bending and connecting a nanotube</cite>.

**So each n-TET Tonnetz is the chord graph of a 2n-atom carbon nanotorus.** The L4165 count applies directly:

| n (tuning) | atoms 2n | torus generator pairs f(n) | distinct shapes (sublattices) |
|---|---|---|---|
| 12 | 24 | 30 | 15 |
| 18 | 36 | 72 | 24 |
| **30** | **60** | **240** | **60** |
| 60 | 120 | 1080 | 135 |

**C60 itself is not one of them.** A 60-atom *toroidal* fullerene is the dual of an n = 30 Tonnetz, and there are 60 distinct ones. Real C60 is spherical, so it has 12 pentagons and no Tonnetz exists on it: a {3,6} triangulation requires χ = 0.

**A false step caught [✗].** I expected the number of index-n sublattices to be J₂(n)/φ(n). It is **σ(n)**; J₂(n)/φ(n) counts only those with **cyclic** quotient. They agree for squarefree n (30: both 72) and differ otherwise (8: 12 vs 15). Recorded because it is exactly the kind of plausible identity that slips through unchecked.

## 4. Where braiding actually touches the torus: SL(2, ℤ) [P] [V] [L]
1. **Anyons on a torus.** A topological phase on a torus has a ground-state space whose dimension is the number of anyon types (2 for Fibonacci), and the mapping class group of the torus, SL(2, ℤ), acts on it through the modular matrices S and T.
2. **Verified this round for Fibonacci [V]:** S is unitary; S² = charge conjugation; **(ST)³ = S² with central charge c = 14/5**; the quantum dimensions are (1, φ) with total dimension √(1 + φ²) = 1.902113.
3. **Braiding enters through three strands [P] [V].** The braid group B₃ surjects onto SL(2, ℤ): σ₁ ↦ [[1,1],[0,1]], σ₂ ↦ [[1,0],[−1,1]]. Verified: the braid relation holds and (σ₁σ₂)³ = −I, so B₃ modulo its centre is PSL(2, ℤ).
4. **So an anyon theory's modular data is also a B₃ representation.** Separately, the Fibonacci B₃ representation on the two-dimensional space was checked directly: the braid relation holds and the monodromy is **−1/φ² = −0.382**, matching the measured −0.39 ± 0.04 (Xu et al. 2024).
5. **The Tonnetz torus carries the same group.** It is a flat torus ℝ²/Λ with Λ an index-n sublattice, and changes of basis for Λ are SL(2, ℤ). The nanotorus literature says this plainly: <cite index="52-1">"the appearance of these modular symmetries is entirely expected, for they result directly from the geometry of the compactification"</cite>.

**The honest statement:** SL(2, ℤ) acts on the Tonnetz torus because it is a lattice quotient, and on an anyon torus because it is the mapping class group. **The same group acts on both for different reasons.** Nothing carries musical or chemical content across; there is no braiding of pitch classes and no anyon in a Tonnetz.

## 5. Are there anyons in a fullerene or in graphene? No [L]
- **C60 is a molecule, not a 2D topological phase.** Anyons need an extended two-dimensional system with topological order. A 60-atom cage has neither.
- **Graphene is the closest real case, and it is the Tonnetz lattice's dual** (honeycomb = dual of triangular). Hou, Chamon and Mudry showed that <cite index="42-1">a mechanism fractionalises the electron in graphene-like systems while leaving time-reversal symmetry unbroken</cite>, with a Kekulé vortex binding charge e/2. But their own framing separates the two ideas: <cite index="42-1">in the fractional quantum Hall effect, Laughlin quasiparticles have both fractional charge and fractional (anyon) statistics</cite> — in the graphene case it is **fractional charge without established anyonic braiding**.
- **So the carbon side of this note reaches fractional charge, not braiding.** Any DCF statement that Fibonacci anyons live in fullerenes or graphene would be false.

## 6. Collisions, recorded so they are not mistaken for links [D]
| coincidence | why it is a collision |
|---|---|
| 24 triads in the Tonnetz; the PLR group has order 24 | 24 = 2 × 12, one major and one minor triad per pitch class. Unrelated to §A2's mod-24, which is 8 × 3 from Legendre symbols (lead T3) |
| 12 pentagons in C60; 12 pitch classes | the 12 is 6χ on a sphere; the other is a tuning convention |
| φ in the Fibonacci anyon; φ in DCF's Fibonacci work | genuinely the same φ, as the root of x² = x + 1 — but there it is a quantum dimension, an eigenvalue of a fusion rule, with no decimal-digit content |
| 60 atoms in C60; 60 in the Fibonacci wheel | different 60s |

## 7. What this adds to the project
- **The music thread and the carbon thread are now one object:** an n-TET Tonnetz and a 2n-atom nanotorus are dual maps on the same torus, and L4165's count counts both.
- **The physics boundary is unchanged.** Lead T5 stands: no route runs from this torus to physical constants. SL(2, ℤ) is a shared *group*, not a shared cause.
- **One candidate for a graded round** is in the leads below; everything else here is exposition of known mathematics.

## Summary
- **Fullerene and Tonnetz are the same tiling problem at different curvature:** a trivalent pentagon/hexagon map has p₅ = 6χ, so a sphere needs exactly 12 pentagons (C60) and a torus needs none.
- **Every torus Tonnetz is dual to a carbon nanotorus** with 2n atoms, so the L4165 count counts both. A 60-atom toroidal fullerene is the dual of an n = 30 Tonnetz, and there are 60 distinct ones; real C60 is spherical and is not among them.
- **Braiding meets the Tonnetz only through SL(2, ℤ)**, which acts on an anyon torus as its mapping class group and on the Tonnetz torus as lattice basis change. B₃ surjects onto it, and the Fibonacci modular data and monodromy were re-verified exactly.
- **No anyons in carbon:** graphene gives fractional charge at a Kekulé vortex, not established anyonic braiding.
- **One plausible identity was checked and failed:** index-n sublattices number σ(n), not J₂(n)/φ(n).

## Potential leads for future research
- **[B1 nanotorus count, gradeable]** Pre-register that the number of distinct torus sublattices for each n (15, 24, 39, 60, 63, 135 for n = 12, 18, 24, 30, 36, 60) has a closed form in terms of σ and φ, derive it, then test it blind on a disjoint range. This is the shape-count behind both the Tonnetz and the nanotorus, and it is the one new item here.
- **[B2 Altshuler cross-check]** Compare the shape counts above with Altshuler's 1973 enumeration of {3,6} torus maps up to isomorphism; they should differ by the extra symmetries he quotients out. A direct test of whether the L4165 count is a corollary of his.
- **[B3 nanotorus literature]** Berger–Avron's classification of toroidal molecules and the chiral/translational vector pair (C_h, T) give the same sublattice data. Check whether our (a, b) parameterisation is theirs re-labelled, before any claim.
- **[B4 metallicity]** Nanotori are metallic, semiconducting or insulating by their (C_h, T); ask whether that property has a clean description in Tonnetz terms (which generator pairs). Literature first; this is a known result in physics, not a DCF discovery.
- **[B5 do not pursue]** Fibonacci anyons in fullerenes or graphene; braiding of pitch classes; any route from SL(2, ℤ)-on-a-Tonnetz to physical constants. Subsumed under T5.

## Sources
- Catanzaro, M. J. (2011). Generalized Tonnetze. *Journal of Mathematics and Music* 5, 117–139.
- Altshuler, A. (1973). Construction and enumeration of regular maps on the torus. *Discrete Mathematics* 4(3), 201–217.
- Hou, C.-Y., Chamon, C. and Mudry, C. (2007). Electron fractionalization in two-dimensional graphenelike structures. *Phys. Rev. Lett.* 98, 186809. arXiv:cond-mat/0609740.
- Berger, J. and Avron, J. E. (1995). A classification scheme for toroidal molecules. arXiv:mtrl-th/9502001.
- Modular symmetries of the carbon nanotorus: *Phys. Rev. B* 84, 085444 (2011).
- Xu et al. (2024). Fibonacci anyon monodromy measurement, *Nature Physics* (as cited in H2).
