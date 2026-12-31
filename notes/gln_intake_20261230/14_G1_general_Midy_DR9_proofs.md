# 14 · Leads G-1a / G-1b' : General Proofs of Midy (even period) and Digital Root 9

**Author:** Gary NOMEREMORTAL Mason · DCF · 31 December 2026 (session of 30 Dec) · **development, not graded; not a round; record unchanged**

## Result [VERIFIED by the Lean kernel]
`lean/mathlib/DCF_Midy_DR9_general.lean` (Lean 4.34.1, Mathlib v4.34.1; `#print axioms` shows only propext, Classical.choice, Quot.sound for all three theorems; no `sorry`):
1. **`key_identity`.** If p > 1 and 10^T ≡ 1 (mod p), then p·S = 9·R, where S is the sum of the first T decimal digits of 1/p and R is the sum of the T remainders 10^k mod p.
2. **`DR9`.** If moreover T > 0 and 3 ∤ p, then S > 0 and 9 ∣ S, so the digital root of S is 9. This holds for **every** such p and every multiple T of the period, with no primality hypothesis, so it covers every prime p > 5 (and p = 7, 11, 13, …). It removes the "up to 400" limit of the finite check (`DCF_DR9_finite.lean`).
3. **`midy_even`.** For p prime, m > 0, 10^(2m) ≡ 1 and 10^m ≢ 1 (mod p): S = 9m, i.e. 2S = 9T. It is Midy's theorem for even period, proved from 10^m ≡ −1 in ZMod p and the digit pairing d_k + d_{k+m} = 9.

## What this settles and does not settle
- Settles for all primes: the earlier "framework prime has digital root 9" selection rule selects nothing (every prime > 5 has DR(S_p) = 9). The finite checks of 30 Dec are now superseded by a general proof.
- Does not cover: p = 3 (S(1/3) = 3, digital root 3, excluded by `3 ∤ p`); odd-period digit sums (no closed form exists; the null test found them statistically indistinguishable from random digits); non-prime moduli for Midy (the even-period rule fails for composites in general; not formalised).
- The statement says "digital root 9" as "S > 0 and 9 ∣ S"; the equivalence with iterating digit sums is standard (Mathlib `Nat.modEq_nine_digits_sum` gives the mod-9 half) but I did not formalise the iteration.

## Summary
Two earlier hand proofs (digit-sum identity and Midy even period) are now machine-checked in general, using the same Mathlib revision the `gln` repository pins. The Mathlib cache is reachable from this workspace.

## Potential leads for future research
- **[G-1c Triality in Lean]** state and prove the A₂ colouring theorem (Λ ⊆ root lattice ⇔ 3-colourable torus) with Mathlib lattices; needs a careful formal definition of the Tonnetz torus first.
- **[G-1d Weyl-vector facts]** prove |ρ|² = n(n²−1)/12 in general (induction on n with `ring`), and ρ ∈ root lattice ⇔ n odd.
- **[G-1e Master weighted-digit-sum law]** formalise the L4185 master congruence (which contains Midy, Martin and casting out nines) the same way.
- **[G-1f Odd period]** formalise the exact relation n·S = T·(bᵃ+1) of L4189.
