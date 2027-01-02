# L4393 report — sampled n near 2·10⁶: refit per-class curves
*Gary NOMEREMORTAL Mason · DCF · 2 Jan 2027*

Frozen before running (hashes in `preregistrations/LEDGER.md`); raw output `rounds_out/L4393_tool_output.txt` committed before grading; separate grader; output `rounds_out/L4393_grade_output.txt`. Sample: 1,500 n from 2,000,000–2,019,999, bases 2–16, a ≤ 6: 37,572 cases, 28,211 with n ∣ (q^c−1)/(q+1). A 100-n probe of an unrelated range (3,000,000+) was used for case counts only.

| item | result | outcome |
|---|---|---|
| Gates | 28,211 nM; 14,427 non-square; 13,784 square | PASS |
| P1 n ∤ M ⇒ T ≠ 0 | 9,361 cases, 0 vanish | PASS |
| P2 no mixed case with n ∣ M | 0 | PASS |
| P3 complementary c ≡ 2, odd n | 1,964 cases, 0 vanish | PASS |
| P4 complementary c ≡ 0 mod 4 all vanish | 1,992 of 1,992 | PASS |
| P5 non-square share in [0.140, 0.175] | 2,327 / 14,427 = **0.1613** (predicted 0.160) | PASS |
| P6 square share in [0.075, 0.105] | 1,379 / 13,784 = **0.1000** (predicted 0.091) | PASS |
| P7 non-square > square | yes | PASS |
| P8 overall in [0.110, 0.145] | 3,706 / 28,211 = **0.1314** | PASS |
| P9 complementary fraction in [0.07, 0.13] | 4,400 / 28,211 = **0.1560** | **FAIL** |

Score **8 of 9. P9's failure stands.**

**What the refit did.** The a + b/ln n curve fitted to the non-square points predicted 0.160 and the observed value is 0.1613. The square-q fit was poorer (residuals ±0.01) and over-predicted by 0.009 (0.091 vs 0.100), inside the wide band. Last round's square-q share (0.1317 at n≈2.1·10⁵) now looks like a low draw rather than a steeper decline: by the fit it should lie about 0.011 above what was seen, and 0.1000 at 2·10⁶ sits between 0.1317 and 0.1085 only if the 10⁶ sample also ran low. So square-q sampling noise is larger than the binomial error I quoted (σ ≈ 0.003), because cases from one n are correlated. I have not measured that clustering error.

**P9.** The complementary fraction of n∣M cases was 0.197 (10⁵), 0.184 (2.1·10⁵), 0.156 (2·10⁶). I had used an earlier 10⁶ value of 0.123 as the anchor and extrapolated a decline that is not there in this sample. The earlier 10⁶ number and this one disagree, so either that sample was small or the fraction is not monotone in n; I have not resolved which.

## Summary
8 of 9 on 37,572 sampled cases near n = 2·10⁶. The four theorems held. The per-class curve prediction worked for non-square q (0.160 predicted, 0.1613 observed); square q landed inside a deliberately wide band. The complementary-fraction prediction failed because it relied on a 10⁶ anchor that this sample contradicts.

## Potential leads for future research
- **[E17bb Clustering error]** estimate the true sampling error by resampling whole n (bootstrap over n, not cases); it likely explains the square-q scatter.
- **[E17bc Complementary fraction]** recompute at 10⁶ with a fresh sample and a bootstrap to see whether 0.123 or 0.156 is right; fit its trend only afterwards.
- **[E17az]** why square q has a lower share (2-adic valuations of orders).
- **[E17bd Next graded round]** n near 2·10⁷ if harness time allows (order computation is the cost; 33 s here).
- **[Record]** README record line unreconciled; L4389 (8/9) and L4393 (8/9) pending.
