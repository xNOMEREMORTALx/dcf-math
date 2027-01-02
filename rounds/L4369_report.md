# L4369 report — second blind test of the declining vanishing share, n = 7001..9000
*Gary NOMEREMORTAL Mason · DCF · 2 Jan 2027*

Frozen before running (hashes in `preregistrations/LEDGER.md`, commit 73cf746); raw output `rounds_out/L4369_tool_output.txt` committed before grading; separate grader; grader output `rounds_out/L4369_grade_output.txt`.

| item | result | outcome |
|---|---|---|
| Gates G0–G3 | 0 identity violations; 41,676 cases; 29,461 with n ∣ M; 21,773 split-nM | PASS |
| P1 n ∤ M ⇒ T ≠ 0 | 12,215 cases, 0 vanish | PASS |
| P2 no mixed case with n ∣ M | 2,315 mixed, 0 with n ∣ M | PASS |
| P3 complementary c ≡ 2, odd n | 4,256 cases, 0 vanish | PASS |
| P4 complementary c ≡ 0 mod 4 | 3,504 of 3,504 vanish | PASS |
| P5 n ∣ M share in [0.25, 0.29], < 0.2954 | 8,424 / 29,461 = **0.2859** | PASS |
| P6 split share in [0.18, 0.2280) | 4,720 / 21,773 = **0.2168** | PASS |
| P7 complementary c ≡ 2, 2∥n share in [0.20, 0.40] | 200 / 860 = 0.2326 | PASS |
| P8 split share ≥ 5× shuffle | 0.2168 vs 0.00182 (119×) | PASS |
| P9 share·ln 8000 in [2.2, 2.7] | 0.2859 × 8.987 = 2.569 | PASS |

Score **9 of 9**. The n ∣ M vanishing share keeps falling: 0.3735 (n ≤ 3000) → 0.3200 → 0.2954 → **0.2859** (7001–9000); the 1/ln n fit had extrapolated 0.290. share·ln n = 2.569 (2.570 in L4325): the product has now been flat across the last two ranges. The split share fell 0.2525 → 0.2280 → 0.2168. The 2∥n complementary share fell 0.273 → 0.269 → 0.233 (860 cases, so about ±0.014 sampling error). The cause of the decline is still not derived.

## Summary
All 9 pre-registered predictions passed on 41,676 unseen cases. The vanishing share among n ∣ M cases is 0.2859, continuing the decline; share × ln n has stayed near 2.57 over the last two blind ranges.

## Potential leads for future research
- **[E17ap Constant product]** test share·ln n = constant over all seven ranges jointly (0.3735·ln 1750 = 2.79, 0.3200·ln 4000 = 2.65, 0.2954·ln 6000 = 2.57, 0.2859·ln 8000 = 2.57): the slow drift of the product suggests the true form is a little steeper than 1/ln n or has a constant offset.
- **[E17aq Next blind round]** n = 9001–11000 (next free number after L4369 once checked): predict share in [0.24, 0.28].
- **[E17z / E17s / E17an]** 2∥n case, split structure, cofactor mechanism.
- **[Record]** the README record line is still unreconciled; another session proposed a reconciliation file for L4205–L4337 (not applied); L4321, L4325 and L4369 add 26 of 26 on top.
