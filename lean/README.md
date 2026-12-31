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

## `mathlib/` — general theorems (30 Dec 2026, added later the same day)
`mathlib/DCF_Midy_DR9_general.lean`, Lean 4.34.1 + Mathlib v4.34.1 (commit `d13f23b7…`, the same Mathlib revision that `constantterm/gln` pins). Check with `cd lean/mathlib && lake update && lake env lean DCF_Midy_DR9_general.lean` (`lake update` fetches the Mathlib cache; the file prints three `#print axioms` lines and no errors). Definitions: `rr p k = 10^k mod p`, `dd p k = 10·rr p k / p` (the k-th digit of 1/p), `SS p T` = sum of the first T digits.

| theorem | statement (all hypotheses explicit) | axioms |
|---|---|---|
| `key_identity` | p > 1 and 10^T ≡ 1 (mod p) ⇒ p·S = 9·Σ_{k<T} rr p k | propext, Classical.choice, Quot.sound |
| `DR9` | p > 1, 3 ∤ p, T > 0, 10^T ≡ 1 (mod p) ⇒ S > 0 and 9 ∣ S (digital root 9) | same |
| `midy_even` | p prime, m > 0, 10^(2m) ≡ 1, 10^m ≢ 1 (mod p) ⇒ S(2m) = 9m, i.e. 2S = 9T | same |

No `sorry`, no `native_decide`. Three `example`s tie the definitions to the finite cases (S(1/7) = 27 over period 6; S(1/37) = 9 over 3; S(1/163) = 360 over 81) and specialise the theorems. `DR9` does not need p prime; it is stated for any modulus p > 1 not divisible by 3.
Proof idea: `10·r_k = p·d_k + r_{k+1}`; summing over a full period telescopes (r_T = r_0 = 1) to `p·S = 9·Σ r_k`; since gcd(p,9) = 1, 9 ∣ S. For `midy_even`, 10^m ≡ −1 so r_k + r_{k+m} = p and d_k + d_{k+m} = 9.

**`mathlib/DCF_weyl_vector_general.lean`** (same toolchain, standard axioms only, no `sorry`): for A_{n−1} = GL_n with doubled Weyl-vector coordinates 2ρ_i = n−1−2i, `strange_formula` proves 3·Σ(n−1−2i)² = n(n²−1) for **all** n (so |ρ|² = n(n²−1)/12, the quantity behind the (n³−n)/24 bound in `constantterm/gln`); `rho_in_root_lattice_iff` proves ρ has integer coordinates iff n is odd (n ≥ 1); `rho_sum_zero` proves the coordinates sum to 0. This replaces the finite n ≤ 40 check in `DCF_rho_strange_finite.lean`.

**`mathlib/DCF_alt_block_identity.lean`** (same toolchain, standard axioms only, no `sorry`): the **L4189 identity** for all n, base blocks and periods. With q = bᵃ, r_k = q^k mod n and B_k = ⌊q·r_k/n⌋ (the k-th a-digit block of 1/n in base b), S = Σ_{k<c}(−1)^k B_k and T = Σ_{k<c}(−1)^k r_k: for 1 < n, c even and q^c ≡ 1 (mod n), `alt_block_identity` proves **n·S = T·(q+1)**, and `alt_S_zero_iff` proves **S = 0 ⇔ T = 0**. The proof is the telescoping B_k = (q·r_k − r_{k+1})/n plus the identity Σ(−1)^k(r_{k+1}+r_k) = r_0 − (−1)^c r_c, which collapses for even c. One `example` checks n = 11, q = 10, c = 2 (S = T = −9).

