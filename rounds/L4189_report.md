# DCF L4189: the alternating block sum has an exact closed form — n·S = T·(bᵃ+1) — which replaces L4181's divisibility statement, decides exactly when S vanishes, and shows Midy complementation explains fewer than half the vanishings (blind 6 of 6); plus the master law confirmed in bases 2–16 and the literature verdict on [E11]
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 24 December 2026

**Pre-registration:** `PREREGISTERED_L4189_identity.txt`, SHA-256 `1c42c393…f7e4`, hashed, committed and pushed before the blind range was computed.
**Raw output:** `rounds_out/L4189_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4189_grade_output.txt`.

**Leads closed:** **[E11]** literature check · **[E8]** when does S vanish · **[E13]** base-16 check. **Lead opened:** the collision register **[E14]**, written as `notes/DCF_collision_register_20261224.md`.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. The identity [P][B]
Let r_k = bᵃᵏ mod n be the remainder after ak digits. The block B_k telescopes as **B_k = (r_k·bᵃ − r_{k+1})/n**. Summing with alternating signs, and using r_c = r_0 = 1 when c is even so the boundary terms cancel:

> **n · S = T · (bᵃ + 1)**, where **S = Σ(−1)ᵏB_k** and **T = Σ(−1)ᵏ(bᵃᵏ mod n)**, for c = L/a even. ∎

**This is strictly stronger than L4181.** That round proved a *divisibility* statement; this gives the **exact value**. L4181 falls out in one step: bᵃ+1 divides n·S, so it divides S whenever gcd(n, bᵃ+1) = 1 — and the blind run confirms the two never disagree. **The whole of L4181 is a corollary of a two-line telescoping argument.**

**And it answers the question divisibility could not:**

> **S = 0 if and only if T = 0**, since bᵃ + 1 > 0.

The vanishing of an alternating block sum is not a property of the digits at all. **It is the vanishing of the alternating sum of the remainder orbit** — the same orbit r_k = bᵏ mod n that drives everything else in the catalogue.

| | prediction | result | verdict |
|---|---|---|---|
| **K1** | n·S = T·(bᵃ+1) in every blind case | **0 violations in 20,668 cases** | **PASS** |
| **K2** | S = 0 ⟺ T = 0 | **0 disagreements** | **PASS** |
| **K3** | the L4185 master law holds in bases 2–16, not just 10 | **0 violations in 21,467 cases** | **PASS** |
| **K4** | share with S = 0 in [0.20, 0.42] | **0.2746** over 20,668 | **PASS** |
| **K5** | Midy complementation explains only [0.35, 0.68] of vanishings | **0.4410** of 5,676 | **PASS** |
| **K6** | the identity reproduces L4181 with no disagreement | **0 violations** | **PASS** |

**6 of 6.** Bases 2–16, n = 400…1500, block sizes a = 1…6.

## 2. The result that matters: complementation is not the explanation [P][B]
The classical reason an alternating block sum vanishes is **Midy complementation** — when c ≡ 0 (mod 4) and n divides b^(L/2) + 1, the blocks pair as B_k + B_{k+c/2} = bᵃ − 1, the signs match across the pairing, and S collapses to zero term by term. That was the only sufficient condition I had going into this round.

**It accounts for 44.1% of the vanishing cases. The other 55.9% vanish for a different reason.** 5,676 blind cases gave S = 0; only 2,503 of them are complementary. **The remaining 3,173 are cases where the remainder orbit's alternating sum cancels without the period being self-complementary at all** — the cancellation is arithmetic in the orbit, not symmetric in the digits.

**That is the useful finding here.** The project's standing intuition — that a vanishing sum means a symmetric period — is **wrong more often than it is right**. The T criterion is the correct statement, and the symmetric case is a special one.

## 3. [E13] closed: the laws are base-general [B]
The L4185 master law was blind-tested only in base 10. It now holds in **every base from 2 to 16**: 21,467 cases, 0 violations, across moduli 3, 7, 11, 13, 17, 19, 23, 37, 41, 73, 101, 137. **Nothing in the family is a base-10 artefact except the particular numbers.** In base 16 the alternating law reads 17; in base 2 it reads 3. The 11 is base 10's.

## 4. [E11] closed: the literature verdict [L]
I traced the Midy generalisation literature to its current frontier. **Ginsberg (2004) → Gupta–Sury (2005) → Lewittes (2007) and Martin (2007) → Tripathi (2021)**, the last of which explicitly subsumes or generalises the others.

