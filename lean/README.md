# lean/ — kernel-checked finite instances of DCF facts
### Gary NOMEREMORTAL Mason · 30 December 2026 · **development, not graded; not a round; the pre-registration record is unchanged**

Toolchain: Lean 4.34.1 (`leanprover/lean4:v4.34.1`, the version `constantterm/gln` pins), **core only, no Mathlib**. Check each file with `lean FILE.lean`; no output means every theorem was accepted by the kernel (`decide`). No `sorry`, no `native_decide`, no axioms.

| file | statement | scope |
|---|---|---|
| `DCF_Midy_finite_instances.lean` | one-period digit sum S and period T of 1/p: (T,S) = (6,27), (2,9), (6,27), (16,72), (18,81) for p = 7, 11, 13, 17, 19; and 2S = 9T for every prime 7 ≤ p < 60 with even period (Midy) | finite |
| `DCF_rho_strange_finite.lean` | 3·Σ_{i<n}(n−1−2i)² = n(n²−1), i.e. 4\|ρ\|² for A_{n−1} (strange formula), n = 0…40 | finite |
| `DCF_DR9_finite.lean` | digit sum S_p > 0 and 9 ∣ S_p (digital root 9) for **all 75 primes 7 ≤ p < 400**, odd or even period; also (S,T) = (27,6) for 7, (9,3) for 37, (360,81) for 163; computed by long division, no exponentiation | finite |

**Non-vacuity checks run:** a deliberately false statement in `Midy` (digit sum of 1/7 = 28) and a variant of `DR9` with `% 9 == 1` were each rejected by the kernel; the prime list for `DR9` has length 75 (π(400) − 3).

**Limits.** These are finite checks, not general theorems. General Midy / DR = 9 for all primes needs Mathlib (orders in ZMod, etc.); not attempted, and whether the Mathlib cache is reachable from the workspace is untested. The Midy file's prime list starts at 7 by construction.

`SHA256SUMS` lists the hashes of the three files as committed.
