# DCF Scan 05: The π Dossier (everything π-related, re-verified)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 4 December 2026 (round L4001)

Every π claim found in the project docs was recomputed on 4 Dec 2026 with the project rule: mpmath, positions counted from 1 at the first digit after the point. The script is `scan/pi_check.py`. Most positions are below 10 000, so the rule's 12 000 dps is enough. Positions beyond 10 000 (1234 at 13807) were checked at 20 000 dps.

**Labels:**
- **[V]** recomputed today and matches;
- **[✗]** fails or has been corrected;
- **[N]** has a computed null (a count of how often it happens by chance);
- **[C]** chosen (the rule or reading was picked after seeing the digits).

---

## 1. Conventions (the cause of most past errors)
| convention | position 1 is | used by |
|---|---|---|
| **A (default)** | the first digit after the point (1 of 3.14…) | the mpmath rule, every table here |
| leading-3 | the 3 | Gary's "Ultimate Pi Find", the 252/52 claim, the 8240128 "1196–1202" form |

**Conversion:** leading-3 position = Convention-A position + 1. Never mix the two in one chain.

## 2. Position facts in π (Convention A): all 22 recomputed
| string | first position | status | note |
|---|---|---|---|
| 89 | 11 | [V] | F₁₁ |
| 79 | 13 | [V] | Z(Au); D(44) = 79 |
| 23 | 16 | [V] | D(16) = 23, a self-reference at the null rate |
| 197 | 37–39 | [V] | Au-197; 37 + 38 + 39 = 114 |
| 82 | 52 | [V] | |
| 1170 | **94**–97 | [V] | **not 96**; the position sum is 382, not 390 [✗ old] |
| 47 | 119 | [V] | |
| 31 | 137 | [V] | also 137 in φ; 1 of 90 two-digit strings coincides (0.5 expected) [N] |
| 2701 | 165 | [V] | T₇₃ |
| 73 | 299 | [V] | |
| 999999 | 762 | [V] | the Feynman point |
| 101 | 852 | [V] | |
| 137 | 859 | [V] | D(73) = 137 |
| 3817 | 1150 | [V] | D(1231) |
| 8240128 | 1195–1201 | [V] | holds 401 at its centre |
| **401** | **1197** | [V] | prime(79); geometric-null CDF 0.70, an ordinary position [N] |
| 1197 | 2904 | [V] | |
| 2710 | 7374 | [V] new | permutation of 2701 |
| 3829 | 8643 | [V] | D(1234) |
| 1231 | 9450 | [V] new | |
| 1234 | 13807 | [V] | needs more than 10 000 digits (20 000 dps used) |
| 9697 | **34132** | [V] | checked at 40 000 dps; first found by the 3 Dec pass (`plans/L4001`) |

## 3. Digit sums and spans (Convention A): all recomputed
| claim | value | status |
|---|---|---|
| sum of digits 1–17 | 82 | [V] |
| sum of digits 1–165 (to 2701) | 737 | [V] |
| sum of digits 1–611 | 2701 | [V] |
| sum of digits 612–628 | 82 | [V] |
| every 19th digit, 19 → 1197 (63 digits; 19·63 = 1197) | **299** | [V]; expected 283.5 |
| every 20th digit, 18 → 1198 (60 digits) | **299** | [V]; expected 270 |
| every 21st digit, 2 → 1199 (58 digits) | 248 | [V] |
| digits at 474, 1234, 2701, 1170, 1202 | all 5 | [V] |
| digits 1170 → 1202, inclusive (both 5s; holds 401) | **127** | [V]; leading-3 form "1171–1203" |
| 5s near the 401 | 1154, 1169, 1170, **1202**, 1210 | [V] |
| leading-3: first 52 digits | sum 252, contains six 5s; 252 − 30 = 222 = 6·37 | [V], but "between the 5s" means "excluding the 5s" |

**Nulls already computed (do not re-claim):**
- **Stride sums.** 234 sequences (strides 2–40 × endpoints 1195–1200): 39 of 184 sums repeat, and two values repeat four times. Two strides sharing 299 is routine [N].
- **5-bracketed spans with sum 127.** Of the 5-to-5 spans in the first 2000 digits, exactly 1 sums to 127, and it is this one. It was selected after the 401 was found, so it carries the label [C].
- **Self-reference loops.** Six 4-digit loops in 200 000 digits, against 5.5 ± 2.3 expected [N].

