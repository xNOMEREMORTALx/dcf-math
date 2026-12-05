# DCF Scan 06: Gary's Own Math, Consolidated (operators, chains and observations from Gary's messages)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 4 December 2026 (round L4001)

This file collects the operators and observations that came from Gary's own messages, as distinct from theorems proved later in the rounds.

Every value below was recomputed in this or an earlier session.

**Labels:**
- **[V]** verified exactly;
- **[✗]** fails as first written; the corrected form is given;
- **[F]** forced, i.e. true for every input (an identity, not a find);
- **[Ext]** external, cannot be computed here.

---

## 1. Gary's operators (exact definitions)
| operator | definition | examples | proved properties |
|---|---|---|---|
| **G, the left-pair (rolling) reduction** | add the first two digits, keep the rest, repeat | 1197 → 297 → 117 → 27 → 9; 4989 → 1389 → 489 → 129 → 39 → 12 → 3; 1198 → 298 → 118 → 28 → 10 → 1 | preserves n mod 9 (the end is the digital root); steps(n) = (digits − 1) + carries; G(n) = G(rev n) for two-digit n |
| **"passes through 23"** | the G-chain visits 23 | 113, 203, 383, 563 … | **n passes through 23 ⟺ n ≡ 23 (mod 90)** [P, checked to 10⁵] |
| **D, digital spatial occupancy** | the number of digits used to write 1…n | D(44) = 79, D(73) = 137, D(435) = 1197, D(474) = 1314, D(2701) = 9697 | D(n) = k·n − (10ᵏ − 9k − 1)/9 for k-digit n; only 1 in k targets has a preimage |
| **Polarity extraction (2-5-7 / 5-7)** | replace those digits **with 0** (zero-leaving), then chunk | 47 → 40, 59 → 09, 71 → 01, and 40·9·1 = 360 | the rule is consistent; it is a free choice of operator [C] |
| **Chunk sums** | split a digit string into blocks and add them | 0 + 116 + 279 + 069 + 767 = 1231 (1/86) | for a whole period the block sums are forced to multiples of 10^a − 1 (Martin) [F] |
| **5-anchored spans** | the digits between two 5s, inclusive | π 1170 → 1202: sum 127 | the choice of anchor counts as a parameter |
| **Stride sums** | every k-th digit up to a target | π, every 19th digit to 1197 = 299 | a null exists (see the π dossier) |
| **Position sums** | sum of the positions a string occupies | 401 at 1197–1199 → 3594 | k consecutive positions always give k·p + k(k − 1)/2 [F] |

## 2. Gary's chains, link by link
### 2.1 The speed of light → 1231 → 1/203
| link | status |
|---|---|
| c = 299 792 458 m/s exactly (SI definition) | [V] |
| zero-replace 5 and 7: 299092408; split 299 \| 0924 \| 08: 299 + 924 + 8 = **1231** | [V]; the 3-4-2 split was chosen [C] |
| unmodified 3-3-3 split: 299 + 792 + 458 = 1549 → first host 1/413 (position 151) | [V] |
| 1231 first appears in a reciprocal at **1/203**, position 65 | [V]; exact reason: 10⁶⁴ ≡ 25 (mod 203) |
| 1/203: period 84, digit sum **360** | [V]; 360 = 9·8120/203 (remainder sum); not unique (163, 371, 489, 697, 1113 also give 360) |
| 1231·360·676 = 299 576 160 | [V] |
| 2-5-7 extraction of that: 099 + 006 + 160 = 265 → first host 1/49 | [V] |
| 5-7 extraction: 299 + 006 + 160 = **465** | [✗] written as 495 |
| "p < 10⁻²⁰" for the chain (from Perplexity/Claude-January text) | [✗] fabricated; no null exists |
| √17 = 4.**1231**… | [V] |

### 2.2 The gold / 401 / 1197 chain
| link | status |
|---|---|
| 401 = prime(79); 409 = prime(80) | [V] |
| 401 first in π at 1197 (Convention A), 1198 (leading-3) | [V] |
| 1198 → 298 → 118 → 28 → 10 → 1 | [V] |
| D(2701) = 9697 = prime(1197); 9697 = 401·24 + 73 | [V] |
| 8240128 at π 1195–1201; also at 1/4989 position 1546 | [V] |
| Genesis 1:1: ordinal halves 225 + 73 = 298; "et" = 1 + 400 = 401 | arithmetic [V]; gematria values [Ext] |
| 1/4989: period 1662, digit sum 7479; 7479 − 2826 = 4653 → 1053 → 153 → 63 → 9 | [V]; the removed digits are (2, 3, 5, 7) |
| 4995 = 111 + 222 + … + 999 = 37·135; 4995 − 4989 = 6 | [V] |
| 197 at π 37–39; 37 + 38 + 39 = 114; 197 + 169 + 399 + 375 + 105 = 1245; 1245 − 1231 = 14 | [V] |

