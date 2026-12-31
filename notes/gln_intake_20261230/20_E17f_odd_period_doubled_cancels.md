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
- Part of the "S = 0 in about 27% of cases" statistic of L4189 is therefore forced when the block period is odd and the range includes doubled periods; I did not recompute that statistic.

## Summary
Two odd periods always cancel in the alternating block sum; proved for all n, q, m.

## Potential leads for future research
- **[E17h L4189 share]** check how much of the L4189 vanishing share (0.2746) is explained by odd minimal block periods; recompute from `rounds_out/L4189_tool_output.txt`.
- **[E17e]** Girstmair's frequency formulas for the index-2 case.
- **[G-1i / G-1c]** formal Tonnetz torus, then triality.
