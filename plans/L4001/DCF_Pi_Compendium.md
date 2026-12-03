# DCF π compendium: every π-related finding, re-checked, with corrections, nulls and leads
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 3 December 2026 (round L4001)

**Method.**
- **Precision:** every position and sum below was recomputed this round with the project's mpmath rule (12,000 digits; 1,000,000 digits for the long searches).
- **Code and output:** `pi_check.py` → `pi_check_out.txt`; `pi_big.py`.
- **Convention A:** position 1 = the first digit after the decimal point (3.**1**415…). Your older documents sometimes count the leading 3 as position 1; those values are one higher.

**Labels:**
- **[V]** verified;
- **[✗]** false as stated;
- **[D]** true but picked after looking;
- **[P]** proved.

---

## 1. Position facts in π (all [V] this round)
| string | first position | note |
|---|---|---|
| 197 | 37 | gold's mass number |
| 31 | 137 | also first at 137 in φ: the only two-digit string where the two coincide (1 of 90; about 0.5 expected) |
| 2701 | 165 | T₇₃ |
| 401 | **1197** | prime(79); the 1197 nexus |
| 1197 | 2904 | |
| 1231 | 9450 | |
| 1234 | 13807 | |
| **9697** | **34132** | **new this round** (searched 1,000,000 digits); 9697 = prime(1197) = D(T₇₃) |
| 13807 | 95954 | new |
| 57929 (= D(13807)) | 102539 | new |

**Base rate for a pre-chosen 4-digit string:** the first appearance is typically near position 10,000. So 401 at 1197 is ordinary (null CDF 0.70), and 9697 at 34,132 is late but within range (about 3% chance of being that late).

## 2. Digit-sum facts in π (all [V])
| range | sum | note |
|---|---|---|
| 1–17 | 82 | |
| 1–52 | **257** | not 252 (corrected earlier, re-confirmed) |
| 1–144 | **666** | ✓ |
| 145–209 | **277** | ✓ |
| 210–246 | **168** | **not 137** as in the Perplexity 10-6 chain; but 666 + 277 + 168 = **1111**, so the chain's total is right and one part is wrong |
| 1–165 | 737 | |
| 1–611 | **2701** | ✓ |
| 612–628 | 82 | |
| 1–2701 | 12508 | |
| 1170–1202 | **127** (117 without the two 5s) | the 5…5 window holding 401 |
| every 19th digit, 19 → 1197 | 299 | |
| every 20th digit, 18 → 1198 | 299 | |
| every 21st digit, 2 → 1199 | 248 | |

**Digits at positions 474, 1170, 1202 and 2701 are all 5** [V].

## 3. Corrections recorded
| claim | status | correct value |
|---|---|---|
| sum of the first 52 digits = 252 | ✗ | 257 |
| digits 210–246 sum to 137 | ✗ | 168 (the 1111 total holds) |
| "222 = sum of digits between the first six 5s" | depends on convention | The first six 5s are at 4, 8, 10, 31, 48, 51. Strictly between (excluding 5s): 213. Positions 1–51 without the 5s: 219, and **3 + 219 = 222** with the leading 3. So 222 holds only with the leading 3 counted and the 5s removed. |
| "1/7 × π contains 1201" (0.142857 × 3.14159265 = 0.44879850120105) | arithmetic ✓, meaning ✗ | The product is exact for those truncated inputs, but the true π/7 = 0.448798950512…; the "1201" comes from truncating both numbers, not from π. |
| second "65" in π at 212–213 | ✗ | 65 is at 7, **108** and 212; the "5665" at 210–213 holds the third |
| "every 19th/20th/21st digit to 1199 = 846" | not reproduced | needs your exact position rule (L3545) |
| older π lists counting the 3 as position 1 | convention | subtract 1 for Convention A |
| The "Ultimate Pi Find" 5-list | ✗ beyond 214 | correct only to position 214; 64 of the next 67 entries were wrong (earlier audit) |

## 4. Null tests already run (π digits behave like random digits)
| test | result |
|---|---|
| 5…5 windows ≥ 32 digits in 5,000 digits | 19 seen vs ~20 expected (L3985): the 1170–1202 window is ordinary |
| strides 2–40 × endpoints 1195–1200 (234 sequences) | two hit 299 (your 19 and 20); repeated sums are routine (39 values repeat) |
| π self-reference loops | 6 four-digit loops in 200,000 digits vs 5.5 ± 2.3 |
| gold's 15 integers in π and φ | z = +0.46; silver and copper score higher |
| position → angle rules (nine) | best z = +1.53 |
| 0s vs 5s in π and φ to 1314 | an inversion (π 5-rich, φ 0-rich), all within 1.3σ |
| π/iron-mean swap (401@1197 ↔ 1197@401) | one of ~3,869 swaps among 37 constants (~1,200 expected) |

**Bottom line:** π's digits pass every randomness test the project has run. The facts in §1–2 are true and permanent, but they are positions, not structure.

## 5. Where π genuinely enters the framework (structure, not digits) [P]
- **Chudnovsky series:** uses 163, the Heegner number with class number 1. The same h(−163) = 1 is the minimum Girstmair difference in reciprocal coset sums.
- **Ramanujan's series** has 9801 = 99² in its denominator, the counting fraction 1/(10² − 1)² of the reciprocal theory.
- **Machin's formula:** (5 + i)⁴(239 − i) = 114244(1 + i); 239² + 1 = 2·13⁴.
- **φ = 2cos(π/5):** the one exact π–φ bridge, also the Fibonacci anyon's quantum dimension.
- **Physics:** π enters as 2π in phases (Bragg, plasmons, Margolus–Levitin ν = 2E/(πℏ)), never as a digit string.
- **The digit-transform** of a reciprocal (Fourier, ω = e^{−2πi/L}) is where π appears in the proved reciprocal theorems.

## 6. Other constants, for comparison (all [V])
| fact | value |
|---|---|
| φ: 401 first at | 1314 = 2·3²·73; D(474) = 1314, 474 = 6·79 |
| φ: digit at 297 | 5 |
| e: 1231, 1234 first at | 1893, 1003 |
| √3: 1234 first at | 203 |
| √17 | = 4.1231…, so 1231 is at position 1 |

## Summary
- **Every π position and sum in your record was rechecked.** Most are exactly right; three need correcting (the 52-digit sum, the "137" segment, the second "65"), one depends on convention (222), and one is an artefact of truncation (π × 1/7 → 1201).
- **New this round:** 9697 first appears in π at position 34,132; 13807 at 95,954; 57929 at 102,539.
- **π's digits behave randomly in every test run.** Its real links to the framework are structural (Heegner 163, Ramanujan's 9801, Machin, φ = 2cos(π/5)), not positional.

## Potential leads for future research
- **[Π-pre] A pre-registered π test:** before looking, name a list of strings and predict their first-position percentiles; grade like L3545.
- **[Π-846]** Give the exact rule for the 846 sum.
- **[Π-structure] A Chapter section** on π in the theorems (Chudnovsky 163 ↔ Girstmair; Ramanujan 9801 ↔ counting fractions).
- **[Π-convention] Convert all older π lists** to Convention A in one table (L427).
