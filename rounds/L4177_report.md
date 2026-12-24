# DCF L4177: "382 in 1/47" is real but the monodromy link is a rounding artefact; the alternating digit sum of a reciprocal period is a theorem, and it explains the 11 in 1/7 exactly (blind 7 of 7)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 23 December 2026

**Pre-registration:** `PREREGISTERED_L4177_alternating_sums.txt`, SHA-256 `20ae717e…dbc2`, hashed, committed and pushed (`b95a017`) before anything for n > 300 was computed.
**Raw output:** `rounds_out/L4177_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4177_grade_output.txt`.

**Labels:** **[P]** proved · **[V]** verified this round · **[B]** passed blind · **[D]** description only · **[✗]** checked and false.

---

## Part 1 — "382 first appears in 1/47", and the monodromy

**Your position claim is correct [V].** 1/47 has period 46:
> 0212765957446808510638297872340425531914893617

**382 sits at position 21**, and **47 is its first host**: no smaller denominator's period contains it. Both checked exactly this round.

**The monodromy link does not survive [✗].** The Fibonacci anyon monodromy is −1/φ², and its digits are

> −0.**381966**011250105151795413165634…

The digit string is **381966**, not 382. "382" is what you get by rounding to three decimal places, and the rounding is where the match comes from. To be sure, I searched 1/47 for the real digits: **neither 3819 nor 381966 occurs anywhere in its period.**

This is the error class the project has retired several times before — p53's "53 kDa", the Ag/Au lattice difference "≈ α", the tetrahedral angle "109.47° = 109", the 260 nm photon that is four different digit strings in four different units. A rounded decimal of a dimensionless constant is not a digit string of it. The rule from the audit policy applies directly: compare integers to integers.

**The base rate kills the "first host" half too [V].** **43 of the 1,000 three-digit strings have 1/47 as their first host** — 042, 063, 085, 106, 127, 148, 170, 191, 212, 234, 276, 297, 319, 340, 361, **382**, 404, 425, 446, 468 and 23 more. That is not a coincidence either: 47 is one of the smallest full-reptend primes, so its 46-digit period sweeps up a large share of first occurrences (Corollary 6a of the handoff: hubs are simply the smallest full-reptend primes). Hosting 382 first is one of 43, not a distinction.

**What is real on each side, separately:**
- **φ genuinely is the Fibonacci anyon's quantum dimension**, and the monodromy genuinely is −1/φ² = −0.381966, matching the measured −0.39 ± 0.04 (Xu et al., *Nature Physics* 2024). Re-verified exactly in L4173.
- **47 genuinely is in the frozen anchor set**, genuinely is a first-occurrence hub, and genuinely is silver's atomic number.
- **The two facts do not touch.** There is no quantity in the anyon theory measured in units that would make 47 appear, and no step from a decimal expansion to a quantum dimension.

**Verdict: record the position fact (382 at 21 in 1/47, first host) in the catalogue, with its base rate of 43/1000 attached, and do not carry the monodromy reading forward.**

## Part 2 — The alternating digit sum: your 11 is a theorem

**Your observation.** For 1/7 = 0.(142857): −1 + 4 − 2 + 8 − 5 + 7 = **11**, and reversing gives **−11**.

**Convention, fixed here because it matters.** A(period) = Σᵢ (−1)ⁱ dᵢ over i = 1…L, the first digit carrying a minus sign, exactly as you wrote it. The opposite convention negates every value below.

### The four laws [P], all proved this round
**T1 (why 11 appears at all).** Write the repetend integer R = Σ dᵢ·10^(L−i) = (10^L − 1)/n. Mod 11, 10 ≡ −1, so R ≡ Σ dᵢ(−1)^(L−i) = (−1)^L·A. **For even L, A ≡ R (mod 11).** And L even makes 11 a divisor of 10^L − 1 = n·R, so if 11 ∤ n then 11 | R, hence:

> **If L is even and 11 ∤ n, then 11 divides A.** ∎

**T2 (why the reverse gives −11).** Position i of the reversed period was position L + 1 − i, whose sign is (−1)^(L+1−i) = −(−1)ⁱ when L is even. So **reversing the period negates A**, and so does rotating it by an odd number of places. ∎

**T3 (when A is exactly 0).** For a Midy period (dⱼ + d_{j+L/2} = 9) with **L ≡ 0 (mod 4)**, j and j + L/2 have the same parity, so each pair contributes (−1)ʲ·9, and L/2 of them being even, they cancel: **A = 0 exactly.** ∎

**T4 (why 1/7 gives ±11 and not 0).** For a Midy period with **L ≡ 2 (mod 4)**, j and j + L/2 have opposite parity, so each pair contributes (−1)ʲ(2dⱼ − 9), an **odd** number, and there are an odd number of pairs. So **A is odd**; with T1, **A is an odd multiple of 11, so |A| ≥ 11.** ∎

### Your 1/7, fully explained
L = 6, which is ≡ 2 (mod 4); the period is Midy; 11 ∤ 7. By T4, A is an odd multiple of 11, and since six digits cannot exceed 27 in absolute alternating sum, **A = ±11 is forced**. T2 then gives −11 for the reverse. Nothing is left over to explain.

**The other sevens, checked [V]:** 1/21 → 11, 1/49 → 11, 1/91 → 11, 1/133 → 11, 1/247 → 11. **1/77 → 7**, because 11 | 77 and T1 does not apply — that is the exception the law predicts.

