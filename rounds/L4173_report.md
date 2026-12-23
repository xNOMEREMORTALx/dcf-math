# DCF L4173: anyon braiding on the Tonnetz and the fullerene, part two. The toric-code degeneracy on a Tonnetz complex is 4^gcd(a,b,n) (blind, 0 violations), the doubled Fibonacci torus degeneracy is 4 and not 2, and a fullerene's twelve pentagons are exactly the curvature that kills it (5 of 6)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 23 December 2026

**Pre-registration:** `PREREGISTERED_L4173_anyon_tonnetz_fullerene.txt`, SHA-256 `e53e1ad6…80ec`, hashed, committed and pushed (`a893f59`) before anything in the blind range or in parts B and C was computed.

**Raw output:** `rounds_out/L4173_tool_output.txt`, committed before grading. **Grade:** `rounds_out/L4173_grade_output.txt`.

**Follows** `rounds/L4169_report.md` (graded 4 of 4) and the two development notes of 22 December. This round closes their open leads **[A2]** (string-net degeneracy) and **[A4]** (pentagon holonomy), and adds two new laws about the toric code on Tonnetz complexes.

**Labels:** **[P]** proved · **[V]** verified this round · **[B]** passed blind · **[L]** cited source · **[✗]** checked and false.

---

## 1. The answer, in one table
The question "how does anyon braiding relate to the Tonnetz and to the fullerene" was settled in L4169. The surface decides everything, and the two objects sit on opposite sides of it:

| | Tonnetz (n; a, b) | fullerene C60 |
|---|---|---|
| surface | **torus**, χ = 0 | **sphere**, χ = 2 |
| curvature defects | **none** — every face a triangle, every vertex 6-valent | **exactly 12 pentagons**, forced by p₅ = 6χ |
| ℤ₂ toric code ground states | **4** | **1** |
| independent ℤ₂ Wilson loops | **2** = 2g | **0** = 2g |
| what braiding means there | global topology: anyons can live here | local defects: valley holonomy, not anyons |

**The new unifying line [P][V]:** on both objects, **log₂(ground states) = 2g**, and the same GF(2) computation gives it. The 12 pentagons of a fullerene are not a counterpart of the 12 notes; they are the price of genus 0, and they are exactly what removes the degeneracy that braiding needs.

## 2. L4173, blind on n = 20…30: the toric code on a Tonnetz complex
I rebuilt the ℤ₂ toric code independently (qubits on edges, star and plaquette operators, GSD = 2^(E − rank A − rank B) over GF(2)). It reproduces all eight values the 22 December note had computed, then was frozen and run on n = 20…30, every pair 1 ≤ a ≤ b ≤ n − 1 (3,355 pairs).

| prediction | result | verdict |
|---|---|---|
| **N1** GSD = 4^gcd(a,b,n) for every pair whose six residues ±a, ±b, ±(a+b) are distinct and nonzero | **0 violations** | **PASS** |
| **N2** #{pairs with GSD = 4} equals f(n) for odd n, and exceeds it for even n | odd: 156, 198, 240, 270, 336, all exact; even: 130 > 108, 145 > 120, 172 > 156, 210 > 180, 267 > 234, 260 > 240 | **PASS** |
| **N3** the doubled Fibonacci string net has torus degeneracy 4, not 2 | 4 objects, dims 1, φ, φ, φ²; all 64 Verlinde coefficients non-negative integers; doubled S unitary | **PASS** |
| **N4** the chiral Fibonacci genus dimensions g = 1…6 are integers, the first four being 2, 5, 15, 50 | **2, 5, 15, 50, 175, 625** | **PASS** |
| **N5** C60 flux system solvable, rank 31, nullity 59 | **rank 0** — the harness found no faces (§5) | **FAIL** |
| **N6** every 60-atom nanotorus dual to a Tonnetz at n = 30 has rank 29, nullity 61 | all **240** torus pairs: (29, 61) | **PASS** |

**Round score: 5 of 6.**

**What N1 means.** A Tonnetz complex with gcd(a, b, n) = g is **g disjoint tori**, so its code has 2 logical qubits per component: GSD = 4^g. The toric code therefore reads off the component count directly from the generators.

