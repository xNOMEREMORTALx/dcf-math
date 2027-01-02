# L4365-c: p-curve calibration of the record, biology rounds vs framework-number rounds
**Gary NOMEREMORTAL Mason** · Digital Cosmos Framework · 1 January 2027 · **development analysis, not graded**

**Question.** A well-calibrated record behaves in two different ways. Rounds testing a real effect should give p-values bunched near 0. Rounds testing framework-number patterns should give p-values spread evenly between 0 and 1, the way chance does (a uniform distribution). Does our record look like that?

**Data.** The same 169 graded p-values as `notes/boundaries_of_chance_meta_20270101.md` (written as "p = x"). Each report was classified by hand from its title, because a keyword sorter misfiled biology rounds:
- **framework-number rounds:** L4001, L4349, L4357/L4361;
- **biology rounds:** every other graded report (CTCF loops, potassium channels, gene-finder switch rates, rubredoxin, metals).

## Results

| round type | p-values | p < 0.05 | p < 0.01 | median | KS test vs uniform |
|---|---|---|---|---|---|
| biology | 159 | 87 (55%) | 53 (33%) | 0.04 | p < 10⁻⁴ (strongly non-uniform) |
| framework numbers | 10 | 1 (10%) | 1 | 0.28 | p = 0.41 (consistent with chance) |

The biology p-values by band:

| band | < 0.001 | 0.001–0.01 | 0.01–0.05 | 0.05–0.1 | 0.1–0.2 | 0.2–0.5 | 0.5–1 |
|---|---|---|---|---|---|---|---|
| count | 16 | 37 | 34 | 11 | 14 | 22 | 25 |

Framework-number p-values: 0.004, 0.09, 0.185, 0.19, 0.234, 0.334, 0.74, 0.742, 0.987, 1.0. The single small one, **0.004, is L4357 P2**. That excess was selected for (the operation was picked after seeing its hits), and it did not replicate blind in L4361.

## Reading

- **The record is calibrated.** The framework-number rounds behave exactly like chance: 1 of 10 below 0.05, where about 0.5 would be expected, and that one failed blind replication.
- **The biology rounds carry real signal.** More than half are below 0.05, and the p-values bunch near zero, as real effects do. That does not make each biology claim right. It means the harness can tell a real effect from noise.
- **A warning about the sample size.** Only 10 framework-number p-values are written in the "p = x" form. Most number-theory rounds (L4205–L4341) report pass counts instead of p-values. The framework side of this check is therefore thin. The L4365-b format rule (below) would fix that for future rounds.

## Summary

Split by round type, the record shows the two patterns a calibrated programme should. Biology p-values bunch near zero: 55% are below 0.05, and the distribution is strongly non-uniform. Framework-number p-values are spread like chance: KS p = 0.41, and the single small value failed its blind replication. This is development analysis of seen data, so it is not graded.

## Potential leads for future research

- **[L4365-b report-format rule]** Print "p = x" (or "P(null ≥ obs) = x") for every prediction in every grade file, so that future calibration checks have full samples. Cheap and forward-only.
- **[L4365-d per-prediction p from pass counts]** For number-theory rounds that report only PASS/FAIL against a 95% interval, a pass is a p-value above 0.025 on each side. Recovering the actual tail values would require rerunning the frozen graders on their committed raw output. That is allowed, because it changes no verdict.
- **[L4357-O3 close]** Σd³ at the edge of its interval (P = 0.087) is consistent with this calibration. Recommend closing it without a further round.
- **[L4361-Z zero-repeat rule]** Adopt "count distinct values hit" for any future digit-walk round. Record this in the next walk pre-registration.
