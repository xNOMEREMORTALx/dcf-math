# 40 — E17ap: which curve does the declining vanishing share follow?
*Gary NOMEREMORTAL Mason · DCF · 2 Jan 2027 · development (fits to data already seen, not graded); nothing enters the record*

Data: share of T = 0 among cases with n ∣ (q^c−1)/(q+1), bases 2–16, a ≤ 6, in eleven n ranges: nine bins of width 500 from n = 500 to 4999 (note 30) and the graded rounds L4325 (5001–7000) and L4369 (7001–9000). Binomial errors from the case counts. The 3001–5000 part of the bins overlaps L4321 but not L4325/L4369.

| form | parameters | χ² (df) | at n = 10,000 | 15,000 | 30,000 |
|---|---|---|---|---|---|
| A / ln n | A = 2.640 | **63.2 (10)** | 0.287 | 0.275 | 0.256 |
| a + b / ln n | −0.106, 3.515 | 16.9 (9) | 0.275 | 0.259 | 0.235 |
| A · n^(−k) | 1.272, k = 0.167 | 17.8 (9) | 0.273 | 0.255 | 0.228 |
| A / (ln n − c) | 2.044, c = 1.84 | 17.6 (9) | 0.277 | 0.263 | 0.241 |
| a + b / √(ln n) | −0.552, 2.507 | 17.4 (9) | 0.274 | 0.256 | 0.229 |
| A / (ln n)^k | 5.086, k = 1.312 | 17.1 (9) | 0.276 | 0.261 | 0.238 |

**Reading.**
- The pure 1/ln n law I used in notes 30 and in L4325/L4369 (P9) is **rejected** (χ² = 63 for 10 degrees of freedom): share × ln n drifts from 2.79 to 2.57, as L4369's report said.
- Five two-parameter forms fit about equally (χ² 17–18 for 9 df, mildly above 9, so errors are a little larger than binomial; the bins overlap in structure and are not independent). Data through n = 9000 **cannot tell a power law n^(−0.17) from a logarithmic form**: they agree at 10⁴ within 0.004 and diverge slowly (0.228 to 0.241 at 3·10⁴).
- All five forms predict 0.273–0.277 at n = 10,000, so the next round's prediction is sharp: a share near 0.275, and a distinguishing round would have to reach n ≳ 10⁵ (about 10-fold larger work per case).
- None of these has a derivation. They are descriptions of eleven numbers.

## Summary
The share among n ∣ M cases is well described by any of five two-parameter decay curves (about 0.275 at n = 10⁴) but not by A/ln n alone. A power law and logarithmic forms cannot be separated with data below n = 10⁴.

## Potential leads for future research
- **[E17aq Blind round]** n = 9001–11000: predict share in [0.26, 0.29] (form-independent), plus the four theorem gates; next free round number must be rechecked in both repos first.
- **[E17ar Separating forms]** sample (not enumerate) larger n, e.g. 200 random n around 10⁵ with c ≲ 5000, to see whether the share is 0.21 (power law) or 0.24 (log form) near n = 10⁵; the c-cost limits the range.
- **[E17z / E17s / E17an]** 2∥n case, split structure, cofactor mechanism (a derivation of the share would select among the forms).
