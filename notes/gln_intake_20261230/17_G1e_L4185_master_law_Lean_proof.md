# 17 · Lead G-1e: The L4185 Master Law, Machine-Checked in General

**Author:** Gary NOMEREMORTAL Mason · DCF · 31 December 2026 · development, not graded; not a round; record unchanged

## Result [VERIFIED by the Lean kernel; Lean 4.34.1 + Mathlib v4.34.1; standard axioms only; no `sorry`]
`lean/mathlib/DCF_master_law.lean`. Let R be the repetend integer of 1/n over L digits in base b (n·R + 1 = b^L) and D(x) = `Nat.ofDigits x (Nat.digits b R)` (D(b) = R).
- **`master_law`:** if b^L ≡ 1 (mod m), gcd(m, n) = 1 and b ≡ x (mod m), then m ∣ D(x). Proof: n·R ≡ 0 (mod m), coprimality gives m ∣ R, and D(b) ≡ D(x) (mod m) by Mathlib's `ofDigits` congruence.
- **`alt_digit_sum`:** x = −1, m = b+1 (b^L ≡ 1 mod b+1 iff L even): the alternating digit sum of the repetend is divisible by b+1. Example checked in the file: 1/7, R = 142857, alternating sum 7−5+8−2+4−1 = 11.
This is the statement of `rounds/L4185_report.md` (§1, "[P][B]"; blind 3 of 3), now for all n, bases and moduli.

## Scope
- Formalised: the divisibility law at an arbitrary integer evaluation point x, and the x = −1 corollary. Not separately formalised: the block versions (x = ±1 on a-blocks, i.e. replacing b by bᵃ, are instances of the same theorem with b := bᵃ and a re-blocked digit list), the root-of-unity / DFT version, and the 7 and 13 weighted-sum tricks (x = 3, −3 with m = 7, 13, also instances).
- The L4189 exact identity is in file 16; the two share the telescoping idea but are proved separately.

## Summary
The master law that unified the project's digit-sum rules is now a short machine-checked theorem; every listed rule is an instance of it.

## Potential leads for future research
- **[G-1j Instances] DONE (31 Dec):** `mathlib/DCF_master_law_1001.lean` states the x = 3 (m = 7), x = −1 (m = 11) and x = −3 (m = 13) corollaries, with the 1/19 check.
- **[G-1h]** T as a Gauss or Jacobi sum for prime n (lead E17).
- **[G-1i / G-1c]** Tonnetz torus definition, then triality.
