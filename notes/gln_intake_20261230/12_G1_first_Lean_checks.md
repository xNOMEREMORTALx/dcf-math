# 12 · Leads G-1 / G-3a: First Lean-Checked DCF Facts (finite instances)

**Author:** Gary NOMEREMORTAL Mason · DCF · 30 December 2026
**Status:** development, **not graded**; nothing enters the 720/1,001 record; no commit or push made.

## 1. What was done
I installed `elan` (official installer from the leanprover GitHub) and **Lean 4.34.1** (the same version `constantterm/gln` pins) in this workspace, with no Mathlib. Two core-Lean files compile with no errors and no `sorry`:

| file | statement checked by the kernel (`decide`) |
|---|---|
| `DCF_Midy_finite_instances.lean` | For p = 7, 11, 13, 17, 19: the order of 10 mod p and the digit sum of one period are (6,27), (2,9), (6,27), (16,72), (18,81). And for **all 14 primes 7 ≤ p < 60** with even period, 2·S = 9·T (Midy). |
| `DCF_rho_strange_finite.lean` | For n = 0…40: 3·Σ_{i<n}(n−1−2i)² = n(n²−1), i.e. 4|ρ|² = n(n²−1)/3 for A_{n−1}. |

SHA-256 (as compiled): `DCF_Midy_finite_instances.lean` = `ed863e41b97ae2981f787e0f3ee349dd88c8ab9195f59a05a180678ac97598ed`; `DCF_rho_strange_finite.lean` = `fa8982f297aae8005afe15a625a07bfcdd3a2cfa0f635fb2fbfa3665eda92bea`.

## 2. Checks that the proofs are not vacuous
- `#eval primes` returned [7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]; per-prime (T, S) values include (22, 99), (28, 126), (46, 207), (58, 261), all with 2S = 9T, while odd-period primes are skipped by design: 31 (15, 54), 37 (3, 9), 41 (5, 18), 43 (21, 90), 53 (13, 63).
- A deliberately false statement `digitSum 7 6 = 28` was **rejected** by `decide`, so the checker really evaluates.

## 3. Limits
- These are finite instances, not general theorems. A proof for all primes needs Mathlib (number theory, `ZMod`, orders) and a Mathlib build or cache; I did not attempt it and did not test whether the Mathlib cache is reachable from here.
- 37 appears with period 3 and digit sum 9: this is the DCF-flavoured instance of Midy at odd period, not covered by the even rule (see the earlier odd-period null report).
- The Midy `primes` list uses trial division and starts at 7, so 2, 3, 5 are excluded by construction.

## Summary
Lean 4.34.1 now runs here. Midy's even-period digit-sum rule is kernel-checked for every prime from 7 to 59 and the strange-formula identity for n ≤ 40. These are finite checks only.

## Potential leads for future research
- **[G-1a General Midy]** Prove S = 9T/2 for all primes with even period in Lean with Mathlib (try `lake exe cache get` with a pinned Mathlib; may be blocked by the network allowlist).
- **[G-1b DR(S_p)=9]** State and kernel-check digital root 9 for every prime p > 5 up to a large bound; then prove generally.
- **[G-1c Triality]** Encode the A_k colouring statement for k=2 in Lean (finite lattices).
- **[G-1d Ledger]** Hash both Lean files into LEDGER.md once you approve a ledger row.