**What N2 means, and it is the interesting half.** For odd n the toric code is a perfect torus detector: the number of pairs with GSD = 4 is exactly the L4165 count f(n) = (J₂(n) − c(n)φ(n))/2. **For even n it over-counts**, by 22, 25, 16, 30, 33 and 20 at n = 20…30. So there are non-torus complexes at even n that a ℤ₂ code cannot tell from a torus: GSD = 4 is necessary but not sufficient. This was the forecast I rated 80%, and it held.

## 3. The string-net correction [P][V]
The 22 December note said, marked as unchecked general knowledge, that a Fibonacci string net on a Tonnetz torus "would have degeneracy 2, one state per anyon type". **That is the chiral (Reshetikhin–Turaev) count, not the string-net one [✗].**

A Levin–Wen string net built from a category C realises its **Drinfeld double** Z(C). Fibonacci is modular, so Z(Fib) = Fib ⊠ Fib-bar: **4 anyons**, with quantum dimensions **1, φ, φ, φ²** and total dimension (1 + φ²) = 2 + φ. Verified this round: the doubled S is unitary, and all 64 doubled Verlinde fusion coefficients come out as non-negative integers.

**So on one Tonnetz torus:**
- the **ℤ₂ toric code** has 4 ground states, 4 abelian anyons (1, e, m, ε);
- the **Fibonacci string net** also has 4 ground states, but 4 anyons of dimensions 1, φ, φ, φ², two of which braid non-abelianly.

**Same number, different physics.** The 12-note Tonnetz is a 12-site lattice that supports either.

**A side result [V]:** the chiral Fibonacci genus dimensions are **2, 5, 15, 50, 175, 625** for g = 1…6. Every term past the first is divisible by 5, and the last is 5⁴.

## 4. The fullerene side, closing [A4]
**Why pentagons [P][V].** For a trivalent map with only pentagons and hexagons, p₅ = 6χ. A sphere forces **12 pentagons, always**; a torus forces **none**. Verified: C60 is 60 − 90 + 32 = 2 with 12 + 20 faces.

**The ℤ₂ valley flux.** Circling an odd-membered ring exchanges the K and K′ valleys **[L]**, so the valley degree of freedom sees a ℤ₂ gauge field whose flux is −1 through every pentagon and +1 through every hexagon. Asking whether that field exists, and how many global holonomies it leaves free, is one GF(2) system — the same kind the toric code uses.

**Result (amendment a, development):**

| | C60, sphere | 60-atom nanotorus, dual of a Tonnetz at n = 30 |
|---|---|---|
| V, E, F | 60, 90, 32 (12 + 20) | 60, 90, 30 (all hexagons) |
| face-matrix rank | 31 = F − 1 | 29 = F − 1 |
| nullity | 59 | 61 |
| gauge freedom (V − 1) | 59 | 59 |
| **independent global holonomies** | **0** | **2** |
| toric-code GSD | 1 | 4 |

**The pentagon flux configuration does exist on C60** (the system is solvable, because 12 is even), but it leaves **no** global holonomy: every ℤ₂ loop is fixed by the local fluxes. The same molecule bent into a torus has **two** free holonomies and nothing frustrating them. That is the whole difference between the two carbon shapes, in one computation.

**Still not anyons [G].** The valley holonomy is a single-particle band-structure effect in a fixed lattice. Anyons are excitations of a gapped, topologically ordered many-body state with a degenerate ground space. A 60-atom cage has neither. **A fullerene's pentagons are non-abelian defects of a gauge connection, not anyons** — unchanged from L4169.

## 5. The failure, and what caused it [✗]
**N5 failed because my own harness found zero faces on C60.** The chordless-cycle search rejected the closing vertex of every cycle: its chord test excluded any neighbour adjacent to an earlier path vertex, including the starting vertex, which is exactly what closes a cycle. So it returned no pentagons and no hexagons, the face matrix was empty, and the rank came out 0 instead of 31.

