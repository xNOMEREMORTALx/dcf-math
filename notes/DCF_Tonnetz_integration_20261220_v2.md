# The Hexagram, the Musical Scale, and the Torus — a Real Bridge into §A2
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 2026-12-20 (v2, integrated 2026-12-21)
**Status: DEVELOPMENT, NOT GRADED.** No pre-registration; nothing here enters the 720 / 1,001 record.

**Labels:**
- **[P]** proved;
- **[V]** verified by computation;
- **[D]** description only (true, but noticed after looking).

**v2 changes (21 Dec 2026).**
- Every number in v1 was re-verified independently (`tonnetz_check.py`, §5).
- Two statements were tightened (§3), and one new identity was added: star = hexagon + six triangles.
- Lead T3 was assessed (§6).
- The material is cross-referenced into H2 §A2, `FORMULAS_from_Gary_consolidated` §13 and `LEADS_consolidated` §7.

---

## 1. Gary's picture has a name: the Tonnetz

The object is the **Tonnetz** (Euler 1739, revived by Riemann, Lewin and Cohn as Neo-Riemannian theory).
- Under equal temperament and enharmonic equivalence it becomes doubly periodic and wraps onto a **torus**.
- The torus is tiled by equilateral triangles, with 6 edges at every vertex: a regular {3,6} tessellation.

**[V] Re-verified this round:**

| quantity | value |
|:--|:-:|
| vertices (pitch classes) | **12** |
| edges (P5, M3, m3) | **36** |
| faces (12 major + 12 minor triads) | **24** |
| every vertex has degree | **6** |
| every edge lies on exactly 2 faces | ✔ (closed surface) |
| **Euler characteristic V − E + F** | **0** ⟹ genus 1 ⟹ **torus** |

**The caught error stands as recorded.** The graph itself has **28** triangles. The extra 4 are the augmented triads, which close up but bound no face. Counting them gives χ = 4, which is wrong; dropping them gives F = 24 and χ = 0.

## 2. "A six-pointed star above another six-pointed star" — exact

**[V]** Inscribe a hexagram in the 12-note circle. Each of its two triangles is an **augmented triad**, and their union is a **whole-tone scale**:

| | triangles | union | steps |
|:--|:--|:--|:-:|
| **hexagram 1** | {C, E, G♯} + {D, F♯, A♯} | C D E F♯ G♯ A♯ | all whole tones |
| **hexagram 2** | {C♯, F, A} + {D♯, G, B} | C♯ D♯ F G A B | all whole tones |

The two hexagrams are disjoint and together cover all 12 pitch classes. The four triangles involved are exactly the four non-face triangles of §1.

**Correction kept from v1.** The stacking of the hexagrams supplies the 12 notes. The torus comes from the **double periodicity** once octaves and enharmonics are identified, not from the stacking itself.

## 3. The bridge into §A2 (star grids) — stated precisely

**[V] H_n = 3n(n−1) + 1 counts the lattice points within n − 1 steps of a point of the planar (unwrapped) Tonnetz.** Breadth-first count on the triangular lattice:

| radius r | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| points counted | 1 | 7 | 19 | 37 | **61** | 91 | 127 |
| H_{r+1} | 1 | 7 | 19 | 37 | 61 | 91 | 127 |

**Tightening 1 — plane, not torus.** On the 12-note torus there are only 12 distinct pitch classes, so "61 notes" would be wrong. The count is of **lattice positions** in the planar Tonnetz, which is the just-intonation lattice: a ball of radius r ≥ 2 already contains every pitch class, with repeats.

**[P] Two exact identities that tie the counts to §A2:**
- **S_n = 2H_n − 1 = 1 + 12·T_{n−1}:** a centre plus 12 copies of a triangular layer.
- **S_n = H_n + 6·T_{n−1} (new in v2):** a star is a hexagonal core plus six triangular points. For n = 5: **121 = 61 + 6·10**.

**Tightening 2 — the 11 × 11 grid.** v1 called the square 11 × 11 grid "a Tonnetz patch". A square array is not a patch of a triangular lattice. The exact statement is:
- **121 = S₅ is a square star number** (side 11). It is the second term of §A2's Pell family, with sides 1, 11, 109, 1079, …, at star indices n = 1, 5, 45, 441, 4361 [V].
- So Gary's grid has **the same number of cells as the hexagram-shaped Tonnetz patch S₅**.
- That patch's **hexagonal core is H₅ = 61, the grid's centre value**; the six star points add 6 × 10 = 60.
- The equality of cell counts is the §A2 square-star coincidence, which is real and classified by Pell. The square grid itself is not a Tonnetz region.

