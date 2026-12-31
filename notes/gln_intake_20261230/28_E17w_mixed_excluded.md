# 28 — E17w: "mixed" is impossible once n ∣ (q^c−1)/(q+1)
*Gary NOMEREMORTAL Mason · DCF · 31 Dec 2026 · development, not graded, record unchanged*

## 1. Claim
Let c be even, x = q^{c/2}, M = (q^c−1)/(q+1), and suppose n ∣ M (the E17u necessary condition for T = 0). Then for **every** prime power p^e ∥ n, x ≡ ±1 (mod p^e); i.e. no "mixed" structure (note 21/22, L4317 class) can occur. So the L4317 empirical result "mixed never vanishes" is a theorem.

## 2. Proof
Since M(q+1) = q^c − 1 = (x−1)(x+1), n ∣ M gives n(q+1) ∣ (x−1)(x+1).
- **p odd.** p^e ∣ (x−1)(x+1) and p cannot divide both factors (their difference is 2), so p^e divides one of them. Lean: `odd_pm1` (a = x−1).
- **p = 2.** Then n is even and q is odd (q^c ≡ 1 mod n), so 2 ∣ q+1 and 2^(e+1) ∣ x²−1. Write x = 2k+1: 2^(e+1) ∣ 4k(k+1), and k, k+1 are coprime, so 2^(e−1) divides k or k+1, i.e. 2^e ∣ x−1 or 2^e ∣ x+1. Lean: `two_adic_pm1`.
(Without the extra factor q+1, 2-adic "mixed" is genuinely possible: x ≡ 1 + 2^(e−1) mod 2^e. It is the **only** source of mixed structure, since odd prime powers always satisfy x ≡ ±1 whenever q^c ≡ 1.)

Both Lean lemmas: axioms propext, Classical.choice, Quot.sound; no `sorry` (`mathlib/DCF_two_adic_pm1.lean`). The assembly over prime powers (CRT) is stated in prose here, not formalised.

## 3. Data [bases 2–30, n ≤ 4000, a ≤ 6, all even-c cases with n ∣ M]
Prime-power checks: odd 184,091, **0** with x ≢ ±1; p = 2 27,955, **0** counterexamples.

## Summary
The L4317 "mixed never vanishes" class is explained: mixed structure is purely 2-adic, and the factor q+1 in the necessary condition n ∣ (q^c−1)/(q+1) kills it. Every surviving case is therefore "complementary" or "split" (x ≡ ±1 modulo each prime power, with signs possibly differing), and the open question is only which sign pattern and which t = 0.

## Potential leads for future research
- **[E17x split sign pattern]** with x ≡ ε_p (mod p^e) for each prime power, tabulate vanishing share by the sign vector (ε_p) and by c mod 4; prediction: vanishing needs both signs present or ε all −1.
- **[E17y 2-adic mixed without n∣M]** characterise when mixed 2-adic structure occurs at all (x ≡ 1+2^(e−1)), to see which n are affected.
- **[E17v Blind round]** L4321 on n = 3001–5000: predict n ∤ M ⇒ 0 vanishings (theorem, a sanity gate) and vanishing share among n ∣ M in [0.30, 0.45].
- **[E17r / E17p]** sign asymmetry; 2-adic recursion.