**The failure stands in the record.** Fixing a harness is not the parser-only grader fix the protocol allows, so the round is 5 of 6, not 6 of 6.

**Amendment a (`rounds/dcf_anyon_L4173a_amendment.py`, output `rounds_out/L4173a_partC_output.txt`), development, not graded:** with the one-line fix, the search finds **32 coplanar faces, 12 pentagons and 20 hexagons, χ = 2**, and the flux system is **solvable with rank 31 and nullity 59** — exactly what N5 predicted. So the prediction was right and the code was wrong, which is the least useful way to be right.

## 6. What this does and does not give the project
**Gives:**
- a second graded confirmation that the Tonnetz tori of L4165/L4169 are genuine tori, now from an independent physical model (the toric code) rather than from Euler characteristic;
- the law GSD = 4^gcd, which turns the generator gcd into a count of components;
- a corrected string-net fact, and the exact doubled Fibonacci data;
- the pentagon count and the global holonomy count as one GF(2) statement covering both carbon shapes.

**Does not give:** any route from music to physics. 12-TET is a human tuning convention and C60's valley holonomy is band structure, so **T5 stays closed**. The two 12s (notes, pentagons) remain a collision, as recorded on 21 December.

## Summary
- **The relation, settled:** the Tonnetz is a torus, so a topological phase on it has a degenerate ground space — the setting anyons need; a fullerene is a sphere, so it has none, and its twelve pentagons are the curvature defects that genus 0 forces. On both, log₂(ground states) = 2g, from the same GF(2) computation.
- **New and blind (5 of 6):** the toric code on a Tonnetz complex has GSD = 4^gcd(a,b,n), with 0 violations over 3,355 pairs; the count of GSD-4 pairs equals the L4165 formula exactly for odd n and exceeds it for even n.
- **Corrected:** a Fibonacci string net on a Tonnetz torus has **4** ground states, not 2, with anyon dimensions 1, φ, φ, φ²; the chiral genus dimensions are 2, 5, 15, 50, 175, 625.
- **Failed:** N5, because my face-finder was broken. With the fix, C60 gives 12 pentagons, rank 31, nullity 59 and zero global holonomies, as predicted — reported as development, while the failure stands.

## Potential leads for future research
- **[A6 even-n over-count]** Identify which even-n complexes have GSD = 4 without being tori (n = 20 has 22 of them). A ℤ₃ or doubled-Fibonacci code on the same complexes should separate them; that is the next blind test.
- **[A7 genus dimensions in OEIS]** 2, 5, 15, 50, 175, 625 for the chiral Fibonacci theory — check by hand alongside f(n) and t(n). Three candidate entries now.
- **[A2 done]** String-net degeneracy closed: 4, not 2.
- **[A4 done]** Pentagon holonomy closed: the flux exists, leaves no global holonomy on the sphere, and two on the nanotorus.
- **[A8 nanotorus catalogue]** The 240 torus pairs at n = 30 are 240 distinct 60-atom all-hexagon nanotori; compare the count ψ(30) − 12 = 60 shapes with the carbon-nanotorus literature's (n, m) classification.
- **[A5 stays closed]** No claim that C60 hosts anyons, and none that 12 notes and 12 pentagons are related.
- **[Record reconcile]** L4153, L4157, L4161, L4165, L4169 and now L4173 are still outside the README's 720 / 1,001 line, along with L4141, L4145 and L4149. Your call.

## Sources
- Levin, M. and Wen, X.-G. (2005). String-net condensation. *Phys. Rev. B* 71, 045110 (the string net realises the Drinfeld double).
- Xu, S. et al. (2024). Non-Abelian braiding of Fibonacci anyons with a superconducting processor. *Nature Physics* 20, 1469–1475.
- Castro Neto, A. H. et al. (2009). The electronic properties of graphene. *Rev. Mod. Phys.* 81, 109 (valley exchange around an odd-membered ring).
- Catanzaro, M. J. (2011). Generalized Tonnetze. *J. Math. Music* 5, 117–139.
- Altshuler, A. (1973). Construction and enumeration of regular maps on the torus. *Discrete Math.* 4(3), 201–217.
