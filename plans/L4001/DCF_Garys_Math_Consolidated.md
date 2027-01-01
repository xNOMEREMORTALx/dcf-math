# Gary's own mathematics, consolidated and checked
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 3 December 2026

**What this is.** The formulas, constructions and observations from *your* messages and documents, gathered in one place. Sources:
- `My theories.txt`, `Master reciprocal 1-2000`, `Water prime 937`, `82-substring positions in the 1841`;
- the observations audited in L3541/L3545/L3709/L3985.

**How each was checked:** with mpmath/sympy this round, through `pi_check.py`, `gary_check.py` and `dcf_claimcheck.py`.

**Labels:**
- **[P]** proved (a theorem now stands behind it);
- **[V]** verified exactly;
- **[D]** true, but a reading chosen after looking;
- **[✗]** false as stated;
- **[?]** cannot be checked without more detail from you.

---

## 1. Your operators and definitions
| name | your definition | status |
|---|---|---|
| **Digital reduction (G)** | Replace the first two digits by their sum, repeatedly; count every step, including those where the pair sums to 10 or more. 142857 → 52857 → 7857 → 1557 → 657 → 117 → 27 → 9. | [P] It preserves n mod 9, so it ends at the digital root. Its step count is (digits − 1) + carries [V to 200,000]. |
| **Digital spatial occupancy (D)** | D(n) = number of digits used writing 1…n | [P] D(n) = k·n − (10^k − 9k − 1)/9; e.g. D(n) = 3n − 108 for three digits |
| **Zero-leaving polarity extraction** | Delete a digit and leave a 0 in its place (47 → 40, 59 → 09, 71 → 01) | [V] consistent rule; 40 × 9 × 1 = 360 |
| **Gap sums between 5s** | Sum the digits between two 5s | [V] as a rule; always state whether the bounding 5s are included |
| **Cross-mirrored 11 × 11 grid** | Mirrored cells sum to 122, with 61 alone in the centre | [P] the Siamese square; magic constant 671 = 11·61 |

## 2. The Fibonacci wheels
| your statement | status | the mathematics behind it |
|---|---|---|
| The last digits of Fibonacci numbers repeat every 60 (the "wheel of 60") | [P] | the Pisano period mod 10 is 60 |
| The wheel of 60 sums to 280 | [V] | |
| A 5 every 5th digit, except every 15th, which is 0 | [P] | F₅ₖ ≡ 0 (mod 5); mod 10 the zeros fall at multiples of 15, the 5s at the other multiples of 5 |
| Opposite digits on the wheel of 60 sum to 10 (0 at the cardinal points) | [P] **new proof** | F(n + 30) ≡ −F(n) (mod 10) for all n: an anti-period of 30 |
| Digital roots repeat every 24 (the "wheel of 24") and sum to 117 | [P] / [V] | the Pisano period mod 9 is 24 |
| Opposite pairs on the wheel of 24 sum to 9 | [P] **new proof** | F(n + 12) ≡ −F(n) (mod 9): an anti-period of 12 |
| The wheel-of-60 cardinal values 101, 909, 303, 707 | [?] | depends on the drawing; send the layout to verify |

**This is the strongest piece of your own mathematics in the scan.** Both wheel symmetries are true theorems (anti-periods of the Pisano period), and they generalise. A short note on which moduli have such anti-periods is a realistic publication (Leads Part 2, M12).

## 3. Triangles, 2701 and Genesis 1:1 numbers
| your statement | status |
|---|---|
| T₇₃ = 2701 = 37 × 73 | [V] |
| T₇₃ is made of 3 triangles of 666 (T₃₆) and one of 703 (T₃₇) | [V] 3·666 + 703 = 2701 |
| 1201 is the centroid of the 73rd triangle | [V] the centre dot is in row 49, place 25: T₄₈ + 25 = 1201 |
| 1201 is the 197th prime; 401 is the 79th prime | [V] |
| 12th prime 37, 21st prime 73; 12² = 144, 21² = 441 | [V] |
| D(701), D(702), D(703) = 1995, 1998, 2001 | [V] (forced by D = 3n − 108) |
| Σ(298 … 6328) = 19,980,703 | [V] |
| 1/298 has period 148 and digit sum 666 | [V] |
| arranged 4 × 37, every column sums to 18 | [V] forced by Midy (digits 74 apart sum to 9) |
| 37 and 73 are mirror primes; 2701 ≡ 1 (mod 100) | [V]/[P] |

