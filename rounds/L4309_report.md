# DCF L4309: Lutz's tori A6(n): the semitone shift is always a glide, but A6(n) fails to be a Tonnetz only when n ≡ 4 (mod 8). 4 of 5 passed
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 29 December 2026

**Files:**
- **Pre-registration:** `preregistrations/PREREGISTERED_L4309_lutz_A6_glide.txt` (SHA-256 `811f0547…`).
- **Harness and grader:** `rounds/dcf_lutzA6_L4309.py` (`a5774773…`) and `rounds/dcf_grade_L4309.py` (`79f5696e…`).
- **Protocol:** preflight CLEARED before hashing. Frozen in `99bce30` before any A6(n) other than n = 12 was built. Raw output committed in `45aa6e7` before grading.

**Origin.** Gary's figure "Two 12-note tori" pairs the neo-Riemannian Tonnetz T(3,4,5) with Lutz's A6(12), whose faces are the clusters {x,x+1,x+2} and the sus chords {x,x+2,x+7}. Its caption reads: semitone shift = translation vs glide reflection. Every claim in the figure was verified (development, n = 12):
- both are (12, 36, 24) tori with every vertex of degree 6;
- the shift preserves orientation in T(3,4,5) and reverses it in A6(12);
- the two tori are not isomorphic.

**Prior art.** A6(n), with generators [0,1,2] and [0,2,(n+2)/2], is from F. H. Lutz, arXiv:1001.2779, §3.1. That source states A6(8+4r) is a torus and A6(10+4r) a Klein bottle.

## Results (n = 16, 20, 24, 28, 32, 36, 40)
| # | prediction (prior) | result |
|---|---|---|
| G0 | A6(12) reproduces development: glide, \|Aut\| = 144, no order-12 translation | **PASS** |
| G1 | positive control, Tonnetz: translation, \|Aut\| = 24, 4 order-12 translations | **PASS** |
| G2 | A6(10), A6(14) non-orientable, χ = 0 | **PASS** |
| P1 | orientable torus, degree 6 (95%) | **PASS** (Lutz's theorem confirmed) |
| P2 | shift x → x+1 is a glide in every A6(n) (80%) | **PASS** |
| P3 | no order-n translation (50%) | **FAIL** at n = 16, 24, 32, 40 |
| P4 | no non-face 3-cycle (85%) | **PASS** |
| P5 | \|Aut\| = 4n (50%) | **PASS** (64, 80, …, 160) |

**4 of 5 passed. P3's failure stands.**

## What the failure shows (development, after looking, not graded)
- **The split is exactly mod 8.**
  - n ≡ 4 (mod 8) (12, 20, 28, 36, and 44, 52, 60 checked beyond the frozen range): **no** order-n translation. The translation group is ℤ₂ × ℤ_{n/2}, so the cyclic labelling can only act as a glide, and A6(n) is not a generalised Tonnetz.
  - n ≡ 0 (mod 8) (16, 24, 32, 40, 48, 56, 64): exactly φ(n) order-n translations, so the translation group is ℤ_n.
- **For n ≡ 0 (mod 8), A6(n) is a Catanzaro Tonnetz in disguise:** relabelled along the translation it is **T(1, n/2 − 2, n/2 + 1)** for n = 16, 24, 32, 40. Here the semitone shift is a glide only because the labelling is not the Tonnetz labelling.
- **So 12 is special within the series**, though not uniquely: it is the smallest A6(8+4r) torus where the glide cannot be undone by relabelling. It is also the only regular member (\|Aut\| = 12n = 144, the map {3,6}₂,₂); every other member has \|Aut\| = 4n.
- **A likely mechanism, to be proved:** A6(n) = ℝ²/Λ with Λ = ⟨(n/2, 0), (s, 2)⟩ in hexagonal coordinates. The quotient is cyclic iff s is odd, so s ≡ n/4 (mod 2) would give the mod-8 rule. This is unproved and is lead E92.

## Record
- **Predictions added:** 4 passed, 1 failed (5 graded).
- **Record line:** the README line is reconciled to L4201; per lead R1, reconcile L4205–L4309 together.

## Summary
- **The figure's claims hold** at n = 12.
- **Across Lutz's series:**
  - the semitone shift is a glide in every A6(8+4r) tested;
  - \|Aut\| = 4n except at the regular n = 12;
  - there are no hollow triangles.
- **The pre-registered guess that A6(n) is never a Tonnetz failed.** It holds exactly when n ≡ 4 (mod 8). For n ≡ 0 (mod 8) the torus is T(1, n/2−2, n/2+1).

## Potential leads for future research
- **[E92 prove the mod-8 rule]** Write A6(n) as a hexagonal-lattice quotient, find the offset s as a function of n, and show the vertex group is ℤ_n iff 8 | n.
- **[E93 blind check of the relabelling law]** Pre-register A6(n) ≅ T(1, n/2−2, n/2+1) for n = 72, 80, 88 and A6(n) non-Tonnetz for n = 68, 76, 84.
- **[E94 musical reading at 12]** At 12-TET, the cluster/sus torus is the one 12-note complex in Lutz's census that no relabelling turns into a Tonnetz. Check whether Yust's two-set-class Tonnetze already cover it before writing any music-theory note.
