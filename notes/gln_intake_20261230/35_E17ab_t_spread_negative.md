# 35 — E17ab: spread of t = T/n does not explain the declining share (negative)
*Gary NOMEREMORTAL Mason · DCF · 31 Dec 2026 · development, not graded, record unchanged*

## 1. Hypothesis
T = n·t (n ∣ M); if t were a random integer with spread growing with c, P(t = 0) would fall like 1/√c, and since larger n has larger c, the share would decline with n (note 30).

## 2. Spread of t [n = 400…3000, bases 2–16, non-complementary cases with n ∣ M; complementary excluded because pairing forces their t]
| c range | cases | P(t=0) | std(t) | std/√c |
|---|---|---|---|---|
| 2–9 | 1,247 | 0.558 | 0.62 | 0.253 |
| 10–29 | 4,385 | 0.404 | 1.06 | 0.247 |
| 30–99 | 7,562 | 0.262 | 1.83 | 0.241 |
| 100–299 | 6,083 | 0.241 | 2.96 | 0.225 |
| 300–999 | 2,775 | 0.329 | 4.59 | 0.206 |
| 1000+ | 290 | 0.314 | 6.35 | 0.185 |
- std(t) does grow like √c (std/√c ≈ 0.25 → 0.19), as a random-walk picture expects.
- But **P(t = 0) does not fall like 1/√c**: it bottoms at about 0.24 for c ≈ 100–300 and rises to 0.31–0.33 for c ≥ 300. A random t with std 6.35 would vanish about 6% of the time; observed 31%. So about a quarter to a third of cases vanish for structural reasons independent of c, and the small-c cases add coincidences on top (P = 0.56 at c < 10).

## 3. Does the decline survive at fixed c? [bases 2–16, non-complementary n ∣ M; share of T = 0]
| n range | c < 100 | c ≥ 100 |
|---|---|---|
| 1000–1999 | 0.333 (5,219) | 0.292 (3,344) |
| 2000–2999 | 0.317 | 0.234 |
| 3000–3999 | 0.306 | 0.233 |
| 4000–4999 | 0.294 | 0.214 |
| 5000–5999 | 0.284 | 0.198 |
| 6000–6999 | 0.290 | 0.205 |
Both classes decline with n (c < 100: 0.33 → 0.29; c ≥ 100: 0.29 → 0.20), and the c ≥ 100 class gains weight with n (3,344 of 8,563 → 7,400 of 10,474), which adds to the aggregate decline. So the decline is **not** explained by c-spread; it is intrinsic to the structural fraction.

## Summary
The √c spread of t is real, but it does not set P(t = 0) (flat at 0.24–0.33 for c ≥ 30), so the 1/√c explanation for the declining share is refuted. The vanishing share declines with n within fixed c-classes, and larger-c cases make up a growing part of the sample. The structural fraction that vanishes must itself shrink with n.

## Potential leads for future research
- **[E17al Structural fraction]** identify which structural families supply the c-independent vanishing (partial complementation, 2∥n cases, split with sign patterns) and tabulate each family's share against n; the decline may be one family losing weight, for instance cases with few small prime factors.
- **[E17ak Blind round L4329]** n = 7001–9000: predict share in [0.25, 0.29], below 0.2954.
- **[E17z / E17s]** 2∥n case; split structure.
