# 43 — E17au: a heuristic for P(complementary | ω), and where it fails
*Gary NOMEREMORTAL Mason · DCF · 2 Jan 2027 · development, not graded; nothing enters the record*

## 1. Heuristic
For a prime p with p − 1 = 2^s·m (m odd) and a uniformly random q in (ℤ/p)*, the 2-adic valuation v of ord_p(q) satisfies P(v = s) = 1/2, P(v = s−t) = 2^(−t−1) (0 ≤ t < s), P(v = 0) = 2^(−s). Averaging over primes (P(s) = 2^(−s)) gives P(v = 0) = 1/3 and P(v = j) = (1/3)·2^(−(j−1)) for j ≥ 1. For n = p₁⋯p_ω squarefree and odd, "complementary" (q^{c/2} ≡ −1 mod n) needs every ord_{p_i}(q) to have the same valuation j ≥ 1; for independent random primes
P(complementary) = Σ_{j≥1} [(1/3)2^(−(j−1))]^ω = 3^(−ω)·2^ω/(2^ω−1) ... which gives 4/27 (ω = 2), 1/27·8/7 (ω = 3), 1/81·16/15 (ω = 4), and conditional on c even (divide by 1 − 3^(−ω)): **0.1667, 0.0439, 0.0133**.

## 2. Test [n squarefree and odd, near 10⁵, bases 2–16, a ≤ 6, c even; 600/600/400 n]
| ω | cases | observed P(compl.) | heuristic | observed, restricted to n ∣ M |
|---|---|---|---|---|
| 2 | 18,906 | 0.125 | 0.167 | 0.109 |
| 3 | 20,169 | 0.037 | 0.044 | 0.029 |
| 4 | 11,718 | 0.0051 | 0.0133 | 0.0043 |
The heuristic has the right shape (each extra factor costs roughly a factor 4–7) and the right order of magnitude (the empirical 0.18^(ω−1) of note 42 is a fit to n ∣ M cases: 0.18, 0.033, 0.006), but **overestimates** ω = 2 by a third and ω = 4 by a factor 2.6.

**Why.** q is not uniform in the group: q = b^a is a perfect power. Splitting ω = 2, n ≈ 10⁵ (600 n): P(complementary | c even) is **0.137 over all cases but 0.202 when q is not a perfect square**; when q is a square, v2(ord) is at most s − 1 for every prime, so a match at the top valuation can never occur and the chance drops. So part of the shortfall is the square/non-square mix (half of the (b, a) pairs give square q). The non-square value 0.202 is now *above* the heuristic 0.167, which means the primes' valuations are positively correlated for integer q (quadratic reciprocity links whether q is a square mod p and mod r), and the heuristic misses that too.

## Summary
A two-line probability model explains the order of magnitude and the geometric fall-off (about 1/6 for ω = 2, then roughly ×1/4 for each extra prime factor) of the complementary family, but it is not exact: it is 30% high for ω = 2 when averaged over squares and non-squares, and 1.5× low for non-square q. The exact value depends on quadratic-reciprocity correlations between primes, which I have not modelled.

## Potential leads for future research
- **[E17aw Reciprocity correction]** compute P(complementary | ω = 2) for q a fixed non-square integer using the joint distribution of (Legendre symbol (q/p), (q/r), p mod 4, r mod 4) and compare with 0.202.
- **[E17ax Separate a odd/even]** repeat the family table of note 42 for q non-square and q square separately; the decline may have different rates.
- **[E17av]** non-complementary ω = 2 decline at n ≈ 10⁶; **[E17aq]** graded round at n ≈ 10⁵.
- **[E17z / E17s / E17an]** 2∥n, split structure, cofactor mechanism.
