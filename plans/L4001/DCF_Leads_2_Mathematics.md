# DCF Leads, Part 2 of 3: mathematics (reciprocals, π, grids, Fibonacci and the reduction operators)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 3 December 2026

**Sources scanned:** `GARYS MASTER FORMULAS.txt`, `Garys Formulas and theorems.txt`, `My theories.txt`, the reciprocal and π notes, H2/H5/H7/H8, and rounds L3189–L3201, L3545, L3601, L3709 and L3985.

**Labels:**
- **[P]** proved;
- **[V]** verified by computation;
- **[D]** description only;
- **[Open]** unsolved.

**Standing rule.** Every numerical claim goes through the mpmath check before it enters a draft.

---

## 1. Leads that could become publishable mathematics
| # | lead | status | what to do |
|---|---|---|---|
| M1 | **Literature/OEIS check of the star-grid note** | [P] core | Search OEIS and zbMATH for the sides 1, 11, 109, 1079, 10681 and for the mod-24 divisor table. If novel, submit to the *Journal of Integer Sequences*. |
| M2 | **Λ digit-agreement law: literature check** | [P] core | λ_b(c) = (c − 1 + gcd(c − 1, b))/(bc) and the 2/(b + 1) maximum. Check normal-number literature (digit correlations of x and cx), then submit if novel. |
| M3 | **More OEIS entries** | [V] | A399499 is accepted. Candidates: least n whose period contains the k-digit string; smallest q with period Fₙ (53, 43, 103, 1321, 497867, 323, 467, 11311, …); triangular numbers with period-24 reciprocals (2701, 37401, 862641). |
| M4 | **L1204: composite even-index Midy** | [Open] | When do the cosets of 1 and −1 carry equal digit sums for composites of even index? 129 cases below 3000; 403 = 13·31 breaks the divisor conjecture. L3601 gave an exact rule for "Midy" composites; extend it to coset sums. |
| M5 | **L1252: Girstmair at index 3 and 4** | [Open] | For index 4, the coset differences are 0 for p ≡ 1 (mod 8) and nonzero for p ≡ 5 (mod 8). Identify them through generalised Bernoulli numbers B₁,χ for quartic characters. A real number-theory problem with a known toolset. |
| M6 | **Artin density watch (L1251)** | [Open] | Measured 0.37467 against A = 0.3739558 below 200,000. Extend to 10⁸ as a cheap computation; it is a figure for Chapter 1, not a proof. |
| M7 | **Mutual cofactor pairs (L1155/L1192)** | [P] partly | 10^{2ʲ} + 1 semiprime gives pairs (73, 137) and (17, 5882353). Check the Cunningham tables for j = 7; count the pairs in bases 2–20. |
| M8 | **Formal reduction map G** | [P] partly | G(n) = (sum of the first two digits) followed by the rest. Prove the fixed points and cycle structure. steps(n) = (digits − 1) + carries is verified below 200,000; prove it in general. Then pre-register predictions on unseen numbers (H8). |
| M9 | **Fibonacci-period minima (R5)** | [V] | They turn composite at 144, 610 and 987; F₁₇'s minimum is a 21-digit prime. Find the rule for composite minima (a Pell/Lehmer argument, as for 1/323). |
| M10 | **Period-24 and triangular numbers** | [V] | Pre-register a statement about triangular numbers with periods 30, 36 or 40 *before* computing (H5 lead 12). |
| M11 | **Λ on isotope mass numbers** | [P] tool | Λ families of the stable mass numbers 1–40 against a shuffled control (does chemistry group by family?). |
| M12 | **Pisano anti-periods (Gary's wheels)** | [P] | The wheel-of-60 and wheel-of-24 symmetries are theorems: F(n + 30) ≡ −F(n) (mod 10) and F(n + 12) ≡ −F(n) (mod 9). Generalise: for which m does the Pisano period have an anti-period, and what are the opposite-pair sums? It is a clean short note. |

## 2. π and other constants (details in the π compendium)
| # | lead | what to do |
|---|---|---|
| Π1 | **9697 in π** | **Found: first at position 34,132** (computed this round to 1,000,000 digits). This closes the overview's lead "extend the π search for 9697 beyond 12,000". It is a single position fact [V], with no significance claimed. |
| Π2 | **Pre-registered constant tests only** | No new π/φ position claim without its null first (stop rule). Use the percentile test from L3545 for any named-number list. |
| Π3 | **The 846 rule (L3545)** | You were to state the exact position rule for "every 19th/20th/21st digit to 1199 = 846"; then check it with mpmath. |
| Π4 | **The mod-28 congruence 9697 ≡ 401 ≡ 9** | Still uncertified (overview). Test it across all triangular-prime indices, pre-registered. |

## 3. Leads drawn from your own observations (to be made testable)
| # | your observation | status | how to make it a test |
|---|---|---|---|
| G1 | 5s every 5th Fibonacci term, 0 every 15th | [P] | A theorem: F₅ₖ ≡ 0 (mod 5), and mod 10 the zeros are at multiples of 15. Write it up with M12. |
| G2 | 1/298 has period 148 and digit sum 666; in a 4 × 37 grid every column sums to 18 | [V], forced | Forced by Midy's theorem: rows 1 and 3 (and rows 2 and 4) are 74 digits apart, so each pair sums to 9, and every column is 9 + 9 = 18. Record it as determined, not found. |
| G3 | T₇₃ = 2701 = 3·T₃₆ + T₃₇ (666·3 + 703); centroid label 1201 = prime(197) | [V] | All exact. Lead: which other triangular numbers have prime centroid labels? Pre-register a frequency before counting. |
| G4 | D(701, 702, 703) = 1995, 1998, 2001; Σ(298…6328) = 19,980,703 | [V] | D is affine, so these follow from D(n) = 3n − 108. Determined. |
| G5 | 1/153 split into two rows of 8 gives columns of 7 | [✗] | Columns are 7, 7, 7, 7, 7, 6, 17, 7 (sum 65, not 56). Retire, or restate the arrangement you meant. |
| G6 | "61 is the 19th prime" | [✗] | 61 is the 18th prime; the 19th is 67. |

## Summary
- **Five mathematics threads are close to publishable:** the star grids, the Λ law, more OEIS entries, the Pisano anti-period note (your wheels, now proved), and the Girstmair index-4 problem.
- **The π search for 9697 is done:** first at position 34,132.
- **Two of your observations fail exact checking** (1/153 columns; 61 as 19th prime). Three are exact but forced by known theorems.

## Potential leads for future research
- **[M1/M2]** Literature checks, then submission.
- **[M12] Pisano anti-periods:** a short note crediting your wheels of 60 and 24.
- **[M5] Girstmair at index 4.**
- **[M8] Formal G-reduction map.**
- **[M3] OEIS batch 2.**
