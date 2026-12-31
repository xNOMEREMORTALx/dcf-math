# 34 — E17ag: the leftover ℤ/3 eigenmode vanishing falls with c
*Gary NOMEREMORTAL Mason · DCF · 31 Dec 2026 · development, not graded, record unchanged*

Residual = cases with 3 ∣ c where R₀ = R₁ = R₂ but the ℤ/2 complementation of note 33 does not apply (n = 400…1500, bases 2–16, a ≤ 6).

| parity of c | c range | cases | vanish | share |
|---|---|---|---|---|
| even | < 50 | 3,620 | 456 | 0.126 |
| even | 50–199 | 2,195 | 136 | 0.062 |
| even | ≥ 200 | 628 | 19 | 0.030 |
| odd | < 50 | 3,027 | 183 | 0.060 |
| odd | 50–199 | 1,725 | 85 | 0.049 |
| odd | ≥ 200 | 700 | 8 | 0.011 |

For prime n and odd c (n = 400…3000): c < 100: 47 of 485 vanish (0.097); c ≥ 100: 20 of 1,779 (0.011). Smallest cases: c = 9: 7 of 31; c = 15: 7 of 34; c = 3: 0 of 23.

**Reading.** The residual shrinks steadily as c grows, the signature of coincidence between a few terms (sums of c/3 numbers matching exactly gets rarer as c grows), not of a structural pairing. For prime n every non-complementary case has odd c (x² = 1 and x ≠ −1 force x = 1, contradicting order c), so no ℤ/2 mechanism exists there, yet the share still decays like chance. The even-c residual is somewhat higher at each size, so a partial structure from composite n (partial complementation modulo a proper divisor, present in all 6,443 of those cases) may add to the coincidences; I did not separate that.

## Summary
After removing the ℤ/2 complementation (note 33), the remaining ℤ/3 eigenmode vanishing decays with c (0.13 → 0.03 for even c, 0.06 → 0.01 for odd c) and is largest at small c, in line with coincidence; no ℤ/3 mechanism is needed to explain it. The earlier shuffle null (0.001) was an average over all c and understated chance at small c.

## Potential leads for future research
- **[E17ai c-matched null]** recompute the shuffle null in bins of c so the comparison is like for like; predict that the residual falls inside the matched null at c ≥ 200.
- **[E17aj Partial complementation]** for composite n with x ≡ −1 modulo a proper divisor d, test whether class sums agree modulo d (a necessary condition) and whether that explains the excess of the even residual over the odd.
- **[E17ah]** Lean statement of "x ≡ −1, m ∣ c/2 ⇒ equal class sums".
- **[E17ac]** blind round L4325 on n = 5001–7000; **[E17ab]** 1/√c spread of t.
