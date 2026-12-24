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

## Summary
Four collisions are on the record with both origins named: the two 24s, the two 11s, f(11) = f(12) = 30, and the 121/61 count-versus-shape case. Three further numbers are recorded as determined rather than discovered, 671 chief among them.

## Potential leads for future research
- **[E14a]** Add an entry whenever a round produces a repeat. The test is whether both origins can be *derived*; a guess at one origin is not an entry.
- **[E14b]** Sweep the existing catalogue for repeats not yet classified either way, and mark each as collision, determined, or genuinely open.
