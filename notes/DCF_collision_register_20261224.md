# DCF Collision Register
### Gary NOMEREMORTAL Mason · opened 24 December 2026 · lead [E14]

**Purpose.** A collision is when the same number arrives twice in the framework by **unrelated routes**. Collisions are not findings, and the risk is that one gets quoted later as evidence for the other. Each entry below names **both origins** so the independence is on the record.

**Rule for this file:** an entry is added only when both origins are *derived*, not guessed. If a shared cause is ever found, the entry moves out of this file and into `verified-results.md` as a result.

| number | origin A | origin B | independent? | round |
|---|---|---|---|---|
| **24** | the face count of the Tonnetz complex | the modulus in the Legendre / quadratic-residue argument | **yes** — one is a cell count, the other a modulus | Tonnetz note, 20 Dec 2026 |
| **11** | **b + 1** in base 10, which is why the alternating digit sum is a multiple of 11 | the side length of the 11×11 square from the square-star Pell equation 3(2n−1)² − 2m² = 1 | **yes** — one is an artefact of base 10 and reads 17 in base 16; the other has no base at all | L4185 |
| **30** | f(11) = 30 Tonnetz tori in 11-TET | f(12) = 30 Tonnetz tori in 12-TET | **yes** — two different paths through (J₂(n) − c(n)φ(n))/2 reaching the same value | L4185 |
| **121 = S₅ and 61 = H₅** | the 11×11 grid's cell count and centre value | the Tonnetz lattice hexagram and the lattice ball of radius 4 | **shared count, not shared shape** — a square array is not a patch of a triangular lattice | L4185 |
| **37** | S₃ = 6·3·2 + 1, the third star number | H₄ = 3·4·3 + 1, the fourth centred hexagonal number | **yes** — two different index positions in two different families, meeting because 2n(n−1) = m(m−1) has the solution (3,4) | L4193 |
| **six-fold symmetry** | the six equatorial lobes of hydrogen's real f orbital, m = ±3 | the six neighbours of each cell in the Eisenstein torus ℤ[ω]/(z) | **yes, pending** — one comes from SO(3) representations, the other from the units of ℤ[ω]; no shared cause found | L4193 |

## Evidence that the two 11s are independent [V, L4185]
The reciprocals of the grid's own numbers behave **oppositely** under the mod-11 law:

| | alternating sum A | status |
|---|---|---|
| 1/61, the centre value | **0** exactly | the law applies, and A = 0 is forced |
| 1/121, the cell count | **9** | **excluded** — gcd(121, 11) = 11 |
| 1/671, the magic constant | **1** | **excluded** — gcd(671, 11) = 11 |

If the base's 11 and the grid's 11 were the same 11, the grid numbers would be the law's best cases. They are the cases it throws out.

## Also determined, not found [P]
Not collisions, but in the same spirit — numbers that look like discoveries and are forced:
- **671 = 11 × 61** is the magic constant of any 11×11 Siamese square, since the constant is always n(n² + 1)/2 = n × centre. **Column sums of 671 carry no information beyond "11×11".**
- **S₅ = 2H₅ − 1**, so 61 = (121+1)/2 is forced once 121 is chosen.
- **S_n = H_n + 6T_(n−1)**, so 121 = 61 + 60 is an identity, not an observation.
- **671 is not a Loeschian number [V, L4193]** — no a² − ab + b² equals 671 — so the magic constant is not a hexagonal torus of any kind. A negative worth keeping on the record.
- **The row and column sums are NOT toric-code logical operators [✗, L4197]** — the reading suggested in L4193 is retired. Rows, columns and diagonals are genuine non-trivial cycles of the Eisenstein torus, but GF(2) homology identifies (1,1) with (1,−1) while the square separates them, so a ℤ₂ invariant cannot explain the property. It is about integer winding numbers.
- **SETTLED, L4205: the breaking 3 is the coefficient sum 1 + 2, not ℤ[ω] ramification.** L4197 noticed that the diagonal breaks when 3 | n and that 3 is the ramified prime of ℤ[ω]. L4201 and L4205 derived the break entirely from the de la Loubère coefficients — the diagonal's low-component coefficient is p + 2q = 3 — with no reference to the lattice. **The two 3's are a collision with no shared cause, and this entry is now settled rather than pending.**
- **The three-direction constancy is general, not special to 121 [P][B, L4197]** — every Siamese square of odd order coprime to 3 is constant-sum along (1,0), (0,1) and (1,1). **It fails exactly when 3 | m**, splitting into three classes with sums M − m, M, M + m — and 3 is the ramified prime of ℤ[ω], N(1 − ω) = 3. 121 is on the good side because 11 is coprime to 3.
- **121 is a torus, but not a Tonnetz torus [P, L4193]**: 11 ≡ 2 (mod 3) is inert in ℤ[ω], so ℤ[ω]/(11) = GF(121) has additive group (ℤ/11)², which is not cyclic. 61 ≡ 1 (mod 3) splits, so its quotient is cyclic and *is* a Tonnetz complex. **The two numbers are tori of different kinds, not two steps of one chain.**

## Summary
Four collisions are on the record with both origins named: the two 24s, the two 11s, f(11) = f(12) = 30, and the 121/61 count-versus-shape case. Three further numbers are recorded as determined rather than discovered, 671 chief among them.

## Potential leads for future research
- **[E14a]** Add an entry whenever a round produces a repeat. The test is whether both origins can be *derived*; a guess at one origin is not an entry.
- **[E14b]** Sweep the existing catalogue for repeats not yet classified either way, and mark each as collision, determined, or genuinely open.
