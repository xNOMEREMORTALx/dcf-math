# DCF L4353 (E95): Lutz's Klein bottles A6(10+4r) have only their dihedral symmetry — 4 of 4 passed
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 1 January 2027

**Files:**
- **Pre-registration:** `preregistrations/PREREGISTERED_L4353_A6_klein_aut.txt`.
- **Harness and grader:** `rounds/dcf_klein_L4353.py` (imports the frozen L4309 functions unchanged) and `rounds/dcf_grade_L4353.py`.
- **Protocol:** preflight CLEARED. Frozen `254f5ff` before any n ≥ 54 was built. Raw output committed before grading.

| # | prediction (prior) | result |
|---|---|---|
| G0 | n = 10, 14, 18 reproduce development (\|Aut\| = 2n, non-orientable) | **PASS** |
| G1 | torus control A6(16): \|Aut\| = 64, orientable | **PASS** (32 non-dihedral symmetries found, so the detector can say yes) |
| P1 | closed, χ = 0, non-orientable at all ten n (98%) | **PASS** |
| P2 | \|Aut\| = 2n (85%) | **PASS** (108 … 180) |
| P3 | every automorphism is x → ±x + c (85%) | **PASS** (0 non-dihedral) |
| P4 | no non-face 3-cycle (90%) | **PASS** |

**4 of 4 passed** at n = 54, 58, …, 90.

**What this completes.** Lutz's A6(n) series is now fully described:
- **Tori, n = 8+4r:** a generalised Tonnetz T(1, n/2−2, n/2+1) iff 8 | n (E92, E93b); |Aut| = 4n except the regular n = 12 (E96). All three are proved.
- **Klein bottles, n = 10+4r:** only the dihedral symmetries, |Aut| = 2n. Blind-confirmed here; the proof is still owed (E95b).
- **Only exception:** A6(10) has 10 non-face 3-cycles. Every other member checked has none.

**Record:** 4 passed of 4.

## Summary
The Klein-bottle half of Lutz's series has only the obvious dihedral symmetry group of order 2n, blind-confirmed at ten sizes (4 of 4). Together with the three torus theorems, the whole series A6(n) is classified, with one proof still owed for the Klein bottles.

## Potential leads for future research
- **[E95b]** Prove Aut(A6(10+4r)) = D_n. Sketch: Stab(0) ⊇ {1, ι}. Show no further reflection or rotation fixes 0, using the fact that with n/2 odd the parity trick behind σ fails.
- **[E97]** Literature check before any write-up.
- **[E98 write-up]** A short note "The cyclic tori and Klein bottles A6(n): translation groups, Tonnetz identification, symmetry", if E97 comes back clear.
