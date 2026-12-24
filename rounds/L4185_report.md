# DCF L4185: one congruence contains them all — Midy, Martin, casting out nines and both alternating laws are a single line (blind 3 of 3); the same modular exponentiation drives BBP digit extraction in π; and the two 11s are a collision
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 23 December 2026

**Pre-registration:** `PREREGISTERED_L4185_master_law.txt`, SHA-256 `22338ece…6cb2`, hashed, committed and pushed before the blind range was computed.
**Raw output:** `rounds_out/L4185_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4185_grade_output.txt`.

**Your three questions:** (1) does the block-sum theorem relate to the π position formulas, and are there similar mechanisms? (2) what is the significance of 11? (3) how do 121, 61 and the 671 column sums tie to the Tonnetz?

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. The master law [P][B]: everything is one congruence
Write the period's **digit polynomial**

> **D(x) = Σᵢ dᵢ x^(L−i)**, so that **D(b) = R**, the repetend integer.

For any modulus m coprime to b, b ≡ x (mod m) with x = b mod m, hence **D(b) ≡ D(x) (mod m)**. So:

> **If ord_m(b) divides L and gcd(n, m) = 1, then m divides D(b mod m).** ∎

**Every law in the thread is one evaluation point of this single polynomial:**

| evaluate at | modulus | what it is | where it came from |
|---|---|---|---|
| **x = 1** | b − 1 | the digit sum | casting out nines |
| **x = −1** | b + 1 | the alternating digit sum | **L4177** |
| **x = 1 on a-blocks** | bᵃ − 1 | the block sum | Midy 1836, Martin 2007 |
| **x = −1 on a-blocks** | bᵃ + 1 | the alternating block sum | **L4181** |
| **x = b** | — | R itself | the definition |
| **x = any root of unity** | — | the DFT of the period | the spectral Midy theorem, L1046/L1054 |
| **x = 3 (b = 10)** | 7 | weighted sum mod 7 | the classical 1001 trick |
| **x = −3 (b = 10)** | 13 | weighted sum mod 13 | same |

**There is no family of separate theorems — there is one theorem and a choice of x.** The digit sum is x = 1, the alternating digit sum is x = −1, and the Fourier transform of L1054 is x on the unit circle. The three "mechanisms" the project has been collecting are one mechanism seen from three angles.

**Blind test, n = 601…6000, 20 moduli:**

| | prediction | result | verdict |
|---|---|---|---|
| **H1** | ord_m(10) \| L and gcd(n,m) = 1 ⇒ m divides the weighted sum | **0 violations in 8,875 cases** | **PASS** |
| **H2** | the master law agrees with the L4181 block law at a = 1, 2, 3, 4 | **0 disagreements in 3,227 checks** | **PASS** |
| **H3** | when gcd(n,m) > 1 the sum vanishes only by chance, share in [0.005, 0.12] | **0.0559** over 1,431 cases | **PASS** |

**3 of 3.** Note that H1 is stated in one direction only — gcd = 1 **forces** divisibility, and divisibility can also happen by accident. That is the lesson of the L4181 G6 failure, applied.

## 2. π: the same mechanism, and the hard limit [V][L]
**Yes, the π position formulas run on the same machinery.** The Bailey–Borwein–Plouffe formula

> π = Σ_k 16^(−k) [ 4/(8k+1) − 2/(8k+4) − 1/(8k+5) − 1/(8k+6) ]

extracts the n-th **hexadecimal** digit of π without computing the earlier ones. **How it works is exactly modular exponentiation:** the head of each sum needs 16^(n−1−k) **mod** (8k+j), the same operation that defines a reciprocal's period, since the period of 1/q in base b is ord_q(b) and the digits are driven by b^k mod q.

**Verified this round [V]:** my BBP implementation reproduces mpmath's hexadecimal digits of π exactly, 243f6a8885a308d31319 for positions 1–20.

**So the pair is:**
- **digit extraction** = modular exponentiation — **easy** (BBP, and the b^k mod q that generates any period);
- **finding where a string sits** = discrete logarithm — **hard** (the Stern–Brocot first-occurrence theorem, where the position of s in 1/n is log_b of the witness remainder).

