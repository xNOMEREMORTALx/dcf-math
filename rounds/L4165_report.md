# DCF L4165: the Tonnetz torus criterion is prior art (Catanzaro 2011; Altshuler 1973); the closed-form count, with its proof, passed blind on 10.3 million pairs (3 of 3)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 22 December 2026

**Follows:** `DCF_Tonnetz_integration_20261220.md` v2 and `rounds/L4157_L4161_report.md`.

**Pre-registration:** `PREREGISTERED_L4165_tonnetz_closed_form.txt`, SHA-256 `2187905c…1807`. It was hashed, committed and pushed (`7dbf5fc`) before anything for n ≥ 126 was computed.

**Raw output:** `rounds_out/L4165_tool_output.txt`, committed (`97ca94d`) before grading.

**Grader output:** `rounds_out/L4165_grade_output.txt`.

**Scope.** Pure integer computation, no downloads. Nothing physical, musical or biological is claimed.

---

## 1. Literature check [T2-lit]: the criterion is not new
**M. J. Catanzaro, "Generalized Tonnetze", *Journal of Mathematics and Music* 5 (2011) 117–139** (arXiv:1612.03519). He studies C(n₁, n₂, n₃): triads whose three cyclic gaps add up to N.
- **His Theorem 15:** C(n₁, n₂, n₃) is connected exactly when gcd(n₁, n₂, n₃) = 1.
- **His Theorem 23:** if n₁ < n₂ < n₃ ≠ N/2, it is a disjoint union of tori.
- **He also classifies the degenerate cases:**
  - augmented triads give separate triangles;
  - C(n, n, 2n) gives spheres (tetrahedron boundaries);
  - two equal gaps give cylinders (N even) or Möbius bands (N odd);
  - a tritone gap gives a ring of tetrahedra.

**The translation is exact.** For the triad {x, x+a, x+a+b}, the six edge directions ±a, ±b, ±(a+b) are ±g₁, ±g₂, ±g₃, where g₁, g₂, g₃ are the three cyclic gaps. "Six distinct nonzero residues" means exactly "three distinct gaps, none equal to N/2". So **the L4161 theorem is Catanzaro's Theorems 15 + 23 in other notation.**

**What this changes.**
- The L4157/L4161 result is downgraded from "new theorem [V]" to **"independent, pre-registered, blind confirmation of a published theorem"**. The 8 of 12 graded predictions stand as graded.
- No DCF document may call the criterion new.
- His degenerate-case classification also answers most of lead [T2-genus].

**A second, independent source.** A parallel session (`notes/DCF_Tonnetz_C60_quarks_lattices_20261221.md`, commit e19daac, which graded this same round identically) found **Altshuler (1973)**: he classified the 6-regular triangulations of the torus. So the criterion is classical twice over.

**What Catanzaro does not give:** an exact count. He offers only the heuristic that tori are about aN² and degenerate cases about cN. The count is §3. Its novelty is **unclear**: Altshuler's paper is titled *Construction and enumeration of regular maps on the torus*, so it already counts these maps up to isomorphism. Our count is of labelled generator pairs on ℤ/n, a different count, but may still be a routine corollary. **Default: no novelty claim** until the OEIS/literature check [T2-OEIS] is done by hand.

## 2. The proof, half a page [T2-proof]
**Setting.** Vertices ℤ/n; edges {x, x+d} for d ∈ {a, b, c = a+b}; triangles {x, x+a, x+c} and {x, x+b, x+c}. TORUS has the L4157 meaning: connected, 6-valent, every edge on exactly 2 distinct triangles, χ = 0.

**(⇐) If gcd(a, b, n) = 1 and the six residues ±a, ±b, ±c are distinct and nonzero:**
1. **Degree.** Each vertex has exactly 6 distinct neighbours, so the 3n edges are distinct.
2. **Triangles.** Every triangle contains a c-edge {x, x+c}, and 2c ≠ 0, so that edge fixes x. Two triangles with the same vertex set would then force a ≡ b, which is excluded. So the 2n triangles are distinct.
3. **Counts.** V = n, E = 3n, F = 2n, so χ = 0. Every edge lies on exactly the two lattice triangles beside it.
4. **Closure.** The link of every vertex is a 6-cycle on distinct vertices, so the complex is a closed surface.
5. **Connected.** gcd = 1 makes ⟨a, b⟩ = ℤ/n.
6. **Torus.** A connected closed surface with χ = 0 that is orientable (it is a quotient of the oriented triangular lattice by translations) is a torus.