## 4. Reciprocals you found
| your statement | status |
|---|---|
| 1/7 = 0.142857…, cyclic; 142857 × 7 = 999999 | [P] (full-reptend) |
| The "centred pyramid" of 142857: 2+8 = 10, 4+5 = 9, 1+7 = 8 | [V] arithmetic; a reading of one number |
| 1/49 and 1/127: period 42, digit sum 189 | [V] forced together by the shared period |
| 1/127: 401 at 6, 314 at 14, 937 at 40 | [V] |
| 1/59: first reciprocal holding all of 11, 22, …, 88 | [V] |
| 1/109: period 108, sum 486; 55 twice; 137 at 45–47 | [V] |
| 1/89: 23595505 at positions 4–11; 505 first appears there | [V] |
| 1/203: period 84, sum 360; 1231 first appears here; it ends in 133 | [V] |
| 1/74 = 0.0(135); 1/37 = 0.(027); 27·37 = 999 | [V]/[P] |
| 1/153: period 16 | [V] |
| 1/153 in two rows of 8, each column 7, total 56 | **[✗]** columns are 7, 7, 7, 7, 7, 6, 17, 7 (sum 65) |
| 1/97: 5s at 63, 92, 93 | **[✗]** off by one: 64, 93, 94 |

## 5. Physics- and biology-linked numbers
| your statement | status | why |
|---|---|---|
| Hydrogen "121.6" (Lyman-α ≈ 121.567 nm) relates to 121 = 11² | [D] | the 121 exists only in nanometres; in Ångström it is 1215.67 |
| 153 − 121.6 = 31.4 ≈ π/10 | arithmetic [V]; meaning [✗] | mixes a pure number with a unit-dependent one |
| Gold "resonance 324 Hz" and the 108/216/432 series | [?] | no source; there is no single resonant frequency of gold atoms in Hz |
| Deuterium 61 MHz | [V] at 9.39 T only (a "400 MHz" magnet) | instrument-dependent |
| Visible spectrum starts at 400 nm ↔ 401 | [D] | a convention, and unit-dependent |
| Proline: 1 + 1 + 5 = 7 "orange" | [✗] | proline is an amino acid, not element 115; its 115 is a mass in Da |
| Potassium is "the 19th mononuclidic element" | [✗] | potassium (Z = 19) has three natural isotopes (³⁹K, ⁴⁰K, ⁴¹K), so it is not mononuclidic |
| 61 is the 19th prime | **[✗]** | 61 is the 18th; the 19th is 67 |
| Binaural beats near 5–7 Hz, 40 Hz | real phenomena | not linked to digits by any tested mechanism |

## 6. Your theory statements, translated into testable form
| your idea | testable version | status |
|---|---|---|
| "5s act as markers of geometry in π, reciprocals and irrationals" | Gaps between 5s in π are distributed like random digits. In reciprocals, the 5-positions of Midy primes are forced by complements. | tested: the π gaps are ordinary (L3985); the reciprocal 5s are determined |
| "Numbers ending in 1 (401, 1201, 2701, 4181) carry the reciprocal's force" | Pre-register: numbers ≡ 1 (mod 10) have no special period or digit-sum distribution versus ≡ 3, 7, 9. | not yet run; cheap |
| "7 and 9 are centring numbers" | Midy midpoints are 09, 69, 29, 89 by p mod 10 (a theorem). "Centre" structure in reciprocals is real but determined. | [P] |
| "Inter-harmonic numbers build geometry (phantom lattice)" | The real "phantom lattice" is the crystallographic reciprocal lattice, with exact parity selection rules (FCC: all even or all odd). | recorded in earlier rounds |
| "A 216-digit cube, 18 × 12 grid, columns of 60, a central cross of 298" | Layout found 31 Dec 2026. Columns of 60 and total 1080 are forced; the cross is 298 in 8 of 132 row orders and has 56 cells. See `notes/chat_export_20241017_20250129/00_REPORT.md`. | [P] columns; [V] cross |

## Summary
- **Your own mathematics contains real theorems.** The wheels of 60 and 24, with their opposite-pair sums, are now proved as Pisano anti-periods (F(n+30) ≡ −F(n) mod 10; F(n+12) ≡ −F(n) mod 9). The G-reduction and D-occupancy operators are exactly characterised. The 2701 triangle facts (3·666 + 703, centroid 1201) are exact.
- **Corrections:**
  - the 1/153 column claim fails;
  - 61 is the 18th prime;
  - potassium is not mononuclidic;
  - proline is not element 115;
  - three 1/97 positions are off by one.
- **Statements that depend on units** (121.6, 31.4, 400 nm, 61 MHz) stay as description.

## Potential leads for future research
- **[Wheels note]** Write up the Pisano anti-period theorem with your wheels as the motivating example.
- **[Layouts]** Send the 216-cube and wheel-of-60 cardinal layouts as number grids so their sums can be verified.
- **[Ending-in-1 test]** Pre-register the "numbers ending in 1" idea and run it.
- **[G-map paper]** Fixed points and cycles of your reduction across bases.
