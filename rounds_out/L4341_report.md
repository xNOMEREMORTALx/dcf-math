# L4341: the 2024 φ/π "next 5 in π" predictors on held-out digits

**Gary NOMEREMORTAL Mason** · Digital Cosmos Framework · 1 January 2027

**Result: 5 of 5 passed.** The predicted outcome was that the formulas show no skill.

- Frozen and hashed in LEDGER.md (commit 5557dcd) before the harness was run.
- Raw output committed before grading (36067f6).
- All quality gates passed.
- Source audit: `quarantine/A4008_chat_export_audit_20270101.md`.
- Not for medical use.

## Test

- **Predictors.** Five formulas from Claude conversations of November 2024, frozen exactly as written. They were said to predict the position of the next 5 in π, with accuracies of 92–99.999% that were never measured.
  - A: `predict_next(p) = floor(p·φ·384/89)`
  - B: `floor(p·φ²·π) mod 384`
  - C: `floor(floor(p·φ·π)·384/89)`
  - D: `floor(p·φ) mod 384`
  - E: `floor(floor(p·φ³)·384/89)`, scored with a ±5 window
- **Positions.** The sources count the 3 as position 1. That convention reproduces their own list of 5-positions (gate G2 passed).
- **Test data.** Every 5 at positions 1,001 to 50,000, which gives 4,955 test positions. 1,096,900 digits of π were computed at two precisions (gate G1 passed).

## Results

| | prediction | result | verdict |
|---|---|---|---|
| Q1 | no predictor beats chance at naming the exact next 5 (p ≥ 0.002 each) | 0 exact hits for all five | PASS |
| Q2 | B and D score 0 | 0 and 0 | PASS |
| Q3 | A's target digit is a 5 at rate 0.088–0.112 | 479 of 4,955 = 0.0967 | PASS |
| Q4 | C's target digit is a 5 at rate 0.088–0.112 | 494 of 4,955 = 0.0997 | PASS |
| Q5 | E's ±5 window contains a 5 at rate 0.666–0.706 (chance 0.686) | 3,341 of 4,955 = 0.6743 | PASS |

**Caveat.** Q1 could not have failed, so it tested nothing. A, C and E point 7 to 18 times further along than their starting position, so they never name the *next* 5. B and D give values below 384, which lie behind every test position. The real test is Q3 to Q5: wherever the formulas point, the digit is a 5 at the chance rate.

**Decision (pre-registered).** Predictors A–E and their stated accuracies are retired (R-A4008-1 and R-A4008-2). No predictor beat chance, so the planned second round on positions 50,001 to 100,000 is not run.

## Summary

The five φ/π formulas from the 2024 chats land on a 5 in π at exactly the chance rate across 4,955 held-out positions. They are retired. Q1 had no power, which is stated plainly above; Q3 to Q5 carry the conclusion.

## Potential leads for future research

- **[A4008-B1 sum-of-squares baseline]** π's first 82 decimals squared sum to 2,701. Freeze a framework set and measure how often sums over k = 1 to 2,000 land in it.
- **[A4008-B2 π/φ/e digit triples]** 5, 0, 3 at position 338. Measure the baseline rate of same-position triples that spell a number on a frozen list.
