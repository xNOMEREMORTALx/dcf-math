# 37 — E17am: n = p·r (two prime-power factors): what sets the vanishing share
*Gary NOMEREMORTAL Mason · DCF · 1 Jan 2027 · development, not graded, record unchanged*

Cases: n with exactly two distinct prime factors, non-complementary, n ∣ (q^c−1)/(q+1), bases 2–16, a ≤ 6; n = 1000…6999. For the two prime-power factors m₁, m₂ of n let k_i = c / ord_{m_i}(q) (the cofactor: how many times the period of q mod m_i repeats inside the full period c). Buckets: k ≥ 5 merged.

## 1. Vanishing share by cofactor pair (k_min, k_max)
| (k_min, k_max) | cases | share T = 0 |
|---|---|---|
| (1, 2) | 455 | 0.459 |
| (1, 4) | 436 | 0.447 |
| (2, 3) | 244 | 0.348 |
| (2, ≥5) | 2,826 | 0.293 |
| (3, 4) | 265 | 0.294 |
| (3, ≥5) | 2,984 | 0.206 |
| (1, ≥5) | 12,347 | 0.197 |
| (≥5, ≥5) | 10,651 | 0.222 |
| (4, ≥5) | 2,798 | 0.145 |
Small cofactors vanish most (0.45), large ones about 0.2. The two big classes (1, ≥5) and (≥5, ≥5) hold 70% of the cases.

## 2. Does this explain the decline with n?
By n range (1000–2999 / 3000–4999 / 5000–6999):
- fraction of cases with small cofactors (k_min ≤ 2 and k_max ≤ 4): 0.055 → 0.028 → 0.021 (so part of the decline is the loss of the high-share small-cofactor classes);
- **but within the big classes the share still falls:** (1, ≥5): 0.225 → 0.198 → 0.164; (≥5, ≥5): 0.261 → 0.220 → 0.196; (2, ≥5): 0.33 → 0.26 → 0.29 (noisy, ~950 cases each).
- By the size of the smaller prime-power factor (≤ 10 / 11–50 / 51–200): shares are **equal across size classes within each n-range** (0.253/0.254 at n < 3000; 0.214/0.214/0.200 at 3000–4999; 0.187/0.196/0.173 at 5000–6999), yet all fall with n.

**Reading.** The vanishing share depends on the cofactor structure (small cofactors vanish more) and not on how small the smaller factor is, and it declines with n even inside the big cofactor classes. Small-cofactor cases account for part of the aggregate decline; the remainder is unexplained. I have no derivation for the decline, and none of the variables tried (c, ω(n), cofactors, smaller-factor size) removes it.

## Summary
For two-factor n, vanishing is most frequent when the period of q modulo each prime-power factor is a large fraction of the full period (cofactors 1–4: 0.29–0.46) and rarer when cofactors are large (0.15–0.22). The decline with n is only partly due to fewer small-cofactor cases; it persists inside the large-cofactor classes and is independent of the size of the smaller factor.

## Potential leads for future research
- **[E17an Cofactor mechanism]** explain why k_min = 1 (one factor carries the whole period) gives 0.45 for k_max ≤ 4 but 0.20 for k_max ≥ 5: test T as a sum over cosets of the order-subgroup mod the larger factor.
- **[E17ao Decline as an n-dependence of the split pattern]** for the big classes fit share against ln n on finer bins, and check whether the x mod each factor has a sign pattern (x ≡ +1 vs −1) whose frequency changes with n.
- **[E17ak Blind round L4341]** n = 7001–9000, predicted share in [0.25, 0.29] and below 0.2954. (L4329–L4337 are used.)
- **[E17z / E17s]** 2∥n case; split structure.
