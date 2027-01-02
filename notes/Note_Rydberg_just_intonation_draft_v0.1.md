# Just-intonation transitions of the Rydberg formula are finite
### An S-unit proof, with a cautionary statistical example

**Gary NOMEREMORTAL Mason** · Digital Cosmos Framework · draft v0.1, 2 January 2027
*Target: The Fibonacci Quarterly, or the American Mathematical Monthly (Notes). Status: draft for outside reading; all numbers reproduced by `tools/dcf_sunit_hydrogen.py` and `tools/dcf_sunit_enum.py`.*

---

## Abstract

The hydrogen wavenumbers are ν = R(1/n₁² − 1/n₂²). Call a transition *S-limit* when ν/R is a ratio of S-smooth integers. For coprime n₁ < n₂ this holds exactly when n₁, n₂, n₂ − n₁ and n₂ + n₁ are all S-smooth.

Each such pair gives a coprime solution of the S-unit equation x + y = z. From the known complete solution lists (de Weger) we obtain:

- exactly **8** primitive transitions for S = {2, 3, 5} (just intonation), the largest being 1 → 9;
- exactly **24** for {2, 3, 5, 7}, the largest being 1 → 49;
- **54** for {2, …, 11} and **124** for {2, …, 13}.

For the Lyman series the statement reduces to Størmer's theorem on smooth superparticular ratios. Each Lyman line lies below the series limit by n²/(n² − 1):

- a perfect fourth for n = 2;
- the syntonic comma 81/80 for n = 9;
- the breedsma 2401/2400 for n = 49.

We also give the complete list of lines lying an S-limit interval below their own series limit, across all series: 16 for the 5-limit and 62 for the 7-limit.

Finally, we record a pitfall. Compared with a size-matched random control, just-intonation transitions look strongly *enriched*: 6.2-fold for n₂ in [121, 240]. Against a control that preserves common factors they are *depleted* (0.50-fold). Both predictions were confirmed on pre-registered, previously unexamined ranges.

## 1. Introduction

Musicians classify intervals by the primes in their frequency ratios:
- 3-limit (Pythagorean);
- 5-limit (just intonation);
- 7-limit (septimal).

The Rydberg formula makes every hydrogen line a rational multiple of R, so one can ask which lines are "just". Numerological writing often reports that hydrogen is rich in musical ratios. We show the question has a finite, exact answer, and that the apparent richness is an artefact of comparing with the wrong random model.

## 2. Setup

Let S be a finite set of primes and call a positive integer *S-smooth* if all its prime factors lie in S. For 1 ≤ n₁ < n₂,

ν/R = (n₂ − n₁)(n₂ + n₁) / (n₁n₂)².

If d = gcd(n₁, n₂), then ν/R scales by d⁻², so the property reduces to the *primitive* pair (n₁/d, n₂/d), provided d is S-smooth.

**Lemma 1.** For coprime n₁, n₂: ν/R is S-smooth (numerator and denominator) if and only if n₁, n₂, n₂ − n₁ and n₂ + n₁ are S-smooth.

*Proof.* The factors n₂ ± n₁ are coprime to n₁n₂, so there is no cancellation between the numerator and the denominator. ∎

**Corollary (lattice shape).** In the prime-exponent ("Tonnetz") coordinates of ν/R, every negative exponent is even.

## 3. The Lyman series and Størmer's theorem

For n₁ = 1, the series limit divided by the line is n²/(n² − 1) = n²/((n − 1)(n + 1)), a superparticular ratio (m + 1)/m.

**Theorem 1.** The S-limit Lyman lines are exactly the n with n²/(n² − 1) in the (finite) list of S-smooth superparticular ratios. For {2, 3, 5} these are n = 2, 3, 4, 5, 9. For {2, 3, 5, 7} they are n = 2, …, 9, 15, 49.

*Proof.* n, n − 1 and n + 1 are all smooth if and only if n² and n² − 1 are. The superparticular lists are complete by Størmer (1897) and Lehmer (1964): 10 ratios for {2, 3, 5}, with maximum 81/80, and 23 ratios for {2, 3, 5, 7}, with maximum 4375/4374. We reproduced both lists by enumeration to 10¹². ∎

| n | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 15 | 49 |
|---|---|---|---|---|---|---|---|---|---|---|
| limit : line | 4/3 | 9/8 | 16/15 | 25/24 | 36/35 | 49/48 | 64/63 | 81/80 | 225/224 | 2401/2400 |
| name | fourth | whole tone | diatonic semitone | chromatic semitone | septimal diesis | slendro diesis | septimal comma | syntonic comma | septimal kleisma | breedsma |

## 4. All primitive transitions

**Theorem 2.** The number of primitive S-limit hydrogen transitions is 8, 24, 54 and 124 for S = {2, 3, 5}, {2, 3, 5, 7}, {2, …, 11} and {2, …, 13}.

*Proof.*
1. Put x = n₁, y = n₂ − n₁, z = n₂. This gives a coprime S-unit solution of x + y = z.
2. de Weger (1989, Thm 6.3) determined all 545 coprime solutions with x ≤ y for S = {2, …, 13}. Restricting the primes gives 4, 17, 63, 190 and 545 solutions for the first 2, …, 6 primes (OEIS A362593).
3. Our enumeration reproduces each count exactly, so it lists every solution.
4. For each solution, test both assignments of (x, y) to (n₁, n₂ − n₁), and keep those with n₂ + n₁ smooth. ∎

