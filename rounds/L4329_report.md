# L4329 — Reciprocal digit sums of digit-swapped pairs (lead DS27)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 1 January 2027 · **graded: 2 of 2 passed**

**Question.** The digits of 1/1369 sum to 495 and those of 1/1396 to 522. The difference is 27, equal to 1396 − 1369. In development (n = 1000–1999) this was the only one of 450 swap pairs to do so. Is it a property of swap pairs?

**Protocol.** Pre-registration, harness and grader hashed in `preregistrations/LEDGER.md` and pushed (commit ad0efcd) before the blind run; raw output committed before grading. Blind range n = 2000–9999 (3,600 swap pairs), with a matched control of 3,600 random pairs at the same differences.

## Results

| gate or prediction | condition | result |
|---|---|---|
| G0 | harness on 1000–1999 reproduces 1 hit, (1369, 1396) | pass |
| G1 | 3,600 swap pairs and 3,600 control pairs | pass |
| P1 | swap-pair hits H ≤ 24 | **PASS**, H = 3 |
| P2 | H ≤ max(3C, 5), C = control hits | **PASS**, C = 4 |

Swap-pair hits: (2139, 2193), (2706, 2760), (9658, 9685). Control hits: (7401, 7464), (6449, 6476), (8152, 8161), (5540, 5576).

## Reading

Swap pairs hit at 3 in 3,600 and random pairs with the same differences at 4 in 3,600. **Digit-swapping does nothing special**, so 1369 and 1396 are one of the chance hits expected at about 1 in 1,000. Both predictions pass, and both passes are negatives. The pair (9658, 9685) also differs by 27, which shows the same thing.

Files: `rounds/dcf_ds27_L4329.py`, `rounds/dcf_grade_L4329.py`, `rounds_out/L4329_*`.

## Summary

L4329 passed 2 of 2. The "27 in both the numbers and their reciprocal digit sums" link between 1369 and 1396 is a chance coincidence: swap pairs and matched random pairs hit at the same rate.

## Potential leads for future research

- **[DS27 closed]** No further work.
- **[R1 reconcile]** The README record line is still at L4201; L4205–L4329 should be reconciled in one pass, as policy R1 asks.
