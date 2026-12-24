# DCF L4221: the ℤ_p code separates the torus from the Klein bottle at every odd prime — GSD p² against p, with p = 2 the unique blind spot. But [A6] failed: the even-n Tonnetz over-count is not an orientability phenomenon, and the 63 "non-tori" are not surfaces at all (blind 3 of 4)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 24 December 2026

**Pre-registration:** `PREREGISTERED_L4221_zn.txt`, SHA-256 `432f46a3…c8b9`, hashed, committed and pushed before anything about the Klein bottle or the Tonnetz complexes was computed.
**Raw output:** `rounds_out/L4221_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4221_grade_output.txt`.

**Leads:** **[E35]** closed · **[A6]** **not** closed, and now known to be the wrong question.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. The blind spot is exactly p = 2, and nothing else [P][B]
GF(2) discards the signs of the boundary maps, which is where orientation lives. Computing dim H₁(X; 𝔽_p) from the **signed** integer boundary maps instead:

| prime p | 121-cell **torus** | 121-cell **Klein bottle** |
|---|---|---|
| **2** | **2** → GSD 4 | **2** → GSD 4 |
| 3 | 2 → **9** | **1** → **3** |
| 5 | 2 → **25** | **1** → **5** |
| 7, 11, 13 | 2 → p² | **1** → **p** |

**Z1, Z2, Z3 all pass, exactly as predicted.** The reason is the torsion: H₁(torus; ℤ) = ℤ² has none, while H₁(Klein; ℤ) = ℤ ⊕ ℤ/2 does. Tensoring with 𝔽_p keeps that ℤ/2 only at p = 2 and kills it at every odd prime.

> **The ℤ_p quantum double gives p² ground states on the torus and p on the Klein bottle, for every odd p. p = 2 is the unique prime that cannot tell them apart — and ℤ₂ is precisely the code L4197 and L4217 were using.**

**That closes [E35] and explains both earlier blindnesses with one mechanism.** L4197's failure to separate (1,1) from (1,−1), and L4217's failure to separate the two surfaces, were the same thing: **−1 ≡ +1 mod 2.** The smallest code that works is ℤ₃, at 9 against 3.

## 2. [A6] failed, and the failure is informative [✗][B]
I predicted (Z4) that the same 𝔽₃ test would separate the even-n Tonnetz complexes that have ℤ₂ GSD = 4 without being tori. **It does not. I rated it 65% and it is wrong.**

> **Of 447 complexes with 𝔽₂ dimension 2 across n = 20, 22, 24, the 384 tori and the 63 non-tori ALL give 𝔽₃ dimension 2.** Zero separation.

**I pre-registered this exact failure mode**, writing that the non-tori "may fail to be closed surfaces at all, in which case their dimensions could scatter for reasons that have nothing to do with orientability, and I would then be separating them for the wrong reason. If that happens I will say so rather than claim A6 closed."

**That is what happened.** Post-grading diagnosis of all 63:

| count | what is actually wrong with them |
|---|---|
| **36** | vertices of degree **4**, and edges lying in only **1** face |
| **12** | degree **5**, edges in 2 or 4 faces, **χ = 10** |
| **9** | degree **2**, **no faces at all** |
| **6** | degree **5**, edges in 2 or 4 faces, **χ = 12** |

**None of them is a closed surface.** They are not non-orientable surfaces — they are not surfaces. Their matching 𝔽₃ dimension is a coincidence of unrelated structure, not evidence of anything.

**So [A6] stays open, and its framing was wrong.** The even-n over-count is not about orientability, and no homology-based code will resolve it, because the objects being counted are not all surfaces. **The right question is a cell-complex question: why does the GSD formula E − rank A − rank B return 2 for complexes that fail the degree and face conditions?** That is a defect of using the formula outside its domain, not a property of the Tonnetz.

## Summary
- **[E35] closed.** The ℤ_p quantum double gives **p² on the torus and p on the Klein bottle at every odd prime**, and p = 2 alone cannot tell them apart. The mechanism is the ℤ/2 torsion in H₁(Klein; ℤ), which survives tensoring only at p = 2.
- **One mechanism explains both earlier blindnesses.** L4197 could not separate (1,1) from (1,−1); L4217 could not separate the torus from the Klein bottle. Both are **−1 ≡ +1 mod 2**. The smallest code that sees the difference is **ℤ₃: 9 against 3**.
- **[A6] failed and is now known to be the wrong question.** All 447 complexes — 384 tori and 63 non-tori — give 𝔽₃ dimension 2. No separation.
- **The 63 non-tori are not surfaces.** They have vertices of degree 2, 4 or 5, edges in 1 or 4 faces, and χ of 0, 10 or 12. **The over-count was never an orientability phenomenon**, and I pre-registered this as the failure mode I would have to own if it occurred.

## Potential leads for future research
- **[A6 reframed]** Drop the orientability approach. The real issue is that `E − rank A − rank B` is being applied to complexes that are not closed surfaces, where it has no topological meaning. **Re-pose A6 as: among complexes satisfying the full surface conditions, is the GSD-4 count exactly f(n)?** L4173 already found it matches for odd n and exceeds it for even n; the excess may vanish entirely once non-surfaces are excluded, which would close the lead by deletion rather than by a new code.
- **[E37 the ℤ₃ code on the magic square]** With ℤ₃ now known to be the smallest code that sees orientation, redo the L4197 question with it: do the row and column loops become distinguishable from the anti-diagonal under ℤ₃? The retraction in L4197 was specifically about GF(2), so this is worth one round.
- **[E34 carried]** How many distinct 121-cell Klein bottles are there — the L4217 search stopped at three by design.
- **[E32 carried]** The determined-or-open list for the 11×11 square's features.
- **[E36, E16, E17, E4, E19, E20, A7, A8 carried]** The twist and the magic square; the short note; T as a character sum; the starting-point bias; inert vs split as a tuning; the six-fold collision; OEIS lookups by hand; the nanotorus catalogue.
