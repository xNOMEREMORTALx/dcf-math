# 27 — E17u: the alternating remainder sum is a geometric sum mod n
*Gary NOMEREMORTAL Mason · DCF · 31 Dec 2026 · development, not graded, record unchanged*

## 1. Setup
q = bᵃ, r_k = q^k mod n, c even with q^c ≡ 1 (mod n), T = Σ_{k<c} (−1)^k r_k (vanishing of T ⇔ vanishing of the L4189 alternating digit sum S, since n·S = T·(q+1)).

## 2. Theorem (Lean, `mathlib/DCF_alt_block_identity.lean`)
- `T_modEq_geom`: T ≡ Σ_{k<c} (−q)^k (mod n), since r_k ≡ q^k.
- `geom_neg`: (q+1)·Σ_{k<c}(−q)^k = 1 − (−q)^c.
- `T_zero_imp_n_dvd`: for c even, **T = 0 ⇒ n·(q+1) ∣ q^c − 1**, i.e. n ∣ M with M = (q^c−1)/(q+1).
Axioms: propext, Classical.choice, Quot.sound only; no `sorry`.

## 3. Data [n = 400…3000, bases 2–16, a ≤ 6; 50,029 even-c cases]
- T ≡ −M (mod n): **0 failures**.
- n ∣ M holds in 34,135 cases; 12,751 vanish (0.3735). n ∤ M: 15,894 cases, **0 vanish** (as the theorem requires).
- When n ∣ M, T = n·t. Distribution of t: 0 (12,751), −1 (5,563), 1 (3,270), −2 (2,249), −3 (1,917), 2 (1,268), 3 (1,105), −5 (989). So vanishing ⇔ n ∣ M **and** t = 0; t is a bounded-size integer (|T| < n·c/2).
- Relation to earlier conditions: the condition n ∣ M excludes every case that gcd(n,q+1) ∤ c excluded (0 exceptions found; this is checked, not proved). It also excludes **all 3,049 "mixed" cases** (0 satisfy n ∣ M); the mixed exclusion proved by data in L4317 is therefore a consequence of a single congruence, empirically. By class: complementary 13,997 (11,793 satisfy n ∣ M), split 32,983 (22,342 satisfy), mixed 3,049 (0 satisfy).
- Not proved: that mixed ⇒ n ∤ M in general.

## Summary
The alternating remainder sum equals a geometric sum modulo n, giving the Lean-proved necessary condition n(q+1) ∣ q^c − 1 for vanishing. It removes 15,894 of 50,029 cases (0 vanishings), subsumes the gcd condition in the data, and appears to subsume the "mixed" class as well. Among the 34,135 survivors 37% vanish; the remaining question is why t = 0.

## Potential leads for future research
- **[E17w Mixed ⇒ n ∤ M]** prove (or find a counterexample to) that a prime power p^e ∣ n with q^{c/2} ≢ ±1 mod p^e forces n ∤ (q^c−1)/(q+1); would turn the L4317 empirical class into a theorem.
- **[E17x t = 0 criterion]** t = (T + M)/n·(−1) is an integer; study its sign and size via the exact floor sums ⌊q r_k/n⌋ (note 17 identity) to predict t = 0.
- **[E17v Blind round]** pre-register on n = 3001…5000 (next free number L4321): predict the share of n ∣ M cases that vanish, e.g. in [0.30, 0.45], and that n ∤ M ⇒ 0 vanishings.
- **[E17r / E17p]** sign asymmetry; 2-adic recursion.
