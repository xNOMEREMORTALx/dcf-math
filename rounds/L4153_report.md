# DCF L4153: the period-triangular result replicates in periods 41–48 (3 of 3)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 15 December 2026

**Files:**
- **Pre-registration:** `preregistrations/PREREGISTERED_L4153_period_triangular_41_48.txt` (SHA-256 `b9c6addc…`, frozen and pushed in commit `c9d7c05` before any count).
- **Harness:** `rounds/dcf_pertri_L4153.py` (L4001 logic, range 41–48, brute-force gate added). **Grader:** `rounds/dcf_grade_L4153.py`.
- **Outputs:** `rounds/L4153_tool_output.txt` (committed in `fc355ce` before grading), `rounds/L4153_grade_output.txt`.
- **Lead:** the replication L4001 promised ("named, not established until replicated in n = 41..48").

**Question.** For reciprocal periods never enumerated (n = 41–48), do triangular numbers occur among the numbers with that exact period at the rate the frozen density null predicts?

## Results
| # | prediction | result |
|---|---|---|
| G0 | gate: reproduce \|D₂₄\| = 1756, {2701, 37401, 862641}, smallest period-16 triangular 153 | **PASS** |
| G1 | gate: brute force over T_k, k ≤ 100,000 (T_k ≤ 5.0×10⁹) matches the divisor lists period by period | **PASS** |
| T1 | pooled O inside the 95% Poisson interval of E | **PASS**: O = 10, E = 5.948, interval [2, 11] |
| T2 | no single period anomalous (floor 0.00125) | **PASS**: smallest P = 0.0458 (n = 45) |
| T3 | number of periods with ≥ 1 triangular member inside the 95% Poisson-binomial interval | **PASS**: M = 4, expected 2.53, interval [1, 4] |

**3 of 3 passed.** T3 replaces L4001's failed existence rule: the expectation now comes from the null, as the L4001 lesson required.

## Numbers found (each re-checked afterwards by factorisation and the order of 10)
| period | triangular numbers (index) |
|---|---|
| 42 | 903 (T₄₂), 4851 (T₉₈), 8001 (T₁₂₆), 33411 (T₂₅₈); \|D₄₂\| = 48,807, E = 3.58 |
| 44 | 8378371 (T₄₀₉₃ = 23·89·4093); E = 0.29 |
| 45 | 3321 (T₈₁ = 3⁴·41); E = 0.047 |
| 48 | 11781 (T₁₅₃), 24531 (T₂₂₁), 5666661 (T₃₃₆₆), 95738203 (T₁₃₈₃₇); E = 1.46 |
| 41, 43, 46, 47 | none (E = 0.12, 0.065, 0.38, 0.0001) |

## What this means
- **The pre-registered interpretation applies.** T1 and T2 pass, so L4001 stands replicated: triangular numbers with a given period occur at about the density rate. 2701 (period 24) and 153 (period 16) stay description [D].
- **Descriptive, post hoc, not graded:**
  - Both ranges sit above the null. L4001 had O/E = 1.44 and L4153 has 1.68.
  - Pooled over n = 25–48: O = 18, E = 11.49, ratio 1.57, one-sided P(X ≥ 18) = 0.045. That is a reading after looking, not evidence.
  - A likely cause is the null itself: it corrects only for the primes 3, 5, 7, 11, 13, while most hits are products of many small primes with short periods (3, 7, 11, 13, 17, 37, 41). Extending the local correction is a development question, not a claim.
- **Nothing here changes any DCF claim.** The null formula still works as a price tag for "special number with period n".

## Record
- **Predictions added:** 3 passed of 3. Add this to the record line in the README. That line stops at L4137 (720 of 1,001, plus 3 split), and the L4141 grade file (8 of 12) and the L4145/L4149 rounds are not in it yet. Reconcile the record before editing it.

## Summary
- **L4153 replicated L4001 in periods 41–48: 3 of 3 pre-registered predictions passed,** both gates passed, and an independent brute force agrees with the divisor enumeration.
- **The observed counts are 1.4–1.7× the null in both ranges.** That is not significant in either, but it is consistent in sign, so it deserves a pre-registered look.
- **No claim was added or changed.**

## Potential leads for future research
- **[Null v2]** Extend the local-density correction beyond p = 13 (to p ≤ 100) and re-run n = 25–48 as development ("not graded").
- **[Period 49–56 replication]** Freeze the corrected null first, then predict O inside the interval; this is the test of the 1.57× excess.
- **[Period-null tool]** Package `weight()` and `exact_period_set()` as a phone menu item that prices any "special number with period n" claim.
- **[Record reconcile]** Bring the README record line up to date through L4153 (see above).
