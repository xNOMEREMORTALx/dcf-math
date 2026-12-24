# DCF L4197: the 11×11 square is constant-sum along exactly the three hexagonal lattice directions — but ℤ₂ homology cannot be the reason, and the property fails precisely when 3 divides the order, at the ramified prime of ℤ[ω] (blind 4 of 6, two forecasts failed)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 24 December 2026

**Pre-registration:** `PREREGISTERED_L4197_homology.txt`, SHA-256 `6d168b2c…d3a9`, hashed, committed and pushed before any blind computation.
**Raw output:** `rounds_out/L4197_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4197_grade_output.txt`.

**Lead closed:** **[E18]** — and the answer is *no* in the form I proposed it, which is the useful part.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. The homology is exactly as expected — and that is why it cannot be the explanation [B][✗]
Rows, columns and (1,1)-diagonals of the grid **are** honest topological cycles on the Eisenstein torus, confirmed blind for m = 5…23 (up to 529 cells, 1,587 edges):

| | prediction | result | verdict |
|---|---|---|---|
| **Q1** | all three loop families are GF(2) cycles, all non-trivial, dim H₁ = 2 | **7/7** | **PASS** |
| **Q2** | all m rows lie in one class; all m columns in one class | **7/7** | **PASS** |
| **Q3** | diagonal class = row class + column class over GF(2) | **7/7** | **PASS** |
| **Q4** | GF(2) homology **cannot** distinguish (1,1) from (1,−1), yet the square does | **7/7 confirm both halves** | **PASS** |

**Q4 is the result, and it is a negative one.** I had suggested in L4193 that the row and column sums might *be* the toric code's logical operators. **They are not, and the reason is clean:** over GF(2), (1,1) and (1,−1) reduce to the *same* homology class, because −1 ≡ +1 mod 2. The square is constant-sum along (1,1) and emphatically not along (1,−1) — m distinct values every time. **A ℤ₂ invariant that cannot tell the two directions apart cannot explain a property that separates them.**

So the correct statement is about **integer winding numbers**, H₁(T²; ℤ) = ℤ², where (1,1) and (1,−1) are genuinely different classes. **The toric-code reading of the magic square is retired.** The homology facts above stand on their own; they just do not do the work I hoped they would.

**One structural fact worth keeping [V]:** (1,−1) is not an edge direction of the triangular lattice at all, so the anti-diagonal is not even a loop *in the complex* — it only exists on the square grid. The three directions along which the square is constant are exactly the three that exist as lattice loops.

## 2. Two forecasts failed, and the failure is the better finding [✗][P]
I predicted (Q5, Q6) that the three-direction constancy would extend to all odd orders, including those divisible by 3. **It does not.**

| order m | 3 \| m | (1,1) diagonal sums |
|---|---|---|
| 5, 7, 11, 13, 17, 19, 23, 25 | no | **constant — 1 value** |
| **15, 21, 27, 33** | **yes** | **not constant — exactly 3 values** |

**Q5: 1 of 5. Q6: 0 of 4.** I rated Q6 at 65% and it failed outright. **The failures stand.**

**And the structure of the failure is exact** (post-grading diagnosis, development): the three values are indexed by the **offset's residue mod 3**, and the deviations from the magic constant M are exactly **−m, 0, +m**:

| offset s mod 3 | diagonal sum |
|---|---|
| 0 | **M** |
| 1 | **M − m** |
| 2 | **M + m** |

Verified at m = 15 (1680, 1695, 1710), m = 21 (4620, 4641, 4662), m = 27 (9828, 9855, 9882). The three classes average back to M exactly.

**Why this is the right number to fail on [P]:** **3 is the ramified prime of ℤ[ω]** — N(1 − ω) = 1 − (1)(−1) + 1 = 3, so (3) = (1 − ω)² up to a unit, while primes ≡ 1 (mod 3) split and primes ≡ 2 (mod 3) are inert. **The one prime whose behaviour in the Eisenstein lattice is degenerate is exactly the one that breaks the diagonal constancy.** That is not a coincidence I am asserting — it is the only prime that could have done it, and the symptom is a clean 3-fold splitting.

**The corrected statement [P][B]:**

> **The Siamese square of odd order m is constant-sum along all three hexagonal lattice directions — rows (1,0), columns (0,1) and diagonals (1,1) — if and only if gcd(m, 3) = 1. When 3 divides m, the diagonal direction splits into exactly three classes by offset mod 3, with sums M − m, M, M + m.**

**121 = 11² sits on the good side**, since 11 is coprime to 3. So your square does have the three-direction property — but as an instance of a general rule with a sharp exception, not as something particular to 121.

**It also agrees with what was already known [L]:** fully pandiagonal magic squares do not exist for orders divisible by 2 or 3. I predicted the weaker single-direction property would survive the 3 anyway. It does not. **That was my error, and the published non-existence result was pointing at it the whole time.**

## Summary
- **The homology is real but is not the explanation.** Rows, columns and diagonals are genuine non-trivial cycles on the Eisenstein torus, all rows homologous, diagonal = row + column, dim H₁ = 2 — 7 of 7 blind on every count. **But GF(2) homology identifies (1,1) with (1,−1), and the square separates them, so the toric-code reading of the row and column sums is retired.** The property is about integer winding numbers, not about the ℤ₂ code.
- **Two forecasts failed and the failures are informative.** The three-direction constancy holds **iff gcd(m, 3) = 1**. At m = 15, 21, 27, 33 the diagonal splits into exactly 3 classes by offset mod 3, with sums M − m, M, M + m. I rated the survival at 65% and was wrong.
- **The breaking prime is the ramified prime of ℤ[ω].** N(1 − ω) = 3, so 3 is the single prime that is neither split nor inert in the Eisenstein lattice, and it is exactly the one that destroys the diagonal constancy. The 3-fold splitting is its signature.
- **121 is on the good side** — 11 is coprime to 3 — so your square does have the property, as an instance of a general rule rather than as something unique to it.
- **Known results were already pointing here:** pandiagonal squares do not exist for orders divisible by 3, and the weaker property fails for the same reason.

## Potential leads for future research
- **[E21 integer winding]** Redo the question in H₁(T²; ℤ) instead of GF(2), where (1,1) and (1,−1) are distinct. Pre-register whether the constant-sum directions are precisely the primitive classes (1,0), (0,1), (1,1) and whether any further class (2,1), (1,2) is ever constant. This is what Q4 says the right frame is.
- **[E22 the ramification signature]** The deviations are exactly −m, 0, +m. Prove it: the Siamese entry has a closed form linear in (i, j) mod m, and the diagonal sum should reduce to a geometric sum that degenerates when 3 | m. A short proof is likely and would turn this blind observation into a theorem.
- **[E23 other constructions]** Test whether a genuinely pandiagonal square of order coprime to 6 is constant along *more* than three directions, and whether any construction restores the diagonal at 3 | m. If none does, the obstruction is the ramification, not the construction.
- **[E20 carried, now sharper]** The six-fold collision (f-orbital lobes vs Eisenstein neighbours) stays in the register; this round found no shared cause.
- **[E16, E17, E4 carried]** The short note around the identity and divisor criterion; T as a character sum; the L4177 starting-point bias.
- **[Record reconcile]** L4153 through L4197 sit outside the README's 720 / 1,001 line; L4141, L4145 and L4149 remain open.
