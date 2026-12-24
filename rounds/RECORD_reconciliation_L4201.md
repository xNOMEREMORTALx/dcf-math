# DCF record reconciliation — L4141 to L4201
### Gary NOMEREMORTAL Mason · 24 December 2026

The README's running record stood at **720 of 1,001, plus 3 split**, last reconciled at **L4137 (11 December 2026)**. Twelve graded rounds have been completed since, in the `dcf-math` repository, and were outside that line. This file itemises them so the new figure is auditable.

## Rounds added

| round | result | subject |
|---|---|---|
| **L4153** | **3 of 3** | the period-triangular result replicated in periods 41–48 |
| **L4157 + L4161** | **8 of 12** | the generalised Tonnetz; lead T2 closed with a characterisation theorem (L4157 3/6, L4161 5/6) |
| **L4165** | **3 of 3** | closed-form Tonnetz torus count, blind on 10.3 million pairs; criterion found to be prior art (Catanzaro 2011) |
| **L4169** | **4 of 4** | the tori as points of a projective line; braiding symmetry S₃, not SL(2, ℤ) |
| **L4173** | **5 of 6** | anyons on the Tonnetz and the fullerene; N5 failed on a harness bug, kept in the record |
| **L4177** | **7 of 7** | alternating digit sums; four theorems; the 382/47 position verified and the monodromy reading retired |
| **L4181** | **6 of 7** | alternating block sums and the bᵃ+1 law; G6 failed on an over-stated converse |
| **L4185** | **3 of 3** | the master weighted-digit-sum law; BBP verified as the same modular exponentiation |
| **L4189** | **6 of 6** | the exact identity n·S = T·(bᵃ+1); vanishing criterion; master law base-general |
| **L4193** | **5 of 5** | the star number 121 realised as the Eisenstein torus ℤ[ω]/(11); lead E15 closed |
| **L4197** | **4 of 6** | homology retired as the explanation; Q5 and Q6 failed — constancy holds iff gcd(m,3) = 1 |
| **L4201** | **4 of 4** | closed form of the de la Loubère square; the direction rule; the −n, 0, +n law proved |
| **subtotal** | **58 of 66** | |

## New figure

> **720 + 58 = 778 of 1,001 + 66 = 1,067 pre-registered predictions passed, plus 3 split.** Pass rate **72.9%**.

## Not counted, and why

- **L4141** — GC-rich `--draft` penalties. Pre-registered and frozen in `dcf-genefinder`, **awaiting three genomes from Gary**. No output, no grade. Stays out until it runs.
- **L4145, L4149** — round numbers that were never used. No pre-registration exists for either, in either repository. They are skipped, not pending.

## Failures in this stretch, kept visible

Eight predictions failed across these twelve rounds, and every one stands:

- **L4157 (3 of 6)** — three predictions assumed two definitions of the Tonnetz torus would come apart; they did not.
- **L4161 (1 failure)** — my own arithmetic slip, 840 for p = 61 where the true value is 1680, caught because I had predicted the same quantity twice.
- **L4173 (N5)** — my face-finder rejected the closing vertex of every cycle, giving 0 faces instead of 32. A harness bug is not the parser-only grader fix the protocol allows, so the failure was kept and the fix shipped as development-only amendment a.
- **L4181 (G6)** — I wrote "divisible by 10001 **exactly when** gcd(n, 10001) = 1". The converse is false; n = 21389 = 73 × 293 gives S = 0, and 0 is divisible by everything. I had already recorded 369 counterexamples to the analogous digit-level converse and over-stated it anyway.
- **L4197 (Q5, Q6)** — I forecast that the diagonal constant-sum property would survive at orders divisible by 3, rated 65%. It fails at every such order. The published non-existence of pandiagonal squares at those orders was pointing at it and I under-weighted it.

## Summary

Twelve graded rounds, **58 of 66**, bring the running record to **778 of 1,067 plus 3 split**, a 72.9% pass rate. L4141 stays out pending genomes; L4145 and L4149 were never used. Eight failures are itemised above and none has been retired or rescored.

## Potential leads for future research
- **[R1 cadence]** Reconcile the record at every fourth round rather than in large batches, so the README line never drifts this far again.
- **[R2 grade-file convention]** Three of these rounds (L4153, L4157, L4161) have no `rounds_out/*_grade_output.txt`; their grades live only in prose. Back-fill grader outputs so the tally can be scripted rather than read.
