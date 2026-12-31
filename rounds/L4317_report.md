# DCF L4317: non-complementary vanishing of the alternating block sum is composite-only, never occurs when a prime-power factor is mixed, and sits 58 times above a shuffle baseline (blind 4 of 4)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 31 December 2026

**Pre-registration:** `PREREGISTERED_L4317_vanishing_composite.txt`, SHA-256 `fe89ed24…5da8c`, hashed with the harness and grader in `LEDGER.md` and pushed (commit fc0c37b) before the harness was run on any n above 1500.
**Raw output:** `rounds_out/L4317_tool_output.txt` (committed b56761d before grading). **Grade:** `rounds_out/L4317_grade_output.txt`.
**Data:** bases 2–16, n = 1501…3000 (unseen), block sizes a ≤ 6, c = L/a even: **29,361 cases**.

## Results
| | prediction | result | verdict |
|---|---|---|---|
| G0 | identity n·S = T·(bᵃ+1) holds, ≥ 15,000 cases | 0 violations in 29,361 | PASS |
| G1 | at least 500 'mixed' cases | 1,754 | PASS |
| **P1** | no 'mixed' case vanishes | **0 of 1,754** | **PASS** |
| **P2** | 'split' vanishing share in [0.15, 0.30] | **0.1975** (3,927 of 19,887) | **PASS** |
| **P3** | 'split' share ≥ 5× shuffle share | **57.7×** (shuffle 0.00342) | **PASS** |
| **P4** | no prime n among non-complementary cases | **0** | **PASS** |

**4 of 4.** (Gates are not counted as predictions.) Complementary cases: 7,720 of 29,361.

## What it says [B]
- 'Mixed' = some prime power pᵏ ‖ n has q^{c/2} neither +1 nor −1 mod pᵏ (this happens only through factors of 2). These never vanish: 0 of 1,295 in development and 0 of 1,754 blind.
- For prime n every even-order case is complementary (proved: n ∣ q^{c/2}+1), confirmed again.
- The remaining ('split') composite cases vanish at about 20%, far above shuffled orbits (0.3%). The development share was 0.229; the blind share is 0.1975, inside the preregistered band but lower.
- **Not explained:** which split cases vanish. A necessary condition (not mixed) is now blind-tested; a sufficient criterion is still missing, and the simple orbit-length features tried in development (c/c_d, c/c_e) did not separate them.

## Summary
The alternating block sum's unexplained vanishings are a composite-modulus phenomenon with a hard exclusion (no mixed prime-power factor) and a vanishing rate of about 20% among the rest, 58 times a shuffle baseline; four of four pre-registered predictions passed on 29,361 unseen cases.

## Potential leads for future research
- **[E17n Sufficient criterion]** find what separates the 20% of 'split' cases that vanish (try the CRT components' remainder sums; the orbit is the product of the orbits modulo d and e).
- **[E17m Prime powers]** n = pᵏ, which cannot be 'split'.
- **[E17j Fourier modes]** other characters of the period.
- **[Record]** README record line (778 of 1,067, reconciled to L4201) not edited; this round adds 4 passes of 4 and L4309/L4313 are not in that line either, so reconcile in one pass.
