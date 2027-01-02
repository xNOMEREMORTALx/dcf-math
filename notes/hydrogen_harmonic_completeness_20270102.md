# Completeness proofs for the harmonic hydrogen transitions (lead L4373-S1, closed)
**Gary NOMEREMORTAL Mason** · Digital Cosmos Framework · 2 January 2027 · **theorems: exact arithmetic, not graded**

This note turns the exhaustive searches of L4373, L4381 and the catalogue note into proofs. The engine is one published theorem: the complete solution lists of the **S-unit equation x + y = z**.

## The published input

For a set S of primes, count the coprime positive solutions of x + y = z with x ≤ y and x, y, z S-smooth. The count is finite and known exactly:

| S | solutions | largest | source |
|---|---|---|---|
| {2, 3} | 4 | 1 + 8 = 9 | classical |
| {2, 3, 5} | **17** | 3 + 125 = 128 | de Weger 1987 / 1989 |
| {2, 3, 5, 7} | **63** | 1 + 4374 = 4375 | de Weger 1989, Thm 6.3 |

These counts are recorded in OEIS A362593 (0, 1, 4, 17, 63, 190, 545, …). OEIS A303332 confirms the 63 solutions and the largest, 4375.

**Reproduced here.** Enumerating all smooth numbers up to 10¹³ finds exactly 17 and 63 solutions, with the same largest ones. Because these counts equal the proven totals, the enumerated lists **are** the complete lists. Nothing below depends on a search bound.

## Theorem A: the primitive harmonic transitions

*Let n₁ < n₂ be coprime with n₁, n₂, n₂ − n₁ and n₂ + n₁ all S-smooth. Then for S = {2, 3, 5} there are exactly **8** such pairs, and for S = {2, 3, 5, 7} exactly **24**. They are the lists in L4373 and L4381.*

**Proof.**
1. Set x = n₁, y = n₂ − n₁, z = n₂.
2. Then x + y = z, all three are S-smooth, and gcd(x, y) = gcd(n₁, n₂) = 1.
3. So {x, y} is, in some order, one of the 17 (or 63) solutions.
4. For each listed solution, try both orders as (n₁, n₂ − n₁) and keep those where n₂ + n₁ is also smooth.
5. This leaves exactly 8 (or 24) pairs. ∎

## Theorem B: every series' own lines

Series k means the transitions ending on level n₁ = k. Line n (with gcd(n, k) = 1) sits n²/((n − k)(n + k)) below the series limit. That interval is S-smooth exactly when n − k, n and n + k are all smooth. **k itself need not be smooth.**

*Across all series k ≥ 1, the coprime lines (n, k) with n − k, n and n + k all S-smooth number exactly **16** for S = {2, 3, 5} and exactly **62** for S = {2, 3, 5, 7}.*

**Proof.**
1. Because gcd(n, k) = 1, the numbers n − k and n + k share no odd prime.
2. **Case (i), n and k of opposite parity.** Then n − k and n + k are coprime and (n − k) + (n + k) = 2n. This is a listed solution (x, y, z) with z = 2n, so n = z/2 and k = (y − x)/2.
3. **Case (ii), n and k both odd.** Then (n − k)/2 + (n + k)/2 = n, with coprime halves. This is a listed solution with z = n and k = y − x.
4. Running both cases over the 17 (or 63) solutions and keeping the pairs that qualify gives exactly 16 (or 62).
5. Independent check: a brute-force scan of every n < 5,000 and every k < n gives the same sets. ∎

**The 5-limit list (16):**

| k | n | limit : line |
|---|---|---|
| 1 | 2, 3, 4, 5, 9 | 4/3, 9/8, 16/15, 25/24, 81/80 |
| 2 | 3 | 9/5 |
| 3 | 5 | 25/16 |
| 4 | 5 | 25/9 |
| 7 | 8, 9, 25 | 64/15, 81/32, 625/576 |
| 11 | 16 | 256/135 |
| 23 | 25, 27 | 625/96, 729/200 |
| 61 | 64 | 4096/375 |
| 79 | 81 | 6561/320 |

**The 7-limit list (62)** is produced by `tools/dcf_sunit_hydrogen.py`. The largest series with an own line is **k = 4,373**: n = 4,375 sits 19140625/17496 below its limit, because 2, 4,375 and 8,748 are all 7-smooth.

**A caution on reading the list.** The values of k include seven FW primes: 17, 19, 23, 29, 47, 71, 79. That is not a framework signal. The list of k is *determined*: each k is a difference (y − x)/2 or y − x of two smooth numbers, fixed by the S-unit solutions. Differences of smooth numbers are often prime: 16 of the 22 primes below 80 appear. The non-FW ones among them include 11, 13, 31, 41 and 61. The absent ones include the FW primes 37, 59 and 73. Under audit clause 9 this is a determined quantity, not a finding.

## Consequences

1. **L4373-S1 is closed.** The 8 and 24 primitive lists are theorems, not search results.
2. **The two-sign account (L4377, L4381) now rests entirely on proven facts.** Every harmonic transition is a smooth multiple of a proven-finite primitive list.
3. **The catalogue's series tables are complete.** That includes series whose lower level is not smooth, such as k = 11, 13, 17 and 19.

## Summary

The complete solution lists of x + y = z for the primes {2, 3, 5} (17 solutions) and {2, 3, 5, 7} (63 solutions), published by de Weger and reproduced here exactly, prove two theorems. Hydrogen has exactly 8 primitive 5-limit and 24 primitive 7-limit transitions. Across every series, exactly 16 (5-limit) and 62 (7-limit) lines sit a smooth interval below their own series limit. The lead L4373-S1 is closed.

## Potential leads for future research

- **[S1-11 the 11-limit]** OEIS A362593 gives 190 solutions for {2, 3, 5, 7, 11}. The same two proofs give the 11-limit (undecimal) hydrogen lists. Enumerate them, and run the two-sign blind test once more if wanted.
- **[S1-paper short note]** "Just-intonation transitions of the Rydberg formula are finite: an S-unit proof". Theorems A and B, the Størmer connection for the Lyman series, and the L4377/L4381 two-sign tests as the statistical side. Suitable for the Fibonacci Quarterly or the American Mathematical Monthly (notes).
- **[E47b into the audit policy]** Still pending.

## Sources

- B. M. M. de Weger, *Algorithms for Diophantine Equations*, CWI Tract 65, Amsterdam (1989), Theorem 6.3.
- B. M. M. de Weger, "Solving exponential Diophantine equations using lattice basis reduction algorithms", *J. Number Theory* 26 (1987), 325–367.
- OEIS A362593 (number of coprime S-unit solutions for the first n primes); OEIS A303332 (7-smooth sums of two coprime 7-smooth numbers).
- C. Størmer (1897) and D. H. Lehmer (1964), for the Lyman superparticular case (see the catalogue note).
