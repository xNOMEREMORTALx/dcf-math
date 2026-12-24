# DCF L4201: the de la Loubère square has a closed form, and one rule decides every direction — a loop sum is offset-independent iff gcd(p+q, n) = 1 and gcd(p+2q, n) = 1. The breaking coefficient is literally 3 = 1 + 2, and the −n, 0, +n deviation is now proved (blind 4 of 4)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 24 December 2026

**Pre-registration:** `PREREGISTERED_L4201_siamese.txt`, SHA-256 `4b6bedde…2e37`, hashed, committed and pushed before any blind computation.
**Raw output:** `rounds_out/L4201_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4201_grade_output.txt`.

**Leads closed:** **[E21]** integer winding · **[E22]** the ramification signature. Both are now theorems.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. The closed form [P][B]
> **A(i, j) = n·((i + j + (n+1)/2) mod n) + ((i + 2j + 1) mod n) + 1**

Uniform in n, with no case distinctions. **Blind: exact for all 15 odd orders n = 17…45.** The square is two independent linear forms mod n, stacked in base n — a "high" digit (i + j) and a "low" digit (i + 2j).

## 2. One rule decides every direction [P][B] — this closes [E21]
Along a primitive direction (p, q), the high component's coefficient is **p + q** and the low component's is **p + 2q**. A component sweeps *all* n residues — contributing the offset-independent n(n−1)/2 — exactly when its coefficient is a unit mod n. Hence:

> **The loop sum in direction (p, q) is offset-independent if and only if gcd(p + q, n) = 1 and gcd(p + 2q, n) = 1.**

**Blind: 0 disagreements in 210 (order, direction) cases**, across 14 directions and 15 orders. And **R4: every offset-independent sum equals M = n(n²+1)/2 exactly — never some other constant.**

**This replaces the GF(2) homology frame that L4197 retired**, and it is strictly more informative, because it predicts directions nobody had looked at:

| n | constant directions found |
|---|---|
| **25** | (1,0), (0,1), (1,1), (2,1), **(1,−2)** |
| **35** | (1,0), (0,1), (1,1), (2,1), **(1,−2)** |
| **45** | (1,0), (0,1), **(1,3)** — and (1,1) **fails** |

**The three lattice directions were never the whole story.** At n = 25 and 35 the square is also constant along (2,1) and (1,−2); at n = 45, where (1,1) breaks, **(1,3) is constant instead**. The rule gets all of these right in advance.

**And the anti-diagonal's failure is now explained, not just observed:** for (1,−1) the high coefficient is **p + q = 0**, so the high component is *constant* along the loop rather than sweeping. It can never be offset-independent, for any n. That is why it gave n distinct values every single time.

## 3. The ramification signature, proved [P][B] — this closes [E22]
For the diagonal (1,1) the coefficients are **2 and 3**. Since n is odd, gcd(2, n) = 1 always; so **everything hinges on gcd(3, n)**:

> **The breaking coefficient is literally 3 = 1 + 2, the coefficient sum of the low component.**

When 3 | n, the low component is confined to the coset {r ≡ 2s+1 (mod 3)}, each residue hit three times. Summing the coset against the full sweep gives the deviation in closed form:

> **A loop sum at offset s minus M = n·(((2s + 1) mod 3) − 1) ∈ {−n, 0, +n}** ∎

**Blind: exact for all 5 orders divisible by 3 in the range (21, 27, 33, 39, 45), every offset, deviation set exactly {−n, 0, +n}.** L4197 observed these numbers; they are now derived.

**On the Eisenstein reading [D].** L4197 noted that 3 is the ramified prime of ℤ[ω], N(1 − ω) = 3. **The proof shows the 3 arrives from 1 + 2 — the coefficients of the de la Loubère construction — not from ℤ[ω].** The two 3's agree, but the derivation is now self-contained and owes nothing to the lattice. **I am demoting the ramification reading to a collision** unless someone shows the construction's 1 + 2 and the lattice's (1 − ω)² share a cause. The honest version: *the square's diagonal breaks at 3 because its low component has coefficient 3; the Eisenstein lattice also degenerates at 3; no link is established.*

## Summary
- **The de la Loubère square is A(i,j) = n·((i + j + (n+1)/2) mod n) + ((i + 2j + 1) mod n) + 1**, uniform in n, blind-exact for all 15 orders 17–45. It is two linear forms mod n stacked in base n.
- **One rule covers every direction: offset-independent iff gcd(p+q, n) = 1 and gcd(p+2q, n) = 1.** Blind: 0 disagreements in 210 cases, and every constant sum equals M exactly. **[E21] closed**, with a rule that is sharper than the retired homology frame.
- **The three lattice directions were not the whole set.** The square is also constant along (2,1) and (1,−2) at n = 25 and 35, and along (1,3) at n = 45 where (1,1) fails. The rule predicted all of it.
- **The −n, 0, +n deviation is now proved**, exactly n·(((2s+1) mod 3) − 1), blind-confirmed for every order divisible by 3 in range. **[E22] closed.**
- **The breaking 3 comes from 1 + 2 in the construction, not from ℤ[ω].** The ramification reading is demoted to a collision — the two 3's agree, but no shared cause is established.

## Potential leads for future research
- **[E24 count the constant directions]** The rule makes this countable: the number of primitive directions (p,q) mod n with gcd(p+q, n) = gcd(p+2q, n) = 1 should have a closed form in the style of the L4165 Tonnetz count (a Jordan-totient expression). Derive it and check against the blind table — the n = 45 case, where (1,1) dies and (1,3) lives, is the useful test.
- **[E25 other constructions]** The rule is specific to the coefficient pair (1,1 | 1,2). Other magic-square constructions give other coefficient pairs and therefore other constant-direction sets. Tabulate the standard constructions by their coefficient pairs — this turns "which squares are pandiagonal" into a gcd condition.
- **[E26 the 3's]** Settle whether the construction's 1 + 2 and ℤ[ω]'s (1 − ω)² have any shared cause. Expected answer: no, and then the collision register entry stands permanently.
- **[E16, E17, E4 carried]** The short note around the identity and divisor criterion; T as a character sum; the L4177 starting-point bias.
- **[A6, A7, A8 carried]** Even-n Tonnetz over-count; the OEIS lookups by hand; the nanotorus catalogue.