**That is the honest answer to "are there similar mechanisms": they are the same mechanism, run forwards and backwards.** It also explains, structurally, why the catalogue can say exactly *what* a reciprocal contains and never *where* — forwards is cheap, backwards is a discrete log.

**Three hard limits, stated plainly [✗]:**
1. **π is irrational**, so it has no period, no repetend integer and no Midy structure. **The master law does not apply to π at all.** It applies to 1/n, not to constants.
2. **No base-10 BBP formula for π is known.** BBP works in base 16 and base 2. So there is no known way to jump to "position 1197" or any decimal position by this route.
3. **BBP gives a digit at a position, not a position for a digit string.** It cannot answer "where does 401 first appear".

## 3. The significance of 11 [P]
**11 is b + 1.** That is the whole of it: in base 10 the alternating digit sum is governed by 11 because 10 ≡ −1 (mod 11). In base 16 the same law is governed by **17**; in base 2 by **3**; in base 12 by **13**. The role is structural, and the number 11 is base-10's accident.

**What is genuinely forced by 11 in base 10 [P]:** the alternating sum of a Midy period with L ≡ 2 (mod 4) is odd, hence nonzero, hence **at least 11** in size. That is why your 1/7 gives ±11 and not 0 (L4177, G3 in L4181).

## 4. 121, 61 and the 671 column sums [P][V]
### The three numbers are one identity
- **121 = 11² = S₅**, the fifth star number.
- **61 = H₅**, the fifth centred hexagonal number, and **S₅ = 2H₅ − 1**, so 61 = (121 + 1)/2 is the centre cell.
- **671 = 11 × 61** is the magic constant, and it is **forced**: for any odd n the Siamese square's constant is n(n² + 1)/2 = n × (centre value). **Column sums of 671 are determined, not found** — they carry no information beyond "11 × 11 Siamese square".
- **122 = 121 + 1** is the mirror-pair sum, the same n² + 1.
- **S₅ = H₅ + 6·T₄ [P, L4165]: 121 = 61 + 60** — a hexagonal core of 61 plus six triangular points of 10.

### How they meet the Tonnetz [P]
From the Tonnetz rounds: **H_n counts the lattice points within n − 1 steps of a vertex of the triangular (Tonnetz) lattice**, and S_n counts a hexagram-shaped region of it. So:

> **61 is the Tonnetz ball of radius 4, and 121 is the hexagram around it. Your grid has the same cell count as that hexagram, and its centre value is that ball.**

**But the grid is not a Tonnetz region [P].** A square 11 × 11 array is not a patch of a triangular lattice. The equality 121 = S₅ is the square-star coincidence classified by the Pell equation (sides 1, 11, 109, 1079, 10681), which is real mathematics and already in §A2. **The link is an equality of counts, not a shared shape**, exactly as the 20 December note tightened it.

### The two 11s are a collision [D]
**They have different origins, and nothing connects them:**
- the alternating-sum **11 is b + 1 = 10 + 1**, an artefact of writing numbers in base 10;
- the grid **11 is a side length from the Pell equation** 3(2n−1)² − 2m² = 1, which has nothing to do with any base.

**Record as a collision, like the two 24s of the Tonnetz note. Do not cite one as evidence for the other.**

### What the reciprocals of the grid numbers actually do [V]
Checked exactly this round, and the pattern is the opposite of a link:

| | period | digit sum | alternating sum A | status under the mod-11 law |
|---|---|---|---|---|
| **1/61** | 60 | 270 | **0** | law applies; A = 0 forced, since 61 is Midy with L ≡ 0 (mod 4) |
| **1/121** | 22 | 99 | **9** | **excluded**: gcd(121, 11) = 11 |
| **1/671** | 60 | 261 | **1** | **excluded**: gcd(671, 11) = 11 |
| 1/122 | 60 | 270 | 0 | law applies; A = 0 |
| 1/1331 | 242 | 1089 | 9 | excluded |