- **All of it concerns the PLAIN block sum**, S(a, n; ℓ, b) = B₁ + … + B_b, and its divisibility by 10^ℓ − 1.
- **10^ℓ + 1 does appear throughout — but only as a divisor condition on n**, never as a modulus dividing a signed sum. Tripathi's Theorem 2 ("if n divides 10^(bℓ/2) + 1 then S = (b/2)(10^ℓ − 1)"), Theorem 4 (g = gcd(n, 10^ℓ+1)) and Theorem 5 are all of this shape.
- **No paper in the chain considers an alternating or signed block sum of the period.**

**So the honest verdict is split, and it should be recorded that way:**
- The **divisibility rule** side is completely classical — "a number is divisible by 11 iff its alternating digit sum is", and the alternating-3-block rule for 7, are in every elementary text. **Nothing in L4177's mod-11 observation is new as a divisibility fact.** **[✗ novelty]**
- The **Midy side** — that the *period of 1/n* has a forced alternating block sum, that it is a multiple of bᵃ+1, and that it vanishes in about 27% of cases — is **not in this literature**. **[L, absent]**
- The **identity n·S = T·(bᵃ+1)** goes further than either: it is not a congruence but an exact value, and it is what decides the vanishing. **This is the part worth writing up.**

I am not claiming priority. A result this short, in a field with a 190-year literature, is likely to be somewhere — and the two surveys I could reach do not have it. **The value of the note is the unification and the vanishing criterion, not novelty.**

## Summary
- **An exact identity replaces last round's divisibility theorem.** n·S = T·(bᵃ+1), where T is the alternating sum of the remainder orbit bᵃᵏ mod n. **L4181 is a corollary of it.** Blind: 0 violations in 20,668 cases across bases 2–16.
- **It decides exactly when the sum vanishes: S = 0 ⟺ T = 0.** Vanishing is a property of the remainder orbit, not of the digits.
- **Midy complementation explains only 44% of vanishings** — 2,503 of 5,676 blind cases. The intuition that a zero sum means a symmetric period is wrong more often than right.
- **[E13] closed:** the master law is base-general — 0 violations in 21,467 cases across bases 2–16. The 11 is base 10's accident, as predicted.
- **[E11] closed, with a split verdict:** the alternating *divisibility rule* is elementary and classical; the alternating *Midy theorem* is absent from the Ginsberg → Gupta–Sury → Lewittes → Martin → Tripathi chain, all of which treat only plain block sums and use 10^ℓ+1 solely as a condition on n. The identity is the part with content.
- **[E14] done:** the collision register is written, with four entries.

## Potential leads for future research
- **[E15 characterise T = 0]** The real open question now. 55.9% of vanishings are non-complementary, so there is a second mechanism in the remainder orbit and I have no description of it. Start by factoring n for the non-complementary vanishing cases and looking at ord_n(bᵃ) against c — pre-register a criterion before testing.
- **[E16 the note]** Write the short note around the **identity**, not the divisibility rule: Martin's plain-sum theorem as prior art, the identity as the signed companion, the vanishing criterion as the payoff. State plainly that the divisibility rule itself is classical.
- **[E17 T and the orbit]** T = Σ(−1)ᵏ(bᵃᵏ mod n) is a character-like sum over a cyclic orbit. Check whether it relates to a Gauss or Jacobi sum, which would connect this directly to the Fourier theorem of L1054.
- **[E4 carried]** The L4177 starting-point bias (A > 0 share 0.80 as cut vs 0.37 rotated) — the identity may now explain it, since rotating changes which r_k starts the alternating sum.
- **[A6, A7, A8, T2 carried]** Even-n Tonnetz over-count; the OEIS lookups by hand; the nanotorus catalogue.
- **[Record reconcile]** L4153 through L4189 sit outside the README's 720 / 1,001 line, with L4141, L4145 and L4149 open.

## Sources
- Tripathi, A. (2021). Extensions of Midy's theorem for periodic decimals. *Integers* 21, #A26.
- Lewittes, J. (2007). Midy's theorem for periodic decimals. *Integers* 7, #A02 (arXiv:math/0605182).
- Martin, H. W. (2007). Generalizations of Midy's theorem on repeating decimals. *Integers* 7, #A03.
- Gupta, A. and Sury, B. (2005). Decimal expansion of 1/p and subgroup sums. *Integers* 5, #A19.
