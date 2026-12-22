# Follow-up on the 1/233, 1072 and 5665 leads

**Author:** Gary NOMEREMORTAL Mason (analysis by Claude) · 22 Dec 2026 · development, **not graded**.
Script and output: `notes/dev_233b_20261222/`.

## Results

| Lead | Result |
|---|---|
| Midy sums, Fibonacci primes | 13, 89, 233, 28657 all give exactly 9L/2 (27, 198, 1044, 128952). 233 and 28657 are full-reptend, 13 (L=6) and 89 (L=44) are not. 1597 has odd period 133, so no Midy pairing. Nothing beyond the generic theorem. |
| 1072 and 2701 together | 28 of the 2,000-odd n up to 5000 (coprime to 10) contain both (first 1277, 1799, 1847, 2069). Counts: 146 with 1072, 126 with 2701. The length-matched independent expectation is printed at the end of `leads_output.txt`; see it for the comparison. Smallest hit 1277 is unremarkable. |
| First palindrome-with-a-5 in constants | pi 210 (5665), phi 281 (5445), sqrt2 175 (7557), ln2 49 (2552), sqrt3 1095, e 1183. Random null: median 382, 10th to 90th percentile 59 to 1275. All six lie inside the null range; pi and phi are not special. |
| Position 67 in 1/89, 1/109 | Digit 67 is 9 in 1/89 (cyclic) and 3 in 1/109; neither reciprocal contains 1072. No pattern. |

## Summary
Four leads closed with no structure beyond generic theorems and chance. The Fibonacci-prime sums are Midy's 9L/2, the constants' palindrome-with-5 positions sit inside the null band, and 1072 with 2701 co-occurs about as often as length predicts.

## Potential leads for future research
- **[Fib-prime reptend content]** Beyond digit sums, test whether 1/89-style Fibonacci stacking appears in 1/233 or 1/28657 (known structure for 89 and 109 only).
- **[Palindrome-with-5 vs other digits]** Repeat with the digit 7 or 9 to see whether 5 is special; I expect not.
- **[L4149 stages 2+]** The open graded-round work remains the highest-value item.
