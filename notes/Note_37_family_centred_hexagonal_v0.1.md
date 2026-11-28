# Note: the 37-family (10²ᵏ + 10ᵏ + 1)/3 is centred hexagonal, with reciprocal period exactly 3k
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 28 November 2026 (from round L4093)

## Statement
**Theorem.** Let b ≥ 4 be an integer base with b ≡ 1 (mod 3), and k ≥ 1. Put m = (bᵏ − 1)/3 and

  N_k = (b²ᵏ + bᵏ + 1)/3.

Then:
1. **N_k is a centred hexagonal number:** N_k = 3m(m + 1) + 1 (OEIS A003215 indexing; equivalently Hₙ = 3n(n − 1) + 1 with n = m + 1).
2. **The reciprocal 1/N_k in base b has period exactly 3k.**

**Base 10** gives 1 (k = 0), 37, 3367, 333667, 33336667, … (OEIS **A074992**). 37 = A003215(3) is the k = 1 case, and it is also the star number S₃.

## Proof
1. **The identity.** With bᵏ = 3m + 1:
   - b²ᵏ + bᵏ + 1 = (3m + 1)² + (3m + 1) + 1 = 9m² + 9m + 3;
   - dividing by 3 gives 3m² + 3m + 1 = 3m(m + 1) + 1.
2. **The period divides 3k.**
   - b³ᵏ − 1 = (bᵏ − 1)(b²ᵏ + bᵏ + 1) = 3N_k(bᵏ − 1), so N_k divides b³ᵏ − 1.
   - N_k ≡ 1 (mod 3) and gcd(N_k, b) = 1, so the order d of b mod N_k exists and divides 3k.
3. **The period is at least 2k.**
   - N_k divides b^d − 1, so N_k ≤ b^d − 1 < b^d.
   - But N_k > b²ᵏ/3 ≥ b²ᵏ⁻¹ for b ≥ 3.
   - Hence d > 2k − 1, so d ≥ 2k.
4. **The period is 3k.** The only divisor of 3k that is at least 2k is 3k itself, so d = 3k. ∎

**Computation check:** all 72 cases with bases 4, 7, 10, 13, 16, 19, 22, 25, 28 and k = 1–8 give period exactly 3k (sympy `n_order`).

## Status against the literature (checked 28 Nov 2026)
- **Already known:** OEIS A074992 lists the sequence. It records a(n) = A066138(n)/3 and notes (Rodolfo A. Fiorini, 2016) that the reciprocals have period 3n (A008585).
- **Not found:**
  - on that page, any mention of centred hexagonal numbers (A003215);
  - any proof of the period claim;
  - the general base b ≡ 1 (mod 3).
- **Honest assessment:** the identity is two lines of algebra and the proof is short. This is a small, correct contribution suitable for an OEIS comment, not a paper.

## Draft OEIS comment for A074992 (Gary submits under his own OEIS account)
> a(n) = A003215(A002277(n)) = 3*m*(m+1) + 1 with m = (10^n - 1)/3, i.e., every term is a centered hexagonal number (a(1) = 37 = A003215(3)). For n >= 1, 1/a(n) has period exactly 3n: a(n) divides 10^(3n) - 1 because 10^(3n) - 1 = 3*a(n)*(10^n - 1), and the period d satisfies 10^d > a(n) > 10^(2n-1), so d >= 2n; the only divisor of 3n that is >= 2n is 3n. The same holds in any base b == 1 (mod 3), b >= 4, for (b^(2n) + b^n + 1)/3. - Gary NOMEREMORTAL Mason, Nov 28 2026

**Steps:** log in at oeis.org → A074992 → "edit" → add the comment above under COMMENTS → submit for review. Editors may shorten it.

## Summary
- **(10²ᵏ + 10ᵏ + 1)/3 is the centred hexagonal number A003215((10ᵏ−1)/3), and its reciprocal has period exactly 3k.** The same holds in every base b ≡ 1 (mod 3).
- **The sequence and its period are already in OEIS A074992;** the centred-hexagonal identity, the proof and the base generalisation are not.

## Potential leads for future research
- **[OEIS comment]:** Gary submits the draft above.
- **[Other cyclotomic families]:** which Φ_m(bᵏ)/g are figurate (for example, centred square numbers from Φ_4 in odd bases)? Exact periods mk?
- **[Star-grid note v0.3]:** add this theorem beside the Lehmer and square-star results.