## 4. φ and roots (the comparison constants)
| claim | status |
|---|---|
| 401 first in φ at 1314; φ digits 1310 and 1318 are 5 (±4) | [V] |
| 79 in φ at 44 = D⁻¹(79) | [V]; null rate ≈ 0.9 per constant [N] |
| 137 in φ at 97; 31 in φ at 137 | [V] |
| 1231 in φ at 2729 | [V] |
| φ 449–454 = 531531 | [V] |
| φ digit 297 is 5 | [V] |
| 1234 in √3 at 203; 1531234 at 200 | [V] |
| √17 = 4.1231…: 1231 at position 1 | [V] |

## 5. The 1197 nexus: exact links vs chosen links
| link | type |
|---|---|
| 401 = prime(79), 79 = Z(Au) | exact |
| D(T₂₉) = D(435) = 1197 | exact |
| D(T₇₃) = D(2701) = 9697 = prime(1197) | exact |
| 9697 = 401·24 + 73 (so 9697 ≡ 73 mod 401) | exact |
| G(1197) = 297, G(1198) = 298, G(1199) = 299 | exact, but forced for the 1190s |
| D(474) = 1314 = the φ position of 401, with 474 = 6·79 | exact (φ analogue) |
| 401 first in π at 1197 | **chosen**: an ordinary position by its own null |
| 197 inside 1197 | **chosen** (read afterwards) |

The closed loop is unique among 4465 prime pairs below 500. But conditional on the chain, it scores 1 hit against 2.0 expected (L443). So its weight lies in which constants align, not in rarity.

## 6. Where π genuinely enters the mathematics (proved, unit-free)
1. **Chudnovsky's 163.** The series uses e^{π√163}, nearly an integer because h(−163) = 1. The same 1 makes the coset digit-sum gap of 1/163 exactly 9 (Girstmair): digit sum 360 = 4.5·(81 − 1).
2. **Ramanujan's 9801 = 99².** The denominator of his 1/π series is the Theorem-A counting fraction at k = 2.
3. **Machin.** (5 + i)⁴(239 − i) = 114 244(1 + i), and 239² + 1 = 2·13⁴.
4. **φ = 2cos(π/5).** The single exact π–φ bridge. In the Fibonacci clock mod 5 it is a 36° rotation of the 600-cell.
5. **Class-number formulas** (Theorems R, H2*): L(1, χ) = πi·τ(χ)·B₁/q, and π enters as 2π in log|2 sin(πa/D)|.
6. **Packing densities:** π/√12 (hexagonal), π²/16 (D₄), π⁴/384 (E₈), π¹²/12! (Leech).

## 7. Retired π claims (do not revive)
- **"Ultimate Pi Find" 5-list:** correct only to position 214; 64 of the remaining 67 entries are wrong.
- **Sums of 12 digits:** 52, not 25.
- **401 position in √k divisible by 3:** 9/13 in-sample, 73/273 out of sample, in the opposite direction.
- **π "encodes 360", π/iron-mean swap 401↔1197:** 3869 swaps among 37 constants, against ~1200 expected [N].
- **π–1170 position sum 390:** it is 382.

## Summary
- All 22 π positions, 11 π digit-sum facts and 11 φ/root facts in the project recompute correctly today.
- Two corrections stand: 1170 starts at 94 (sum 382, not 390), and "between the 5s" means "excluding the 5s".
- New facts: 1231 at 9450, 2710 at 7374, and 9697 first at 34132 (agreeing with the 3 Dec pass).
- The statistics are settled: π digit positions are at the null. The proved π content is unit-free (Chudnovsky/163, 9801, Machin, φ = 2cos π/5, class-number formulas).

## Potential leads for future research
- **[π-1, pre-register]** Freeze a list of 20 anchor strings, then test their π positions against a geometric null in an **untouched** window (digits 20 001–200 000). This is the only fair test left.
- **[π-2]** The 1/163 ↔ Chudnovsky link as one expository note: h(−163) = 1 explains both the near-integer and the 4.5 shortfall of 4.5.
- **[π-3]** Whether 8240128 = 2¹⁰·13·619 has any structure beyond holding 401. Low priority.
- **[π-4]** Add §2 to the phone self-test as regression cases (positions 1197, 165, 13807 at 20 000 dps).
