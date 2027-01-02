# L4389 report — sampled n near 2·10⁵: class-resolved vanishing shares
*Gary NOMEREMORTAL Mason · DCF · 2 Jan 2027*

Frozen before running (hashes in `preregistrations/LEDGER.md`, commit 675268c); raw output `rounds_out/L4389_tool_output.txt` committed before grading; separate grader; grader output `rounds_out/L4389_grade_output.txt`. Sample: 1,500 n drawn at random from 200,000–219,999 (bases 2–16, a ≤ 6): 34,565 cases, 25,658 with n ∣ (q^c−1)/(q+1).

| item | result | outcome |
|---|---|---|
| Gates | 25,658 nM cases; 13,673 non-square q; 11,985 square q | PASS |
| P1 n ∤ M ⇒ T ≠ 0 | 8,907 cases, 0 vanish | PASS |
| P2 no mixed case with n ∣ M | 0 | PASS |
| P3 complementary c ≡ 2, odd n: no vanishing | 2,396 cases, 0 vanish | PASS |
| P4 complementary c ≡ 0 mod 4: all vanish | 1,826 of 1,826 | PASS |
| P5 non-square q share in [0.19, 0.22] | 2,744 / 13,673 = **0.2007** | PASS |
| P6 square q share in [0.135, 0.165] | 1,578 / 11,985 = **0.1317** | **FAIL** |
| P7 non-square share > square share | 0.2007 > 0.1317 | PASS |
| P8 overall share in [0.165, 0.195] | 4,322 / 25,658 = **0.1684** | PASS |
| P9 complementary fraction in [0.14, 0.20] | 4,716 / 25,658 = 0.1838 | PASS |

Score **8 of 9. P6's failure stands.** The square-q share was 0.1317, 0.003 below the band; the sampling error is about 0.003 (σ = √(0.13·0.87/11,985)), so the miss is about one σ outside the edge, but the prediction was pre-registered as a band and failed. The interpolation I used (linear in 1/ln n between the 10⁵ and 10⁶ samples) gave 0.149 for square q; the true value is lower, which fits note 44's finding that square-q shares decline faster. The non-square prediction (0.206; observed 0.2007) was within its band.

## Summary
8 of 9 predictions passed on 34,565 sampled cases near n = 2·10⁵. The four theorems held exactly; the non-square and overall shares were in their bands; the square-q share came out 0.003 below its band, which stands as a failure and confirms that square q declines faster than the interpolation assumed.

## Potential leads for future research
- **[E17ay Per-class curves]** refit a + b/ln n for square and non-square q separately using the new points (non-square 0.295, 0.224, 0.2007, 0.174; square 0.250, 0.173, 0.1317, 0.109) and see whether the square curve has a different slope or a different functional form.
- **[E17az]** direct count of why squares fall faster (2-adic valuations of orders at non-maximal level).
- **[E17ba Next graded round]** sampled n near 2·10⁶, predictions from the refit per-class curves, next free round number to be rechecked in both repos.
- **[Record]** README record line unreconciled; this round adds 8 of 9.