### The blind test, n = 301…20000: **7 of 7**
| | prediction | result | verdict |
|---|---|---|---|
| **D1** | even L, 11 ∤ n ⇒ 11 \| A | 0 violations in 5,728 cases | **PASS** |
| **D2** | Midy, L ≡ 0 (mod 4) ⇒ A = 0 | 0 violations | **PASS** |
| **D3** | Midy, L ≡ 2 (mod 4) ⇒ A an odd multiple of 11 | 0 violations | **PASS** |
| **D4** | even L ⇒ reversal negates A | 0 violations | **PASS** |
| **D5** | sd of A/√L in [2.3, 3.4] | **2.683** (random-digit model: 2.872) | **PASS** |
| **D6** | share with \|A\| = 11 exactly, among Midy L ≡ 2 (mod 4) with L ≥ 100, below 0.25 | **0.126** over 1,154 cases | **PASS** |
| **D7** | share with A > 0, among Midy L ≡ 2 (mod 4), above 0.60 | **0.802** over 1,189 cases | **PASS** |

**What D5 means.** Once 11 | A is imposed, A behaves like a random signed digit sum: its spread is 2.68√L against the 2.872√L a random-digit model gives. **There is no further structure in the size of A.**

**What D6 means.** Your ±11 is a **short-period** phenomenon. At L ≥ 100 only 12.6% of the Midy L ≡ 2 cases still land on exactly ±11; the rest are ±33, ±55, ±77 and beyond, growing like √L.

### The one honest catch: A is not a property of the cyclic number [V]
**D7's positive bias is real but convention-dependent.** Rotating each period so that it starts at its first nonzero digit moves the share with A > 0 from about 0.52 to **0.37** (development, n < 300). Since rotating by one place negates A (T2), **the sign and the size of A depend on where you cut the cycle** — that is, on starting 1/n at the decimal point.

So the invariant content of the alternating sum is exactly:
- **11 | A** (T1) — invariant, since rotation only flips the sign;
- **A odd or even** (T4) — invariant;
- **A = 0** (T3) — invariant.

Everything else, including the ±11 versus ∓11 and the positive bias, is a statement about the chosen starting point, not about 142857 as a cyclic number.

## Part 3 — Project integration
**These go on the determined-quantities list** (audit policy clause 9), alongside period endings, midpoints, block sums and digit sums. From now on an alternating sum that is a multiple of 11, or that vanishes, is **determined, not found**, and must never be reported as a discovery or baselined as if it were one.

**It fits the existing theory cleanly.** The project already had the mod-9 digit sum (S ≡ 0 when gcd(n,9) = 1) and the Midy 9L/2 identity. **T1–T4 are the mod-11 companions**, coming from 10 ≡ −1 (mod 11) exactly as the digit-sum laws come from 10 ≡ 1 (mod 9). The two together say: **the digit sum is governed by 9, the alternating digit sum by 11, and both are forced.**

## Summary
- **"382 at position 21 of 1/47, first host" is correct**, and I have added its base rate: 43 of the 1,000 three-digit strings first appear there, because 47 is one of the smallest full-reptend primes.
- **The monodromy link fails.** −1/φ² is 0.**381966**…, not 0.382; "382" is the three-decimal rounding, and neither 3819 nor 381966 occurs anywhere in 1/47. This is the retired rounded-decimal error class.
- **Your alternating-sum observation is a theorem, in four parts**, all proved and then confirmed blind with 0 violations over 5,728 periods: 11 divides A whenever the period length is even and 11 ∤ n; reversing negates A; a Midy period with L ≡ 0 (mod 4) gives A = 0 exactly; one with L ≡ 2 (mod 4) gives an odd multiple of 11. **1/7 is forced to ±11.**
- **Two forecasts also held:** the size of A is otherwise random (spread 2.68√L), and ±11 exactly is a short-period effect, surviving in only 12.6% of long Midy periods.
- **The catch:** the sign and size of A change if you start the cycle elsewhere, so only "11 divides A", "A is odd" and "A = 0" are properties of the number itself.

## Potential leads for future research
- **[E1 the 11-companion note]** Write the mod-11 laws up beside the mod-9 digit-sum laws as one short section: "the digit sum is governed by 9, the alternating sum by 11". Low novelty (both follow from 10 ≡ ∓1), high clarity, and it belongs in the decimal-periods manuscript.
- **[E2 base-b generalisation]** In base b, the alternating sum is governed by b + 1, the plain digit sum by b − 1. Check that T1–T4 carry over with 11 → b + 1 and 9 → b − 1; base 16 should give 17. Cheap, and it would make the note base-general like the rest of the catalogue.
- **[E3 block sums mod 11]** Martin's theorem gives block sums that are multiples of 10^a − 1. Is there a mod-11 companion for alternating **block** sums (pairs, triples)? Pre-register before computing.
- **[E4 the starting-point bias]** The A > 0 share is 0.80 as the period is written and 0.37 after rotating past the leading zeros. Characterise exactly which rotation the decimal point picks, as a function of n. This is the only genuinely unexplained thing the round turned up.
- **[E5 catalogue entry]** Record "382 first occurs in 1/47 at position 21" with its 43/1000 base rate, and record the monodromy reading as retired.
- **[E6 determined list]** Add T1–T4 to the determined-quantities list in H2 and in the master formulas.
- **[Record reconcile]** L4153 through L4177 are still outside the README's 720 / 1,001 line, with L4141, L4145 and L4149 open. Your call.