**The 5-limit list:** (1,2), (1,3), (2,3), (1,4), (1,5), (3,5), (4,5), (1,9).

**The 7-limit list adds 16 pairs:** (3,4), (2,5), (1,6), (1,7), (2,7), (3,7), (5,7), (1,8), (7,8), (5,9), (7,9), (1,15), (9,16), (7,25), (24,25), (1,49).

**Largest upper levels:** 9, 49, 135 (from (121, 135)) and 351 (from (1, 351)).

## 5. Lines and their own series limit

For series n₁ = k, the limit divided by line n is n²/(n² − k²), which depends only on n/k. So every series repeats the Lyman ladder at n = km. Call a line with gcd(n, k) = 1 an *own* line of series k.

**Theorem 3.** Across all k ≥ 1, the own lines with an S-smooth limit interval, meaning n − k, n and n + k are all S-smooth, number exactly **16** for {2, 3, 5} and **62** for {2, 3, 5, 7}. Note that k itself need not be smooth. The largest is k = 4373, n = 4375.

*Proof.* If n and k have opposite parity, (n − k) + (n + k) = 2n is a coprime solution. If both are odd, (n − k)/2 + (n + k)/2 = n is one. Run both cases over the complete solution lists. A brute-force scan of n < 5000 confirms the result. ∎

Two examples: Balmer-α sits a just minor seventh (9/5) below the Balmer limit, and Paschen's line n = 5 sits an augmented fifth (25/16) below its limit.

## 6. A statistical pitfall, and two blind tests

Suppose one asks whether hydrogen is "enriched" in just intonation by comparing the observed share of all-smooth pairs with a random model. The answer depends entirely on the model.

| control (n₂ in [121, 240], 21,540 pairs; 66 all-smooth) | ratio observed / control |
|---|---|
| four independent uniform draws (naive) | large; 3.69 already at n₂ ≤ 30 |
| size-matched: each column shuffled independently | **6.22** |
| gcd-stratified: shuffled within gcd(n₁, n₂) classes | **0.50** (p < 0.0002) |

Both effects are arithmetic:

- **The excess comes from common factors.** When 2, 3 or 5 divides both n₁ and n₂, it also divides n₂ ± n₁. A column-wise shuffle breaks exactly this dependence. The excess grows with the range: 1.42, 2.09, 3.39, 6.22.
- **The deficit comes from finiteness.** Inside each gcd class, the reduced pair must be one of the 8 of Theorem 2.

The two-sign prediction was pre-registered, with files hashed before any computation on the test range:
- at the 5-limit on n₂ ∈ [121, 240], 4 of 4 predictions confirmed;
- at the 7-limit on the same range, 3 of 3 confirmed: size-matched ratio 3.40, stratified 0.58.

The pre-registrations, harnesses and outputs are public in the repository: rounds L4373, L4377 and L4381.

## 7. Discussion

The musical content of the Rydberg formula is a finite list, fixed by S-unit theory. Any "enrichment" statistic must respect shared-factor structure, or it will report a growing excess that is not there.

The same caution applies to any quantity built from sums and differences of the same integers. We have adopted it as a standing methods rule: gcd-stratified controls.

## References

1. C. Størmer, *Quelques théorèmes sur l'équation de Pell x² − Dy² = ±1 et leurs applications*, Skrifter Vid. Christiania I, no. 2 (1897).
2. D. H. Lehmer, On a problem of Størmer, *Illinois J. Math.* 8 (1964), 57–79.
3. B. M. M. de Weger, Solving exponential Diophantine equations using lattice basis reduction algorithms, *J. Number Theory* 26 (1987), 325–367.
4. B. M. M. de Weger, *Algorithms for Diophantine Equations*, CWI Tract 65, Amsterdam (1989).
5. OEIS Foundation, sequences A362593 and A303332, https://oeis.org.

## Appendix: reproducibility

| item | file |
|---|---|
| S-unit enumeration and Theorems 2–3 | `tools/dcf_sunit_hydrogen.py`, `tools/dcf_sunit_enum.py` |
| interval table and lattice figure | `notes/hydrogen_harmonic_catalogue_20270102.md`, `figures/hydrogen_harmonic_tonnetz_20270102.png` |
| pre-registered tests | `preregistrations/PREREGISTERED_L4373_*.txt`, `_L4377_*`, `_L4381_*`, with SHA-256 hashes in `preregistrations/LEDGER.md` |

---

## Summary
A first full draft of the short paper. It has three theorems: Lyman/Størmer, the primitive lists (8, 24, 54, 124), and own lines across all series (16, 62). A section on the shared-factor pitfall cites the three pre-registered blind rounds. Every number is reproduced in the repository.

## Potential leads for future research
- **[S1-paper v0.2]** Outside reading by a number theorist. Check the Størmer 1897 citation details against a library copy, and add the Tonnetz figure as Figure 1.
- **[S1-paper 11/13-limit own lines]** Theorem 3 at the 11- and 13-limits, for completeness of the tables.
- **[S1-paper venue]** Fibonacci Quarterly: short articles, number theory with recreational reach. Monthly Notes: a tighter word limit, so this would need cutting to about 4 pages.
