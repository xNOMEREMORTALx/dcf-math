# 24 · Lead E17q: Do the Vanishing Cases Link to Differences of 5, 6, 7 (a "Beat" Between the Two Orbits)?

**Author:** Gary NOMEREMORTAL Mason · DCF · 31 December 2026 · development (n = 400…3000 is all seen data), **not graded; not a round; record unchanged**. Script: `tools/dcf_E17_beat_count_test.py`.

## 1. The question made testable
In a split case n = d·e the remainder orbit is the product of two component orbits, modulo d (period c_d) and modulo e (period c_e); the full period is c = lcm. Two periodic components interfering have a "beat": the cycles each completes inside one full period are k_d = c/c_d and k_e = c/c_e, and their difference B = k_e − k_d is the number of beats per period (the analogue of f₁ − f₂ for two tones). The hypothesis: vanishing of T (about a fifth of split cases) is linked to B or to |c_d − c_e| being 5, 6 or 7.

## 2. Results [VERIFIED by script on 32,983 split cases, bases 2–16, n = 400…3000]
**(a) A parity fact (holds in all 32,983 cases; follows from the structure):** k_d is always odd and k_e always even, so **B = k_e − k_d is always odd**. Reason: x = q^{c/2} ≡ −1 (mod d) forces c_d to carry the full power of 2 in c, so c/c_d is odd, while x ≡ +1 (mod e) gives c_e ∣ c/2, so c/c_e is even. Consequently **B = 6 can never occur**; only 5 and 7 are possible among {5, 6, 7}.

**(b) Vanishing share by B (cases / vanishing / share):** B = 1: 3,129 / 689 / 0.220 · **3: 1,373 / 508 / 0.370** · **5: 1,339 / 398 / 0.297** · **7: 1,140 / 294 / 0.258** · 9: 946 / 228 / 0.241 · 11: 756 / 212 / 0.280 · 13: 754 / 181 / 0.240; for negative B (−1 to −13): 0.118 to 0.242.
So the share is **highest at B = 3 (0.37)**, not at 5 or 7; B = 5 and 7 are above the overall 0.20 but no more than B = 11 (0.28) or B = 3. There is a **sign asymmetry** (positive B vanish more than negative B of the same size, e.g. B = 7: 0.258 vs B = −7: 0.120), which is a real feature worth explaining.

**(c) |c_d − c_e|:** shares for values with at least 100 cases range from 0.155 to 0.332; 5 → 0.260, 6 → 0.226, 7 → 0.203. The largest are at 3 (0.332) and 4 (0.298). **5, 6, 7 do not stand out.**

## 3. Reading
- With about 18 bins in (b) and 25 in (c), one highest bin is expected by chance and nothing here was pre-registered. **The data do not support a special role for 5, 6, 7.** The most visible structure is the odd-only B, the peak at small odd B (3, 5) and the sign asymmetry.
- The beat framing is mathematically legitimate (two component cycles interfering inside one period) and gave a precise structural fact (B odd). It is an analogy with binaural beats, not evidence for them: the 5–7 Hz range is a property of neural entrainment in seconds, whereas B here is a dimensionless integer count of cycles with no frequency scale; nothing in the computation carries a unit that could be 5–7 Hz.
- I have no result connecting this to fractal or higher-dimensional geometry; the tested objects are integer orbits.

## Summary
The two component orbits of a split case always differ by an odd number of beats per period (B odd; B = 6 impossible), vanishing is most common at small odd B (3: 0.37, 5: 0.30), and 5, 6, 7 are not special in either B or |c_d − c_e|.

## Potential leads for future research
- **[E17r Sign asymmetry]** explain why B > 0 (more cycles in the +1 component) vanishes more often than B < 0; a candidate for derivation from the pairing divisibility (note 23).
- **[E17o]** blind test of the "c ≡ 2 mod 4 with 4 | d never vanishes" rule on n = 3001…5000, with B as a recorded covariate.
- **[E17s Pre-registered beat test]** if you want 5 and 7 tested seriously, pre-register a specific prediction on fresh data (for example "vanishing share at B = 5 or 7 exceeds that at B = 9, 11, 13 by at least X") with X justified before looking.
