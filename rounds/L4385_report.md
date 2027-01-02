# L4385: framework strings do not cluster in a first-denominator "host"

**Author:** Gary NOMEREMORTAL Mason (run by Claude) · 2 Jan 2027. Frozen before computing (`preregistrations/PREREGISTERED_L4385_first_denominator_blind.txt`, hashes in `LEDGER.md`); raw output `rounds_out/L4385_tool_output.json`; grade `rounds_out/L4385_grade_output.txt`.

## Result: 1 of 3 (failures stand)
| Prediction | Result |
|---|---|
| P1 framework set F has earlier first denominators than random (p_low < 0.05) | **FAIL.** Mean 130.8 against a null mean 95.7 (p_low 0.958): F appears **later** than random. |
| P2 F is more clustered (fewer distinct first denominators, p_low < 0.05) | **FAIL.** All 12 strings have 12 different first denominators (null mean 10.6; p_low 1.000). |
| P3 control: the digit reversals M show nothing | PASS. M mean 126.5 (p_low 0.94), 9 distinct (p_low 0.15). |

Quality gate passed (1000 of 1000 strings found; 937, 401 and 314 all have first denominator 127).

## Reading
The earlier observation that 937, 401 and 314 all first occur in 1/127 was a selection effect: picked after the fact, they happen to share a host (probability of three random strings sharing one: 0.00077), but twelve unseen framework strings show no tendency to cluster and in fact sit slightly later than random. Only the small-n (first-appearance) effect of a few favoured denominators such as 127 remains, and it is the same for any strings. Nothing enters the framework from this; the round counts 1 of 3 in the record.

## Summary
The "water prime 1/127 host" pattern does not generalise to a frozen, unseen list of framework strings: 1 of 3 predictions passed, and the framework set is slightly later and less clustered than random.

## Potential leads for future research
- **[Closed: 127 as a host]** Retire the first-denominator clustering idea unless a different string class is proposed in advance.
- **[Period-sum identity]** The 189 = 123 + 21 + 45 closure is forced by S = 9L/2 and the choice of three strings; no further test needed.
- **[L4141 GC-rich test]** Still needs three genomes from you.