**(⇒)** If two of the six residues coincide, or one is 0, a vertex has fewer than 6 neighbours, so the complex is not 6-valent. If gcd = g > 1, it is disconnected. ∎

## 3. The count [T2-count]: proved, then tested blind
**Step 1 — the torus pairs as linear conditions.** Distinctness of the six residues is the same as the six linear forms **2a, 2b, 2(a+b), a − b, 2a + b, a + 2b** all being nonzero mod n, together with primitivity gcd(a, b, n) = 1.

**Step 2 — remove the two forms with a fixed count.** Let N(n) count the ordered primitive pairs on which the first four forms are nonzero.
- The pairs failing only 2a + b = 0 are exactly b = −2a with a a unit: φ(n) of them.
- Those failing a + 2b = 0 are another φ(n).
- They never overlap, since that would need 3a ≡ 0 with a a unit.
- So for n ≥ 7 the ordered torus count is **T(n) = N(n) − 2φ(n)**.
- Pairs with a = b are excluded (a − b ≠ 0), so **f(n) = T(n)/2**. This proves the relation f = N/2 − φ found in L4161.

**Step 3 — N(n) by inclusion–exclusion over the four forms.** Each term is multiplicative by the Chinese remainder theorem.
- **Odd p:** a single form vanishes on φ(pᵏ) primitive vectors. Any two of the forms have a unit determinant, so they vanish together only at 0.
- **p = 2:** the local single-form counts are 2ᵉ, 2ᵉ, 2ᵉ and 2ᵉ⁻¹ for e ≥ 2. For e = 1 they are 3, 3, 3 and 1. Every pair term is 0 except when n = 4.

Putting this together, with J₂ the Jordan totient:

> **f(n) = ( J₂(n) − c(n)·φ(n) ) / 2 for n ≥ 7, with c = 6 (n odd), 12 (n ≡ 2 mod 4), 9 (4 | n).**
> For a prime p ≥ 7 this is (p−1)(p−5)/2.

**Examples [V]** (every value is computed by the formula script; 144 and 400 also match the blind harness output):

| n | 7 | 12 | 19 | 31 | 53 | 61 | 144 | 400 |
|---|---|---|---|---|---|---|---|---|
| f(n) | 6 | 30 | 126 | 390 | 1248 | 1680 | 6696 | 56880 |

## 4. L4165, blind on n = 126…400: **3 of 3**
**Disclosure (also in the pre-registration).** While timing the new C harness I ran n = 121–125 and saw their totals line. Those five values became development, and the blind range starts at 126.

| prediction | result | verdict |
|---|---|---|
| **K1** f(n) equals the closed form for every n in 126…400 (275 values) | **0 violations** | **PASS** |
| **K2** the six-residue criterion equals TORUS on every pair | **0 disagreements in 10,341,100 pairs** | **PASS** |
| **K3** χ ≠ 0 share in [0.0025, 0.0065] (model from n ≤ 120 forecast 0.00433) | **0.005262** | **PASS** |

- **The harness** (`dcf_tonnetz_L4165.c`) is an independent C re-implementation that builds every edge and every distinct triangle. Before the blind run it reproduced the L4157 and L4161 Python totals exactly.
- **The run:** 147 s for 10.3 million constructions.

## 5. How this pertains to the project work
| DCF thread | what changes |
|---|---|
| **§A2 star grids** | Unchanged as mathematics. The interpretive paragraph from Tonnetz v2 §3 still applies: H_n is a ball in the planar Tonnetz lattice, S_n a hexagram region, S_n = H_n + 6T_{n−1} (121 = 61 + 60). Cite Catanzaro for the torus side. |
| **The 11 × 11 grid** | Unchanged: the same 121 cells as the star S₅, and its centre 61 is that star's hexagonal core. It is not itself a Tonnetz region. |
| **The music/harmony thread** | Now has a fully characterised and **counted** object. Every n-TET tuning has exactly (J₂(n) − c·φ(n))/2 torus pairs: 30 for 12-TET, 126 for 19-TET, 390 for 31-TET, 1248 for 53-TET. This is mathematics about ℤ/n, so it says nothing about physics (lead T5 stands). |
| **Reciprocal and totient work** | The count is built from φ and the Jordan totient J₂, the same arithmetic that governs reciprocal periods (φ) and primitive vectors (J₂). That is a shared toolset, not a shared cause. |
| **Novelty ledger** | The criterion is downgraded to prior art (Catanzaro 2011; Altshuler 1973). For the closed-form count, no novelty is claimed by default; it stays that way unless [T2-OEIS] shows the count is absent. |
| **Record** | The three Tonnetz rounds: L4157 3/6, L4161 5/6, **L4165 3/3: 11 of 15**. The README record line still stops at L4137, and its reconciliation (L4141, L4145, L4149) is still open, so the line was not changed. |