**The centre value 61 obeys the law perfectly and gives exactly 0. The cell count 121 and the magic constant 671 are precisely the cases the law throws out,** because 11 divides them. If the two 11s were the same 11, this is the last thing you would expect.

### Tonnetz torus counts, for the record [V]
f(11) = **30**, f(12) = **30**, f(19) = 126, f(22) = 120, f(61) = 1,680, f(121) = 6,930, f(122) = 5,220.

**11-TET and 12-TET have the same number of Tonnetz tori, 30.** Two different routes through (J₂(n) − c(n)φ(n))/2 reaching the same value — **a collision, not a link**, and worth naming before it gets quoted as one.

## Summary
- **One congruence contains the whole thread.** Writing the period as a polynomial D(x) and evaluating it at x ≡ b (mod m) gives every law at once: the digit sum at x = 1, the alternating sum at x = −1, Midy–Martin blocks at bᵃ − 1, L4181's alternating blocks at bᵃ + 1, and the Fourier theorem at roots of unity. Blind: 0 violations in 8,875 cases, 0 disagreements with L4181 in 3,227 checks, and the converse fails at chance rate (5.6%).
- **π runs on the same machinery, in the opposite direction.** BBP extracts a digit by modular exponentiation — the same b^k mod q that makes a period — and I verified it reproduces π's hex digits exactly. Finding *where* a string sits is the inverse, a discrete logarithm, which is why the catalogue can predict a reciprocal's contents but never its positions. **But π is irrational, so the master law does not apply to it, and no base-10 BBP formula for π is known.**
- **11 is b + 1 and nothing more.** In base 16 the same law reads 17. What 11 forces in base 10 is that a Midy period with L ≡ 2 (mod 4) has an odd alternating sum, so it cannot vanish and must be at least 11 — your 1/7.
- **121, 61, 671 are one identity:** 121 = S₅, 61 = H₅ = (121+1)/2, 671 = 11 × 61 = n × centre, forced for every odd Siamese square. In Tonnetz terms 61 is the lattice ball of radius 4 and 121 the hexagram around it, but the square grid is not a Tonnetz region — the two share a count, not a shape.
- **The two 11s are a collision.** The reciprocals prove it: 1/61 obeys the mod-11 law exactly (A = 0), while 1/121 and 1/671 are the cases the law excludes.

## Potential leads for future research
- **[E11 the master-law note]** This is now the natural paper: "one congruence for the digits of 1/n", with Midy, Martin and casting out nines as corollaries. Literature check first (Lewittes 2007, Gupta–Sury 2005) — the one-line proof suggests it is known in some form, and the value would be the unification, not novelty.
- **[E12 the forwards/backwards pairing]** Write the easy/hard pairing up properly: digit extraction is modular exponentiation, position-finding is discrete log. It is the honest frame for everything the catalogue cannot do, and it belongs in the decimal-periods manuscript's conclusion.
- **[E13 base-16 check]** Run the master law in base 16, where b + 1 = 17 and 16⁴ + 1 brings in new factor families. Cheap, and it would make the laws visibly base-general.
- **[E14 collision register]** Start one page listing the project's confirmed collisions, each with both origins: the two 24s (Tonnetz faces vs Legendre mod-24), the two 11s (b+1 vs Pell side), f(11) = f(12) = 30. It stops them being re-quoted as links.
- **[E8, E4 carried]** When does the alternating block sum vanish; the starting-point bias.
- **[Record reconcile]** L4153 through L4185 are outside the README's 720 / 1,001 line, with L4141, L4145 and L4149 open.

## Sources
- Bailey, D. H., Borwein, P. B. and Plouffe, S. (1997). On the rapid computation of various polylogarithmic constants. *Mathematics of Computation* 66, 903–913.
- Martin, G. (2007), Lewittes, J. (2007), Gupta, A. and Sury, B. (2005): generalisations of Midy's theorem.
- Catanzaro, M. J. (2011). Generalized Tonnetze. *J. Math. Music* 5, 117–139.
