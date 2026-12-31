# 29 — E17x: complementary case with c ≡ 2 (mod 4): odd n never vanishes
*Gary NOMEREMORTAL Mason · DCF · 31 Dec 2026 · development, not graded, record unchanged*

## 1. Theorem (Lean: `mathlib/DCF_complementary_odd.lean`)
Let n > 1 be odd, c = 2h with h odd, and n ∣ q^h + 1 ("complementary", x = q^h ≡ −1). Then T = Σ_{k<c}(−1)^k r_k ≠ 0.

Proof. Since gcd(n,q) = 1, r_k ≠ 0 and r_k + r_{k+h} = n (`pair_sum`). As h is odd, (−1)^{k+h} = −(−1)^k, so T = Σ_{k<h}(−1)^k(2r_k − n) = 2U − n·Σ_{k<h}(−1)^k = 2U − n (h odd, `alt_sum_parity`). T = 0 would give n = 2U even. ∎
Lemmas `alt_sum_parity`, `pair_sum`, `T_ne_zero_complementary_odd`: standard axioms only, no `sorry`.

Consequence for the 2-adic type: for complementary c ≡ 2 mod 4, T = 2U − n, so T = 0 iff U = n/2, which needs n even; if 4 ∣ n the case never satisfies n ∣ M (data below), leaving only 2 ∥ n.

## 2. Data [development; bases 2–30, n = 3…3000, a ≤ 6, complementary with c ≡ 2 mod 4]
| 2-adic type of n | n ∣ M ? | cases | vanish |
|---|---|---|---|
| odd | yes | 11,973 | **0** (theorem) |
| odd | no | 4,054 | 0 |
| 2 ∥ n | yes | 3,044 | 1,026 (0.337) |
| 2 ∥ n | no | 1,126 | 0 |
| 4 ∣ n | yes | 0 | – |
| 4 ∣ n | no | 930 | 0 |

(Note: my earlier table in this session, which called mod-2 signs "+", mis-filed 2·p cases as split; the correct bookkeeping is above.) Complementary with c ≡ 0 mod 4 always vanishes (note 21/25), so in the complementary class vanishing is decided by c mod 4 plus, only for 2 ∥ n and c ≡ 2, the condition U = n/2.

For split cases (x ≡ +1 mod some prime powers, −1 mod others) the vanishing share by number of prime-power factors, among n ∣ M, n ≥ 400 (bases 2–16): 2 factors 0.32 (c ≡ 0) / 0.33 (c ≡ 2); 3 factors 0.38 / 0.36; 4 factors 0.40 / 0.45. Not a clean rule.

## Summary
For odd n, the complementary class vanishes exactly when c ≡ 0 mod 4 (c ≡ 0: always; c ≡ 2: never, proved in Lean). The only complementary vanishings with c ≡ 2 are 2 ∥ n cases, about a third of those with n ∣ M. The split class remains unexplained, with vanishing share 0.32–0.45 rising slowly with the number of prime factors.

## Potential leads for future research
- **[E17z 2∥n, c≡2]** characterise U = Σ_{k<h}(−1)^k r_k = n/2 for n = 2m (m odd); the sum depends only on q mod m, so reduce to odd m and check whether it is a class-number-type quantity.
- **[E17s Split structure]** for n = d·e coprime with x ≡ −1 mod d, +1 mod e, express T through CRT-twisted sums; the pairing divisibility (d ∣ T or e ∣ T) is proved, the vanishing is the product condition.
- **[E17v Blind round]** L4321 on n = 3001–5000: predict (i) no vanishing for odd n complementary with c ≡ 2 (theorem, gate), (ii) split share per factor count in [0.25, 0.50].
- **[E17r / E17p]** sign asymmetry; 2-adic recursion.