**`mathlib/DCF_master_law.lean`** (same toolchain, standard axioms only, no `sorry`): the **L4185 master law** in general. R is the repetend integer of 1/n in base b over L digits (hypothesis n·R + 1 = b^L). `master_law`: if b^L ≡ 1 (mod m), gcd(m,n) = 1 and b ≡ x (mod m), then m divides the digit polynomial evaluated at x, `Nat.ofDigits x (Nat.digits b R)`. `alt_digit_sum` is the x = −1 case: for even L and gcd(b+1,n) = 1, b+1 divides the alternating digit sum of the repetend (the L4177 mod-11 rule). Examples: 1/7, R = 142857, alternating sum 11. The proof uses Mathlib's `Nat.ofDigits_zmodeq'` and `Nat.ofDigits_neg_one`.

**`mathlib/DCF_master_law_1001.lean`** (standalone: contains `master_law` again; standard axioms only, no `sorry`): the **1001 = 7·11·13 trick** as three corollaries of the master law, base 10: `trick7` (7 ∣ digit polynomial at x = 3 when 6 ∣ L), `trick11` (11 ∣ at x = −1 when L is even), `trick13` (13 ∣ at x = −3 when 6 ∣ L), each requiring n·R + 1 = 10^L and gcd(modulus, n) = 1. Checked on 1/19 (L = 18, R = 52631578947368421).

**Addition to `mathlib/DCF_alt_block_identity.lean` (31 Dec 2026):** `T_zero_two_odd_periods` and `S_zero_two_odd_periods` prove that if the period m of the block orbit is odd (q^m ≡ 1 mod n), then over two periods (c = 2m) both T and S vanish. Reason: r_{k+m} = r_k while (−1)^{k+m} = −(−1)^k.

**Addition to `mathlib/DCF_alt_block_identity.lean` (31 Dec 2026):** `T_dvd_of_half` proves the pairing divisibility: for c = 2h and m ∣ n with q^h ≡ (−1)^(h+1) (mod m), m divides T. (h even with q^h ≡ −1 gives the complementary factor d; h odd with q^h ≡ +1 gives the cofactor e.) Standard axioms only, no `sorry`.

**Addition to `mathlib/DCF_alt_block_identity.lean` (31 Dec 2026):** `T_mod_four`: if 4 ∣ n and q ≡ 3 (mod 4) then T ≡ c (mod 4) (every term (−1)^k r_k ≡ 1 mod 4). `T_ne_zero_of_c_two_mod_four`: if moreover c = 2h with h odd, then T ≠ 0 (T ≡ 2 mod 4). Standard axioms only, no `sorry`.

**Addition to `mathlib/DCF_alt_block_identity.lean` (31 Dec 2026):** `T_mod_gcd`: if m ∣ n and m ∣ q+1 then T ≡ c (mod m) (generalises `T_mod_four`). `T_zero_imp_dvd`: if T = 0 then every such m divides c, i.e. **gcd(n, bᵃ+1) ∣ c** is necessary for the alternating block sum to vanish. Standard axioms only, no `sorry`.

**Addition to `mathlib/DCF_alt_block_identity.lean` (31 Dec 2026, E17u):** `T_modEq_geom`, `geom_neg`, `T_zero_imp_n_dvd`: T ≡ Σ(−q)^k (mod n) and, for c even, T = 0 ⇒ n(q+1) ∣ q^c − 1. Standard axioms only, no `sorry`.

**New `mathlib/DCF_two_adic_pm1.lean` (31 Dec 2026, E17w):** `two_adic_pm1` (2^(e+1) ∣ 4k(k+1) ⇒ 2^e ∣ 2k ∨ 2^e ∣ 2k+2) and `odd_pm1` (odd prime p, p^e ∣ a(a+2) ⇒ p^e ∣ a ∨ p^e ∣ a+2). Standard axioms only, no `sorry`.

**New `mathlib/DCF_complementary_odd.lean` (31 Dec 2026, E17x):** `alt_sum_parity`, `pair_sum` (n ∣ q^h+1 ⇒ r_k + r_{k+h} = n), `T_ne_zero_complementary_odd` (n, h odd ⇒ T ≠ 0). Standard axioms only, no `sorry`.
