# 16 · Lead G-1f: The L4189 Alternating-Block Identity, Machine-Checked in General

**Author:** Gary NOMEREMORTAL Mason · DCF · 31 December 2026 · development, not graded; not a round; record unchanged

## Result [VERIFIED by the Lean kernel; Lean 4.34.1 + Mathlib v4.34.1; standard axioms only; no `sorry`]
`lean/mathlib/DCF_alt_block_identity.lean`: for 1 < n, c even, q = bᵃ with q^c ≡ 1 (mod n), r_k = q^k mod n, B_k = ⌊q·r_k/n⌋:
- **`alt_block_identity`:** n·S = T·(q+1), with S = Σ_{k<c}(−1)^k B_k and T = Σ_{k<c}(−1)^k r_k.
- **`alt_S_zero_iff`:** S = 0 ⇔ T = 0.
This is exactly the identity of `rounds/L4189_report.md` (previously "[P][B]": proved by hand and blind 6 of 6 on 20,668 cases), now machine-checked for **all** n, bases and block sizes, not a sampled range. It covers every base b because only q = bᵃ enters; the correspondence of B_k with "the k-th a-digit block of 1/n in base b" is the definition of the long-division step and is stated in the file's header, not itself formalised as a digit-string statement.

## Consequences
- L4181's divisibility rule (q+1 divides n·S) follows in one line; S ≡ 0 mod (q+1) when gcd(n, q+1) = 1.
- The vanishing of an alternating block sum is a property of the remainder orbit (T = 0), as L4189 found; Midy complementation is the special case.
- Nothing new empirically: the Lean proof agrees with the 20,668-case blind result with zero violations expected, and I did not re-run those cases.

## Summary
The L4189 identity and its vanishing criterion are now machine-proved in full generality.

## Potential leads for future research
- **[G-1e Master law L4185]** formalise the master weighted-digit-sum congruence (contains Midy, Martin, casting out nines) in the same style.
- **[G-1h T as a character sum]** lead E17: T = Σ(−1)^k(q^k mod n); relate to a Gauss/Jacobi sum for prime n (needs a number-theory formalisation; not started).
- **[G-1i Tonnetz torus definition]** prerequisite for the triality theorem (G-1c).
