# L4321 report — blind test of the vanishing theorems, n = 3001..5000
*Gary NOMEREMORTAL Mason · DCF · 31 Dec 2026*

Frozen before running (SHA-256 in `preregistrations/LEDGER.md`); raw output `rounds_out/L4321_tool_output.txt` committed before grading; separate grader `rounds/dcf_grade_L4321.py`. Output of the grader: `rounds_out/L4321_grade_output.txt`.

| item | result | outcome |
|---|---|---|
| Gates G0–G3 | 0 identity violations; 40,479 cases; 28,329 with n ∣ M; 20,058 split-nM | all PASS |
| P1 n ∤ M ⇒ T ≠ 0 | 12,150 cases, 0 vanish | PASS |
| P2 no mixed case with n ∣ M | 2,314 mixed cases, 0 with n ∣ M, 0 vanish | PASS |
| P3 complementary, c ≡ 2 mod 4, odd n: no vanishing | 4,637 cases, 0 vanish | PASS |
| P4 complementary, c ≡ 0 mod 4: all vanish | 3,751 of 3,751 | PASS |
| P5 n ∣ M share in [0.30, 0.45] | 9,064 / 28,329 = 0.3200 | PASS |
| P6 split n ∣ M share in [0.25, 0.45] | 5,064 / 20,058 = 0.2525 | PASS (close to lower edge) |
| P7 complementary, c ≡ 2, 2∥n, n ∣ M share in [0.25, 0.45] | 249 / 912 = 0.2730 | PASS |
| P8 split share ≥ 5× shuffle | 0.2525 vs 0.00291 (87×) | PASS |

Score **8 of 8**. P1–P4 are theorems (Lean notes 27–29) and behaved as proved. P5–P7 were share predictions: all three landed lower than the development values (0.3735, ≈0.34, 0.337), so the share seems to **decline with n** (0.3735 at n ≤ 3000 → 0.3200 here; split 0.2525 sits just inside its band). A fixed constant share is not supported; a slow decline is the better reading.

## Summary
All 8 pre-registered predictions passed on 40,479 unseen cases: the four theorem-backed ones exactly, the three share bands (one barely), and the 87× separation from the shuffle null. The vanishing share among n ∣ M cases fell from 0.37 to 0.32 with larger n.

## Potential leads for future research
- **[E17aa Share trend]** fit the vanishing share against n (bins of 500) to decide between slow decline and convergence; predict a value for n = 5001–7000 in a new round (next free number L4325).
- **[E17z 2∥n, c≡2]** characterise U = n/2 (share 0.273 here).
- **[E17s Split structure]** CRT-twisted sums for the split class.
- **[Record]** this round's 8 passes are not yet reconciled into the README record line (also L4309, L4313, L4317 pending).
