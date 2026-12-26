# DCF L4253: the Lucas/Fibonacci genus split is **about φ, not about surfaces** — [E57] closes negatively. And [E58]: of the three OEIS hits, one diverges at term 7, so a six-term match proved nothing (blind 3 of 4)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 26 December 2026

**Pre-registration:** `PREREGISTERED_L4253_genus.txt`, SHA-256 `e09b64bc…c0e6`, hashed, committed and pushed before the harness ran.
**Raw output:** `rounds_out/L4253_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4253_grade_output.txt`.

**Leads closed:** **[E57]** negatively · **[E58]**.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[D]** description only · **[✗]** false.

---

## 1. [E57] The split is algebraic [P][B]
The A020876 entry showed **odd genus carries a Lucas number, even genus a Fibonacci number**, and the A7 note asked whether that parity has a topological reading. **I pre-registered that it does not, and gave the reason in advance:** the Verlinde dimension is (D²)^(g−1)·(1 + φ^(2−2g)) with **D² = 1 + φ² = √5·φ**, so the whole quantity collapses to **φ^k + φ^(−k)** with k = g − 1 — and that is L(k) for even k, √5·F(k) for odd k, a standard golden-ratio identity with no surface in it.

| | prediction | result | verdict |
|---|---|---|---|
| **M1** | dim(g) = L(g−1)·5^((g−1)/2) odd, F(g−1)·5^(g/2) even | **exact over 60 genera, 0 mismatches** | **PASS** |
| **M2** | the split follows from the φ identity alone, no TQFT input | **all 30 values agree** | **PASS** |
| **M3** | a different category shows no such structure — no Ising dim divisible by 5 | **15 of 60 are** | **FAIL** |
| **M4** | Ising dims are exactly 2·4^(g−1) + 2^(g−1) | **exact** | **PASS** |

**3 of 4.** M3 failed, and **the fault is my statistic, not the claim.**

## 2. Why M3 was the wrong test, and what the right one shows [✗][P]
I used *"divisible by 5"* as a proxy for *"has a growing power-of-5 factor and a Lucas/Fibonacci decomposition."* That is far too crude — 2^k mod 5 has period 4, so about a quarter of the Ising dimensions hit a multiple of 5 by accident, and 15 of 60 is exactly that.

**The real discriminator is whether the power of 5 grows with genus:**

| g | Fibonacci dim | v₅ | Ising dim | v₅ |
|---|---|---|---|---|
| 2 | 5 | **1** | 10 | 1 |
| 6 | 625 | **4** | 2,080 | 1 |
| 10 | 106,250 | **5** | 524,800 | 2 |
| 14 | 18,203,125 | **7** | 134,225,920 | 1 |

> **Fibonacci: v₅ = 0,1,1,2,2,4,3,4,4,5,5,6,6,7,7 — unbounded, growing like ⌊(g−1)/2⌋.**
> **Ising: 0,1,0,0,0,1,0,0,0,2,0,0,0,1,0 — sporadic, never above 2.**

**The Ising dimension factors as 2^(g−1)·(2^g + 1)**, so its occasional 5 is a divisor of 2^g + 1, not a golden-ratio power. **The structure is specific to φ.**

> **[E57] closes negatively: the Lucas/Fibonacci split is a property of the golden ratio, not of genus. It should not be read as topological content.** The orientable-double-cover guess the A7 note floated is withdrawn.

## 3. [E58] The third OEIS hit diverges at term 7 [V]
Of the three sequences matching **2, 5, 15, 50, 175, 625**:

- **A020876** — our sequence, derived in §1. The real match.
- **A093129** — the same values shifted by one (binomial transform of Fibonacci(2n−1)).
- **A228343** — *"ordered trees with bicolored single edges on the boundary."* Matches for exactly **six terms**, then **parts company: 2251 against our 2250, and 8142 against our 8125.**

> **A six-term agreement proved nothing.** Had the lookup stopped at 625, A228343 would have looked like a second structural match and could have launched a round on ordered trees. **It is off by one at the seventh term and by seventeen at the eighth.**

**That is worth keeping as a method note**, not just a fact: OEIS matches must be checked past the supplied terms before any interpretation is attached.

## Summary
- **[E57] closes negatively.** The genus dimensions reduce to **φ^k + φ^(−k)**, which is L(k) for even k and √5·F(k) for odd k. **The parity split is a golden-ratio identity, not a statement about surfaces.** The closed form is exact over 60 genera.
- **M3 failed on my own statistic.** "Divisible by 5" catches a quarter of the Ising dimensions by chance. **The correct discriminator — growth of the 5-adic valuation — separates them cleanly**: unbounded for Fibonacci, never above 2 for Ising, whose 5s are divisors of 2^g + 1.
- **Ising genus dimensions are exactly 2·4^(g−1) + 2^(g−1)** — 3, 10, 36, 136, 528, 2080 — with no golden-ratio content.
- **[E58]: the third OEIS hit, A228343, diverges at term 7** (2251 vs 2250). A six-term match is not a match.
- **This is the fourth round in a row decided by the quality of a test statistic** rather than by the data — after E44 (separability), E47 (size matching) and E49 (calibration against the null).

## Potential leads for future research
- **[E59 a statistic checklist]** Four consecutive rounds — L4237, L4241, L4245 and now L4253 — turned on whether the chosen statistic could detect what it was meant to. **The three standing rules (E44 separability guard, E47 size-matched control, E49 calibrate against the null) should be joined by a fourth: state in the pre-registration what the statistic would show under the alternative, not only under the null.** Had I written "under the alternative, Ising's v₅ would grow with g", I would have chosen v₅ growth instead of divisibility.
- **[E60 OEIS matches must outrun the supplied terms]** A228343 agreed for six terms and diverged at the seventh. **Any future OEIS identification must be checked at least four terms past what was searched** before interpretation.
- **[A7b carried]** The Tonnetz f(n) lookup: `https://oeis.org/search?q=6,6,18,12,30,30,48,36,72,60,96,72,126`
- **[L4141-successor, GC ceiling carried]** Threshold rather than penalty; where the GC boundary lies.
- **[E38, E39, E37, A6 reframed, E34, E32, E36, E16, E17, E4, E19, E20, E45, E40, A8 carried]** As listed in `LEADS_consolidated_20261224.md`.
