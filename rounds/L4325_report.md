# L4325 report — declining vanishing share, blind on n = 5001..7000
*Gary NOMEREMORTAL Mason · DCF · 31 Dec 2026*

Frozen before running (hashes in `preregistrations/LEDGER.md`, commit 0cba333); raw output `rounds_out/L4325_tool_output.txt` committed before grading; separate grader; grader output `rounds_out/L4325_grade_output.txt`.

| item | result | outcome |
|---|---|---|
| Gates G0–G3 | 0 identity violations; 40,931 cases; 28,676 with n ∣ M; 20,667 split-nM | PASS |
| P1 n ∤ M ⇒ T ≠ 0 | 12,255 cases, 0 vanish | PASS |
| P2 no mixed case with n ∣ M | 2,349 mixed, 0 with n ∣ M | PASS |
| P3 complementary c ≡ 2, odd n | 4,626 cases, 0 vanish | PASS |
| P4 complementary c ≡ 0 mod 4 | 3,530 of 3,530 vanish | PASS |
| P5 n ∣ M share in [0.26, 0.33] and < 0.3200 | 8,472 / 28,676 = **0.2954** | PASS |
| P6 split share in [0.20, 0.2525) | 4,713 / 20,667 = **0.2280** | PASS |
| P7 complementary c ≡ 2, 2∥n share in [0.20, 0.40] | 229 / 852 = 0.2688 | PASS |
| P8 split share ≥ 5× shuffle | 0.2280 vs 0.00176 (130×) | PASS |
| P9 share·ln 6000 in [2.4, 2.9] | 0.2954 × 8.6995 = 2.570 | PASS |

Score **9 of 9**. The decline of the n ∣ M share continued: 0.3735 (n ≤ 3000) → 0.3200 (3001–5000) → 0.2954 (5001–7000); the fit's extrapolation was 0.299. share·ln n = 2.57, at the low end of the 2.57–2.82 range seen before, so the 1/ln n form is slightly steeper than a constant but still holds within the pre-registered band. The split share fell 0.2525 → 0.2280 and the 2∥n complementary share stayed near 0.27. The unexplained part is still the reason for the decline itself (lead E17ab).

## Summary
All 9 pre-registered predictions passed on 40,931 unseen cases: the four theorems exactly, the declining-share predictions (0.2954 and 0.2280, both below the previous round) and the 130× separation from the shuffle null.

## Potential leads for future research
- **[E17ab Spread of t]** test whether P(t = 0) ∝ 1/√c explains the decline; with L4325 the share has three points to compare.
- **[E17ak Next blind round, L4329]** n = 7001–9000: predict share in [0.25, 0.29] and below 0.2954 (the 1/ln n form gives ≈ 0.29 at n = 8000; a faster decline would show as < 0.28).
- **[E17z / E17s]** 2∥n case; split structure.
- **[Record]** README record line not yet updated with L4309, L4313, L4317, L4321, L4325 and the L4205–L4277 gap.
