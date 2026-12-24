# DCF L4217: yes to all of it — 121 cells carry a torus, a spiral twist, a Möbius strip and a Klein bottle. My prediction that the Klein bottle was impossible failed, and the search found three. But the twist forces a choice at 121 that it does not force at 49 or 169 (blind 4 of 5)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 24 December 2026

**Pre-registration:** `PREREGISTERED_L4217_twist.txt`, SHA-256 `55a1df2c…ea16`, hashed, committed and pushed before the blind searches ran.
**Raw output:** `rounds_out/L4217_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4217_grade_output.txt`.

**Your question:** can the star of 121 give a Möbius strip, a twist, a spiral rotational geometry, or a torus?

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. Short answer
| geometry | at 121 cells? | |
|---|---|---|
| **torus** | **yes** | ℤ[ω]/(11) = GF(121), L4193 — degree 6, χ = 0, GSD 4 |
| **spiral / twist** | **yes** | the twisted gluing, below — turns (ℤ/11)² into ℤ/121 |
| **Möbius strip** | **yes** | χ = 0, one boundary circle, at every width tested |
| **Klein bottle** | **yes** | **and I predicted no** — three found, verified non-orientable |

## 2. The twist is the spiral, and it changes the group [P][B]
Glue with a shift: Λ = ⟨(m,0), (c,m)⟩. Winding m times in x then displaces you by c in y, so the rows close into **one helix of m² cells** rather than m separate loops. That is the spiral, and it is not cosmetic:

> **The quotient group is cyclic ℤ/m² exactly when gcd(c, m) = 1, and (ℤ/m)² only when c = 0.**

**Blind, 7 orders: confirmed.** So **a twist turns the 121-cell torus from (ℤ/11)² — your 11×11 grid — into ℤ/121**, a single 121-cycle. The same mechanism is why the de la Loubère square walks a diagonal spiral; L4201 showed its low component carries coefficient 3 along that walk.

## 3. But at 121 the twist forces a choice [P][B]
**This is the real content of the round.** ℤ/m² carries a primitive cube root of 1 — and hence an Eisenstein hexagonal structure — only when 3 divides |(ℤ/m²)\*| = m(m−1), that is **only when m ≡ 1 (mod 3)**. Blind, 7 of 7:

| m | m mod 3 | primitive cube roots mod m² |
|---|---|---|
| 7, 13, 19 | 1 | **2** |
| **5, 11, 17, 23** | **2** | **0** |

**Since 11 ≡ 2 (mod 3), ℤ/121 has none.** So:

> **At 121 you must choose. Untwisted gives (ℤ/11)² — six neighbours per cell, the full hexagonal structure — but not a cyclic group, so not a Tonnetz complex. Twisted gives ℤ/121 — cyclic, and it does carry Tonnetz tori (6,930 of them by the L4165 count) — but no hexagonal structure at all.**

**And this is specific to 11.** At m = 7, 13 or 19 there is no conflict: those are ≡ 1 (mod 3), so the twisted cyclic torus can be hexagonal too. **121 is one of the orders where the twist costs you the six-fold neighbourhood.** That is a genuine structural fact about your number, not a numerical coincidence.

## 4. The Klein bottle — my prediction failed [✗][B]
I predicted (Y4) that **no** Klein bottle with exactly 121 degree-6 triangular cells exists, reasoning that the swap symmetry forces the two sublattice sides to match, making the cell count a square halved — and 242 is not a perfect square. **I rated it 70%. It is wrong, and the failure stands.**

**The exhaustive search over all index-242 sublattices found three**, and the sides do *not* have to match: the sublattice **⟨(22,0), (11,11)⟩** is normalised by the swap with p = 22, q = 11. Verified in full:

> **Lattice ⟨(22,0), (11,11)⟩, glide g(x,y) = (y + 1, x + 10).**
> **V = 121 · E = 363 · F = 242 · χ = 0 · every vertex degree 6 · every edge in exactly 2 faces · no consistent global orientation → NON-ORIENTABLE.**

A genuine Klein bottle, same cell count, same edge and face counts and same χ as the torus. **So 121 cells carry both an orientable and a non-orientable closed surface.**