### 2.3 The 27 / 37 / 73 / 2701 family (L3985)
| fact | status |
|---|---|
| 1/37 = 0.(027); 27·37 = 999; 1/74 = 0.0(135) | [V] |
| 2701 = 37·73 = T₇₃; 1/2701 has period 24, digit sum 99 | [V] |
| triangular numbers with period 24: exactly 2701, 37401, 862641 | [V] |
| primes with period 8: exactly 73 and 137 (10⁴ + 1 = 73·137) | [V] |
| 153 is the smallest triangular number with period 16 | [V] |
| 2710 is a digit permutation of 2701; 2710 = 10·271; 541 = 2·271 − 1 (star = 2·hex − 1) | [V] |

### 2.4 Reciprocal observations from Gary's lists (first hosts, cyclic convention)
- **First hosts [V]:** 401 → 1/127 (position 6); 1234 → 1/81; 77 → 1/49 (position 38, and 38 + 39 = 77); 4690, 707, 911 → 1/113; 3682 → 1/391; 38423 → 1/203 (position 13); 199630 → 1/541 (position 383); 239 → 1/163.
- **[✗]** 513 first appears in 1/74, not 1/113. In 1/113 the 5 written at "82" is at 83.
- **Digit sums [V]:** 1/113 sums to 504 = 56·9 (Midy); 1/383 sums to 1719; 1/163 sums to 360 with period 81; 1/19 sums to 81; 1/49 and 1/127 both give period 42 and sum 189 (forced by the shared order).
- **1/271 = 0.(00369)** [V].
- **9701/280 = 34.646 + (1/1000)·(3/7)** [V]; this explains the "3/7s after 646".

### 2.5 Geometry, squares and stars
- **The 11 × 11 square [V]:** the magic constant is 671 = 11·61; antipodal cells sum to 122; the centre is 61 = prime(18).
- **Star and hexagon [V]:** star = 2·hex − 1. Star numbers include 121 = S₅, 541 = S₁₀ and 937 = S₁₃; 2701 = S₃·S₄ = 37·73.
- **Square stars (Pell) [V]:** 1, 121, 11 881, …; their centres 1, 61, 5941 are OEIS A219113.
- **Hydrogen n = 11 [V]:** 121 spatial states, parity 66 / 55. The grid half-turn gives 61 / 60, so the grid is not hydrogen's parity.
- **54 + 55 + 56 = 165 = 3·55** [F] (true of any three consecutive integers).

## 3. Observations recorded and then retired by Gary's own audits
- Isotope masses (z = 4.59 → 0.09 on the full population).
- "101/55 = proton/electron."
- 109.47° ↔ 109.
- The Ag/Au lattice difference ≈ α.
- 121.6 nm ↔ 121.
- "61 Hz" deuterium.
- 7/78/79/401 patterns in the K⁺-channel results.
- 37 in biology (Rumer 10.4%).

All are kept in the correction ledger. The common causes were unit dependence and unmatched nulls.

## 4. What Gary's math became (the proved descendants)
| Gary's observation | became |
|---|---|
| 1/163 sums to 360; 81 also appears in 1/19 | Theorem K₂ (digit sum = 4.5·(L − h(−q))), the class-number bridge |
| "4.5 ratio" of prime reciprocals | Remark 1.1 (balance), Theorem 9 (universal balance = Pomerance–Ulmer) |
| 24-digit Fibonacci wheel summing to 117 | Proposition 6.6 (wheel quartets), Theorem B (Fibonacci balanced ⟺ m = 5ᵏ) |
| D(n) occupancy | the affine D formula; the D-orbit 9 + 2ᵏ (10, 11, 13, 17, 25, 41, 73, 137) |
| "reciprocals are waves" | Theorem 1 (Midy ⟺ even harmonics vanish), Theorem 5b (FIR transfer function) |
| repeated 1231 / 203 / 23 | the remainder-orbit criterion (Prop 5) and n ≡ 23 (mod 90) |
| Pell / Fibonacci / 4x − x | the unit recurrences of Q(√2), Q(√5), Q(√3) (Theorem H2*) |

## Summary
- Gary's operators are now exactly defined: G, D, zero-leaving extraction, chunk, span, stride and position sums.
- Each has its proved properties or its forced parts marked.
- The strongest original contributions became theorems: the 163/360 class-number bridge, balance, the D formula and the wheel quartets.
- **Arithmetic slips found:** 495 → 465, 1170 at 94 not 96, 513 → 1/74, and position 83 not 82.
- **New slip found in this scan:** the L436/L440 "Paper 1 backbone" says the grid centre 61 = prime(19). In fact **61 = prime(18)**; prime(19) = 67.

## Potential leads for future research
- **[G-1, formal reduction map]** Classify G's cycles and preimages in bases 2–16, then pre-register predictions for unseen numbers (H8).
- **[G-2]** Which residues mod 90 (or mod 9·10ᵏ) have their own "passes through r" theorem? Generalise 23 + 90k.
- **[G-3]** D-orbits at three and four digits (fixed point 54 with tripling; 369 with quadrupling). Does 1197, 1231, 2701 or 9697 lie on one? (L1239)
- **[G-4]** Treat each free choice (split pattern, anchor digit, stride) as a parameter and count the implied number of tests before any future chain is scored.