**[D]** H₇ = 127 meets the 127 / 496 / 31 thread. Description only: the sequence passes 127 regardless of harmony.

## 4. What this does and does not give DCF

**Does:**
- A named geometric meaning for §A2's figurate numbers: H_n is a ball in the Tonnetz lattice, and S_n is a hexagram-shaped region of it.
- A legitimate home for the harmony thread **inside** the mathematics rather than beside it.
- A correct account of the 12: ℤ/12 ≅ ℤ/3 × ℤ/4, the two cycles of thirds that make the two torus directions.

**Does not:**
- Add any new theorem. Everything in §§1–3 is classical or a direct enumeration.
- Reach physics. The torus is a fact about ℤ/12, i.e. 12-tone equal temperament, a human tuning convention. Any step to hydrogen, the fine-structure constant or biology is unsupported (lead T5).
- Rescue anything retired in A4005–A4007. §A2 stays prior art; this adds interpretation, not novelty.

## 5. Verification record

`tonnetz_check.py` (this round, exact integer computation) gives:
- **Graph:** V = 12, E = 36, every degree 6; 28 graph triangles, of which 24 are faces; χ = 0; every edge on exactly 2 faces.
- **Non-face triangles:** C–E–G♯, C♯–F–A, D–F♯–A♯, D♯–G–B.
- **Hexagram unions:** whole-tone (step set {2}) for both.
- **Ball sizes, r = 0…6:** 1, 7, 19, 37, 61, 91, 127, equal to H₁…H₇.
- **Identities:** S_n = 1 + 12T_{n−1} and S_n = H_n + 6T_{n−1}, true for n < 60.

## 6. Lead T3 assessed — the two 24s are a collision

- **The Tonnetz 24** is **2 × 12**: one major and one minor triad on each pitch class.
- **§A2's mod-24 table** comes from the Legendre symbols (−1/p), (2/p) and (3/p), which depend on p mod 8 and p mod 3. Hence the modulus 24 = 8 × 3.

The two come from different structures. **Record as a collision; never cite it as a link.** No computation is needed to settle this, since both origins are definitional.

---

## Summary

Gary's picture of two stacked six-pointed stars around the 12-note circle closing into a torus is the Tonnetz:
- **The torus:** a {3,6} triangulation with 12 vertices, 36 edges and 24 faces, so χ = 0. Re-verified independently this round, including the four augmented-triad triangles that close in the graph but bound no face.
- **The hexagrams:** each is a pair of augmented triads forming a whole-tone scale; the two are disjoint and cover all 12 notes.
- **The bridge into §A2:** the centred hexagonal numbers H_n count lattice points within n − 1 steps in the planar Tonnetz, and the star numbers are hexagram-shaped regions of it. A new exact identity is S_n = H_n + 6T_{n−1}: 121 = 61 + 60.

Two statements from v1 were tightened:
- the 61 are lattice positions, not notes on the 12-note torus;
- the 11 × 11 grid is not itself a Tonnetz region. It has the same 121 cells as the star S₅ because 121 is a square star number, and its centre 61 is that star's hexagonal core.

The two appearances of 24 come from different sources and are recorded as a collision. Nothing here is new mathematics or reaches physics.

## Potential leads for future research

- **[T1 Tonnetz-prime control]** If star or hex primes are to be tested for special placement in the Tonnetz, pre-register a size- and factorisation-matched control first. A4007 killed this shape of claim once already.
- **[T2 generalised Tonnetz]** For each n-TET with a chosen triad (generators a, b, a + b mod n), compute V − E + F to see which give a torus and which degenerate. This is the one item here that could yield a small new result; about half a day.
- **[T3 the 24s — closed]** Collision (§6).
- **[T4 §A2 write-up]** When §A2 is rewritten as a cited prior-art section, use §3 of this file as its interpretive paragraph.
- **[T5 do not pursue]** Any route from the Tonnetz torus to physical constants, spectroscopy or biology.