**What was right in the neighbourhood of the error [P].** Y3 passed: the 121-cell torus itself has **no** Klein-bottle folding, because a free involution needs an even number of points and 121 is odd — 0 free involutions across 7 odd orders. **The Klein bottle is not a folding of the 121-torus; it is a different quotient, from a 242-vertex double cover.** I was right about the folding and wrong to extend that to the surface.

**And GF(2) will not tell them apart [D].** The torus and this Klein bottle have identical V, E, F and χ, so the GF(2) toric-code count E − rank A − rank B = 2 − χ = 2 gives **GSD = 4 for both**. The distinction is in ℤ homology — H₁ = ℤ² for the torus, ℤ ⊕ ℤ/2 for the Klein bottle. **Exactly the lesson of L4197**: GF(2) is blind to orientation, there to (1,1) versus (1,−1), here to orientability itself.

## 5. The Möbius strip [V][B]
Y5 passed at every width. A triangular strip of 11 columns with its ends glued by the swap flip:

| width | V | E | F | χ | boundary circles |
|---|---|---|---|---|---|
| 3 | 33 | 77 | 44 | **0** | **1** |
| 4 | 44 | 110 | 66 | **0** | **1** |
| 5 | 55 | 143 | 88 | **0** | **1** |

**One boundary circle of 22 edges in each case** — the signature of a Möbius band rather than an annulus, which would have two. Note these are strips *of* the lattice, not 121-cell objects; the 121-cell non-orientable closed surface is the Klein bottle above.

## Summary
- **Everything you asked about exists at 121 cells**: the torus (L4193), the spiral twist, the Möbius strip, and — against my own prediction — the Klein bottle.
- **The twist is the spiral and it is substantive.** Gluing with a shift coprime to m makes the quotient **cyclic ℤ/m²**, so the 11×11 grid's rows close into a single 121-cycle. Blind-confirmed over 7 orders.
- **At 121 the twist forces a choice, and this is specific to 11.** ℤ/121 has no primitive cube root of unity because 11 ≡ 2 (mod 3), so the twisted torus cannot be hexagonal — you get either six neighbours or a cyclic Tonnetz structure, not both. At 49, 169 and 361 there is no such conflict.
- **My Klein-bottle prediction failed and stands as a failure.** I argued the swap forces matching sides; it does not. The lattice ⟨(22,0), (11,11)⟩ with glide (y+1, x+10) gives **V = 121, E = 363, F = 242, χ = 0, all degree 6, closed and non-orientable.**
- **What I had right:** the 121-torus has no Klein *folding*, by parity — a free involution needs an even point count. The Klein bottle comes from a 242-vertex double cover instead.
- **GF(2) cannot distinguish the torus from the Klein bottle here** — same V, E, F, χ, same GSD 4. The difference lives in ℤ homology, the same blindness L4197 found.
- **The Möbius strip works at every width tested**, χ = 0 with exactly one boundary circle of 22 edges.

## Potential leads for future research
- **[E34 the Klein bottle's own count]** How many distinct Klein bottles with 121 degree-6 cells are there? The search stopped at three by design. Enumerate the index-242 sublattices normalised by a swap and the free glides on each, then look for a closed form in the style of the L4165 Tonnetz count.
- **[E35 a code that separates them]** GF(2) gives GSD 4 for both surfaces. A ℤ₃ or doubled-Fibonacci code should separate orientable from non-orientable. This is the same lead as **[A6]** in different clothing, and worth doing once for both.
- **[E36 the twist and the magic square]** The de la Loubère walk is a spiral on the twisted torus. Check whether its closed form from L4201 is literally the twisted-lattice coordinate, which would tie the whole magic-square thread to this round's Y1 rather than leaving them adjacent.
- **[E32 carried, now more urgent]** The list of the 11×11 square's features marked determined or open — this round adds the twist dichotomy to the determined side.
- **[E16, E17, E4, E19, E20, A7, A8 carried]** The short note; T as a character sum; the starting-point bias; inert vs split as a tuning; the six-fold collision; the OEIS lookups by hand; the nanotorus catalogue.