## 6. Ready-to-use paragraph for the §A2 rewrite [T4]
> The centred hexagonal numbers H_n = 3n(n−1)+1 count the points within n−1 steps of a vertex of the triangular (Tonnetz) lattice, and the star numbers S_n = H_n + 6T_{n−1} count hexagram-shaped regions of it; the 11 × 11 grid has S₅ = 121 cells and centre H₅ = 61. Wrapped onto ℤ/n by two generators a, b, the lattice closes into a torus exactly when gcd(a, b, n) = 1 and the cyclic gaps of the triad are distinct with none equal to n/2 (Catanzaro 2011, Theorems 15 and 23). The number of such generator pairs with a ≤ b is (J₂(n) − c·φ(n))/2, with c = 6, 12, 9 for n odd, n ≡ 2 (mod 4) and 4 | n (this work, L4165).

## Summary
- **Prior art found.** The torus criterion that L4157/L4161 found and confirmed blind is a published theorem (Catanzaro 2011). It is now cited, its novelty claim is withdrawn, and the eight graded predictions stand as an independent confirmation.
- **What this round adds.** An exact, proved count of the tori, not given by Catanzaro (its novelty is unclear given Altshuler 1973, so none is claimed): f(n) = (J₂(n) − c·φ(n))/2, with c = 6, 12 or 9 by n's residue mod 4 (and (p−1)(p−5)/2 for primes). It was proved from the criterion, then passed a pre-registered blind test on n = 126…400: 10.3 million pairs, 0 errors.
- **Round score: 3 of 3.** The three Tonnetz rounds together score 11 of 15.

## Potential leads for future research
- **[T2-OEIS]** Check the sequence 6, 6, 18, 12, 30, 30, 48, 36, 72, 60, 96, 72, 126 (n = 7, 8, …) in OEIS by hand: the site blocks automated search. If absent, submit it with the closed form; this would be the second DCF OEIS entry after A399499.
- **[T2-chords] Count chord types, not generator pairs.** Catanzaro's object is the gap triple {n₁ < n₂ < n₃}. Find the closed form for the number of torus chord types for each N, and how it relates to f(n).
- **[T2-3D] Three-dimensional Tonnetze.** Jevtić and Živaljević (2020) prove torus triangulations for k-note chords. The analogous count of 3-torus Tonnetze for tetrachords is an open-looking counting problem.
- **[Phone Tonnetz] A phone menu item:** given n (and optionally a, b), report torus yes/no, f(n), and the degenerate type per Catanzaro. Pure Python.
- **[Record reconcile]** Settle L4141, L4145 and L4149, then update the README record line through L4165.
- **[T5 do not pursue]** Routes from the Tonnetz torus to physical constants stay closed.

## Sources
- Altshuler, A. (1973). Construction and enumeration of regular maps on the torus. *Discrete Mathematics* 4(3), 201–217. doi:10.1016/S0012-365X(73)80002-0. It constructs **and enumerates** the {3,6} maps up to isomorphism, which is why no novelty is claimed for the count.
- Catanzaro, M. J. (2011). Generalized Tonnetze. *Journal of Mathematics and Music* 5, 117–139. arXiv:1612.03519.
- Jevtić, F. D. and Živaljević, R. T. (2020). Generalized Tonnetz and discrete Abel–Jacobi map. arXiv:2002.09184.
- Yust, J. (2019). Generalized Tonnetze and Zeitnetz, and the topology of music concepts. *Journal of Mathematics and Music*, preprint.
