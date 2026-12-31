# 20 · Lead E17f: Odd Period Doubled Gives S = T = 0 (Proved in Lean)

**Author:** Gary NOMEREMORTAL Mason · DCF · 31 December 2026 · development, not graded; not a round; record unchanged

## Result [VERIFIED by the Lean kernel; standard axioms only; no `sorry`]
`lean/mathlib/DCF_alt_block_identity.lean`, new theorems: if the remainder orbit r_k = q^k mod n has odd period m (q^m ≡ 1 mod n, n > 1), then over two periods c = 2m (so the L4189 identity applies):
- `T_zero_two_odd_periods`: T = Σ_{k<2m}(−1)^k r_k = 0;
- `S_zero_two_odd_periods`: S = Σ_{k<2m}(−1)^k B_k = 0.
Proof: r_{k+m} = r_k and (−1)^{k+m} = −(−1)^k for odd m, so the second period cancels the first; S = 0 then follows from `alt_S_zero_iff`.

## Consequences
- This was the E17f idea ("use c = 2m for odd m so L4189 applies") and it turns out to be **trivial**: the doubled-period alternating sum carries no information. The informative object for odd m is the single-period sum, which has no L4189 identity and (note 19) no simple class-number relation.
- It explains the sign structure seen earlier: S ≠ 0 needs even *minimal* period, and for full-reptend primes (even period p−1) S = −(b+1)·h(−p) for p ≡ 3 (mod 4) (note 18).
- **Correction (31 Dec, after checking the L4189 harness):** an earlier draft of this note said part of the 27% vanishing share might be forced by odd periods. That is wrong. In the L4189 cases the block length a divides the period L, so the block orbit has period exactly c = L/a, and c was required to be even; no odd-period case is in that data. See note 21 for the actual split of the vanishing cases.

## Summary
Two odd periods always cancel in the alternating block sum; proved for all n, q, m.

## Potential leads for future research
- **[E17h] DONE:** see note 21 (the vanishing split by c mod 4 and complementation).
- **[E17e]** Girstmair's frequency formulas for the index-2 case.
- **[G-1i / G-1c]** formal Tonnetz torus, then triality.
