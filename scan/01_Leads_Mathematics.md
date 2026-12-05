# DCF Scan 01: Leads, Mathematics (from a scan of all project docs)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 4 December 2026 (round L4001)

**Sources scanned:**
- the handoffs (H1–H8, the 10-10 and 10-17 series);
- the master formulas;
- Formulas and theorems;
- Verified Arithmetic;
- Paper v0.38;
- the Perplexity logs (10-6, 10-7, 10-26);
- the Grok log.

The leads below are ranked, and old L-numbers are kept so each traces back to its source.

**Labels:**
- **[novel]** not found in the sources checked;
- **[high] / [med] / [low]** priority;
- **[Now]** can run in this session.

---

| # | lead | origin | state | first step | priority |
|---|---|---|---|---|---|
| **M-1** | **Submit "class numbers from integer recurrences"** (Theorems H2, H2−, H2*, C3, L, L+, R, X) | Paper v0.38 | 6086 quadratic and 330 cubic fields, 0 mismatches vs PARI | literature check (Girstmair; Washington ch. 8; saturation); split it off as a standalone v2.0; get an outside reader | **[high, novel framing]** |
| M-2 | **A second-order reader of χ₈** | L2032 | none found among small coefficients; a third-order one exists (P8′) | prove non-existence via the 2-adic strand structure, or widen the search | [med, novel] |
| M-3 | **C3 without GRH**: the claim that the Cusick cap makes the root search exhaustive | L2036 | stated, not re-checked | write the bound argument out fully; test at q = 4219 (h = 28) | [high] |
| M-4 | **Conjecture D in general** (AC ≥ 0 for universally balanced n) | L1873 | proved for +1 parts < 10⁶ and for prime powers | prove R(M, y) ≥ 0 for admissible M (Prop 25) | [high] |
| M-5 | **Theorem 21‴: +1 parts < 10⁷** | L1917 | needs a faster screen | port the integer margin screen 4ΣE² − P·Λ to C | [med] |
| M-6 | **Girstmair to index 3 and 4** | L1252 | index 4: differences divisible by 9, zero for p ≡ 1 mod 8 | quartic characters, B₁,χ (Theorem M′ already gives the tool) | [med] |
| M-7 | **Composites of even index**: when are the cosets of 1 and −1 equal? | L1204 | 129 cases below 3000; 403 breaks the divisor guess | apply Prop 19 (the character criterion) directly | [med] |
| M-8 | **Third mutual cofactor pair**: is 10¹²⁸ + 1 a semiprime? | L1155 | through j = 6 only (73, 137) and (17, 5882353) | look up the Cunningham tables (Gary) | [low] |
| M-9 | **Mutual pairs in bases 2–20** | L1192 | base 16 gives four (Fermat semiprimes) | one script | [low, Now] |
| M-10 | **Triangular numbers by period, pre-registered** | H5 #12, L3985 | period 24 has exactly 2701, 37401, 862641 | freeze predictions for periods 30, 36, 40 in a fresh range, then compute | [med, Now] |
| M-11 | **The G-reduction map in other bases** | H8, Scan 06 | n ≡ 23 (mod 90) proved | classify "passes through r" for every r, base b | [med, novel] |
| M-12 | **D-orbits at 3 and 4 digits** | L1239 | fixed points 54 (×3) and 369 (×4) | does any anchor lie on an orbit? | [low] |
| M-13 | **The minus family with degenerate seeds** | L2025 | 60 balanced-but-not-u.d. orbits; only a = 2 explained | mirror Theorems T, T′, Q | [med] |
| M-14 | **Prove BG− at 2 and 3** | L2026 | verified only | expand M^n mod 9 directly | [med] |
| M-15 | **1/409 spectral outlier** (z = −3.70) | L1047 | one of 12 | retest against all Midy primes with L in [180, 230] | [low, Now] |
| M-16 | **Artin density** (0.37467 measured vs 0.3739558) | L1251 | open since 1927 | expository chapter only | [low] |
| M-17 | **OEIS submissions** | L926, F-3 | a(k) computed | absence check by Gary (OEIS blocks this sandbox) | [med] |
| M-18 | **Cleanup of the Decimal-periods paper** (Summary still says v0.14; its Leads are stale) | Paper v0.38 | stale end matter | refresh the summary and leads to v0.38 | [low, Now] |
| M-19 | **Second-order χ₈ / cubic-field phone demos** | toolkit | the H2* demo exists | add C3 to option 22 | [low] |

**Closed leads (do not reopen without a new idea):**
- π self-reference loops;
- metallic-mean anchor hits (they come from the a₃ = n² + 1 formula);
- reciprocal spectra containing φ;
- braiding from reciprocals (the symmetry group is abelian);
- position → angle rules;
- "401 position divisible by 3";
- the 23-family string enrichment (153 and 1231 did not replicate).

## Summary
- The strongest mathematics lead by far is **M-1**: packaging the class-number-from-recurrences results (quadratic, every sign; cyclic cubic) as a standalone paper with a literature check.
- Next come M-3 (GRH-free C3), M-4 (Conjecture D) and the pre-registered period test M-10.

## Potential leads for future research
M-1 to M-19 above. Start with **M-1, M-3 and M-10**.
