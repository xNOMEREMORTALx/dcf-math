# Gary's 1/n table, rebuilt exactly (A4008-T1)

**Gary NOMEREMORTAL Mason** · Digital Cosmos Framework · 1 January 2027

`reciprocal_table_2_200.csv` is built by `tools/dcf_reciprocal_table.py` from the A4008 claims table, `quarantine/A4008_claims_verified.csv`. The claims came from Gary's late-2024 reciprocal table in the Claude chat export.

Columns:

| column | meaning |
|---|---|
| `n` | the denominator |
| `pre_period`, `period` | the digits before the repeat starts, and the true repeating length |
| `shown_digits` | pre-period + period. This is the count Gary's table often gives as "repeats every N digits" |
| `decimal_shown` | the shown digits of 1/n |
| `five_positions` | positions of the digit 5 in the shown digits; position 1 is the first digit after the point |
| `period_digit_sum`, `shown_digit_sum` | the digit sum of one period, and of all shown digits |
| `gary_*` | the values Gary's table states |
| `status` | the comparison with Gary's values |

**Comparison with Gary's table:** 176 stated values, **168 right** and 8 corrected.

- Periods are right in either convention (true period, or pre-period + period).
- The corrections are all small slips in the positions of 5:

| n | stated | correct | note |
|---|---|---|---|
| 31 | 5 | 5, 10 | missed position 10 |
| 38 | 6, 18 | 6, 19 | a later copy of the table has 19 |
| 94 | 18, 19, 36, 38, 46 | 18, 19, 37, 39, 47 | drifts by one after position 19 |
| 97 | …, 63, 92, 93 | …, 64, 93, 94 | |
| 103 | 28 | 29 | |
| 113 | …, 82, … | …, 83, … | |
| 114 | 14, 20 | 13, 19 | |
| 119 | 13, 18, 23, 41 | 13, 18, 23, 41, 46 | missed position 46 |

Two source typos are resolved in the `status` column:

- "the reciprocal of 89 sums to 99" belongs to 1/86, whose 22 shown digits sum to 99;
- the A4008 parser misread "2 nd 7" for 1/17, which means 2 and 7 and is correct.

Rebuild with:

```
python3 -I tools/dcf_reciprocal_table.py quarantine/A4008_claims_verified.csv data/reciprocal_table_2_200.csv 200
```

## Summary

Gary's reciprocal table is 95% right as written, and every error is a small miscount in the positions of 5. This file is now the clean reference copy.

## Potential leads for future research

- **[T1-a extend to 1/1000]** The tool takes any upper limit, so the table can be extended if later work needs it.
