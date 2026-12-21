# DCF L4157: null v2 for period-triangular counts: 3 of 4 passed, and the discriminating prediction failed
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 21 December 2026

**Files:**
- **Pre-registration:** `preregistrations/PREREGISTERED_L4157_period_triangular_null_v2.txt` (SHA-256 `40b60028…`).
- **Harness and grader:** `rounds/dcf_pertri_L4157.py` (`a1971564…`) and `rounds/dcf_grade_L4157.py` (`80a5e56f…`).
- **Commits:** frozen in `3e91bd6` before anything for n = 49–56 was enumerated; raw output committed in `c492f2a` before grading.
- **Lead:** [Null v2] and [Period 49–56 replication] from L4153.

**Question.** The L4001 and L4153 counts ran about 1.5× above the null v1. Null v2 gives every prime divisor of d its factor 2, not just 3–13. Does v2 fit blind periods 49–56 better than v1?

## Results
| # | prediction | result |
|---|---|---|
| G0 | gate: n = 24 and n = 16 reproduced; v1 E(41–48) = 5.948; v2 E(25–48) = 16.48 | **PASS** (5.9481, 16.4801) |
| G1 | gate: brute force over T_k, k ≤ 100,000, matches the divisor lists | **PASS** |
| P1 | pooled O inside the 95% Poisson interval of E2 | **PASS**: O = 1, E2 = 1.497, interval [0, 4] |
| P2 | no period anomalous under v2 | **PASS**: smallest P = 0.40 (n = 54) |
| P3 | v2 beats v1: \|ln(O/E2)\| < \|ln(O/E1)\| | **FAIL**: O/E2 = 0.668, O/E1 = 0.880 |
| P4 | M inside the Poisson-binomial interval under v2 | **PASS**: M = 1, expected 1.29, interval [0, 3] |

**3 of 4 passed. P3 failed, and the failure stands.**

**The only hit.** Period 54: **48,427,561 = T₉₈₄₁ = 7·13·19·37·757**. It was re-checked independently: the factorisation holds and the order of 10 is 54.

## What this means
- **Under the pre-registered interpretation, v2 is not adopted.** v1 stays the period price tag.
- **P3 had almost no power.** I didn't know the expected counts before freezing; they turned out to be 1.2 (v1) and 1.5 (v2). With E that small, one hit can't separate the two nulls. That is a design lesson: the next discriminating test needs a pre-computed power check, not a guess.
- **Descriptive, after looking, not graded:**
  - Pooled over n = 2–56: O = 36, E1 = 24.03 (O/E 1.50), E2 = 33.57 (O/E 1.07).
  - The 1.5× excess under v1 persists, and v2 still fits the whole run better. Only the blind slice favoured v1.
- **No DCF claim is added or changed.**

## Record
- **Predictions added:** 3 passed, 1 failed (4 graded).
- **Record line:** the README line still stops at L4137. Reconcile L4141, L4145, L4149, L4153 and L4157 together before editing it.

## Summary
- **L4157 tested null v2 blind on periods 49–56: 3 of 4 passed.** Both gates passed, and the brute force agrees.
- **The discriminating prediction (v2 closer to the data than v1) failed.** There was only one hit against expected counts of 1.2–1.5, so the slice could not tell the two nulls apart.
- **v1 remains the period price tag.** v2 is development only, though over all 55 periods it sits nearer to 1 (1.07 vs 1.50).

## Potential leads for future research
- **[Power first]** Before any further null comparison, compute E1 and E2 for the candidate periods from the factorisations alone, which reveals no counts. Choose a block where E ≥ 10 (for example periods with many divisors: 60, 72, 84, 90, 96, 120). Then freeze.
- **[Null v2 on a control family]** Test both nulls on squares or pentagonal numbers in D_n. The factor-2 argument changes there (squares: P(p | m²) = 1/p), so this is a falsifiable cross-check.
- **[Record reconcile]** Update the README record line through L4157.
