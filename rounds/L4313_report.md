# DCF L4313 (E93): the relabelling law A6(n) ≅ T(1, n/2−2, n/2+1) for 8 | n — 4 of 4 passed, then proved
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 29 December 2026

**Files:**
- **Pre-registration:** `preregistrations/PREREGISTERED_L4313_A6_relabelling.txt`.
- **Harness and grader:** `rounds/dcf_relabel_L4313.py` (imports the frozen L4309 functions unchanged) and `rounds/dcf_grade_L4313.py`.
- **Protocol:** preflight CLEARED. Frozen in `4058f96` before any A6(n) with n > 64 was built. Raw output committed before grading.

| # | prediction (prior) | result |
|---|---|---|
| G0 | development law reproduced, n = 16–40 | **PASS** |
| G1 | Tonnetz T(3,4,5) positive control | **PASS** |
| G2 | E92's τ is an orientation-preserving automorphism at every test n | **PASS** |
| P1 | relabelled A6(72, 80, 88) has type (1, n/2−2, n/2+1) (90%) | **PASS**: (1,34,37), (1,38,41), (1,42,45) |
| P2 | no order-n translation at 68, 76, 84 (98%) | **PASS** |
| P3 | \|Aut\| = 4n, all six (85%) | **PASS** |
| P4 | order-n translations = φ(n) at 72, 80, 88 (80%) | **PASS** (24, 32, 40) |

**4 of 4 passed.** Afterwards the law was proved (`notes/E93_A6_relabelling_theorem.md`), as was the mod-8 rule (`notes/E92_A6_mod8_theorem.md`, written before this freeze).

**Record:** 4 passed of 4. Together with L4309 (4 of 5), the Lutz thread adds 8 passed of 9.

## Summary
The relabelling law was confirmed blind at n = 72, 80, 88, and the two side predictions (no Tonnetz at n ≡ 4 mod 8; |Aut| = 4n) also held. Both laws are now proved, so Lutz's torus series A6(8+4r) is classified: a generalised Tonnetz T(1, n/2−2, n/2+1) iff 8 | n.

## Potential leads for future research
- **[E96]** Prove |Aut(A6(n))| = 4n for n ≠ 12.
- **[E97]** Literature check before any claim.
- **[R1]** Reconcile L4205–L4313 into the README record line.
