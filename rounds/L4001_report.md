# DCF L4001: triangular numbers with a given reciprocal period occur at the rate density predicts, so 2701 and 153 are ordinary (2 of 3)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 25 November 2026

**Files:**
- **Pre-registration:** `preregistrations/PREREGISTERED_L4001_period_triangular.txt` (frozen before computing; hashes in `LEDGER.md` and posted in the session before the run).
- **Script:** `rounds/dcf_pertri_L4001.py`. **Grader:** `rounds/dcf_grade_L4001.py`.
- **Outputs:** `L4001_tool_output.txt` (committed before grading; SHA-256 `4f4a94d2…`), `L4001_grade_output.txt`.
- **Lead:** H5 lead 12, [Period-24 test], from the L3985 note.

**Question.** L3985 found that exactly three numbers with reciprocal period 24 are triangular (2701, 37401, 862641), and that 153 is the smallest triangular number with period 16. Is that more than the density of triangular numbers predicts? Periods 25–40 had never been enumerated, so they make a fresh test.

**Method.**
- **Population, for each period n:** every d > 1 with ord_d(10) = n. All of them divide 10ⁿ − 1, so the list is complete; it was built from the cyclotomic factors Φ_k(10), with each prime proved prime.
- **Triangular test:** 8d + 1 is a perfect square.
- **Null, fixed in advance:** E_n = Σ (1/√(2d)) · Π r_p(d) over p ∈ {3, 5, 7, 11, 13}. Here r_p = 2 if p divides d, and (1 − 2/p)/(1 − 1/p) otherwise. This is the exact local correction: triangular numbers are divisible by an odd prime twice as often as integers are.

---

## Results
| # | prediction | result |
|---|---|---|
| G0 | gate: reproduce \|D₂₄\| = 1756, triangular {2701, 37401, 862641}; smallest period-16 triangular = 153 | **PASS** (round valid) |
| T1 | pooled n = 25–40: observed count inside the 95% Poisson interval of E | **PASS**: O = 8, E = 5.54, interval [1, 11] |
| T2 | no single period anomalous (Bonferroni floor 0.000625) | **PASS**: smallest P = 0.077 (n = 39) |
| T3 | periods 30, 36 and 40 each have a triangular member | **FAIL**: 6, 1 and **0** |

**2 of 3 passed.** The failure stands.

**Why T3 failed.** I predicted existence from the size of each set, without computing its expectation. The frozen null itself gives E₄₀ = 0.09 and E₃₆ = 0.22. Period 40 has 5,724 members, but nearly all are large, and large numbers are rarely triangular. The prediction was poorly founded, not unlucky.

**Independent check.** A brute-force scan of every triangular number T_k for k ≤ 20,000 (up to 2×10⁸) computed each one's own period. It gives exactly the same lists for periods 16, 24 and 25–40 as the divisor enumeration.

## The triangular numbers found (all exact; one period checked by long division and by mpmath)
| period | triangular | index | factorization | factor periods |
|---|---|---|---|---|
| 30 | 861 | T₄₁ | 3 · 7 · 41 | 1, 6, 5 |
| 30 | 1953 | T₆₂ | 3² · 7 · 31 | 1, 6, 15 |
| 30 | 41041 | T₂₈₆ | 7 · 11 · 13 · 41 | 6, 2, 6, 5 |
| 30 | 115921 | T₄₈₁ | 13 · 37 · 241 | 6, 3, 30 |
| 30 | 330891 | T₈₁₃ | 3 · 11 · 37 · 271 | 1, 2, 3, 5 |
| 30 | 16230753 | T₅₆₉₆ | 3³ · 7 · 11 · 37 · 211 | 1, 6, 2, 3, 30 |
| 36 | 2469753 | T₂₂₂₂ | 3² · 11 · 13 · 19 · 101 | 1, 2, 6, 18, 4 |
| 39 | 1431 | T₅₃ | 3³ · 53 | 3 (for 27), 13 |

**Descriptive only [D], noticed after looking:**
- **861 = T₄₁** is the smallest triangular number with period 30, and contains Euler's 41.
- **1431 = 27 · 53** joins 27 (period 3) with 53, the smallest prime of period 13 (H2 §A3).
- **2469753 = T₂₂₂₂.**

These are readings, not evidence.

**The period-24 class, measured against the same null:** O = 3, E = 1.06, P(X ≥ 3) = 0.091. That is not significant. The L3985 period-24 facts sit where density puts them.

## What this means
- **The pre-registered interpretation applies.** T1 and T2 pass, so triangular numbers with given periods are what density predicts.
- **2701 (period 24) and 153 (period 16) stay description [D]**, not evidence. The ratio O/E = 1.44 pooled is inside chance.
- **The null formula works,** so it can price any future "special number with period n" claim before it is made.

## Record
- **All pre-registered predictions:** 623 + 2 = **625 of 873 passed, plus 3 split.**
- **Biology audit:** unchanged at 290 of 397 (this is a maths round).

## Summary
- **A fresh, pre-registered test on periods 25–40 found 8 triangular numbers where density predicted 5.5,** well within chance. No period stood out.
- **The period-24 triangulars (2701 and its two partners) are ordinary** under the same formula (p = 0.09).
- **One failure:** period 40 has no triangular member. My existence prediction ignored my own null, which gave 0.09.

## Potential leads for future research
- **[Period-null tool]** Add the E_n formula as a phone menu item, "is this number special for its period?", so any reciprocal claim is priced before it is recorded.
- **[Periods 41–48]** The pre-registered replication range for any future split result; also tests the null on larger sets.
- **[Other figurate numbers]** The same test for star numbers S_n and centred hexagonal H_n (Gary's grid numbers): does 121 = S₅ or 61 = H₅ have any period affinity beyond density?
- **[Λ isotopes]** Still open (H2), and can borrow this Poisson-null design.
