# DCF key numbers and formulas, with what each is good for
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 3 December 2026

**Labels:**
- **[P]** proved;
- **[V]** verified by computation (mpmath/sympy);
- **[B]** passed a blind test;
- **[D]** description only (true, but picked after looking);
- **[✗]** checked and false.

Positions use Convention A (position 1 = first digit after the point).

---

## 1. Core formulas
| formula | statement | status | use |
|---|---|---|---|
| **Period** | L = ord_n(10); 1/(pq) has period lcm(L_p, L_q) | [P] | predicts every period; 1/323 → lcm(16, 18) = 144 |
| **Terminus congruence** | R_n ≡ −n⁻¹ (mod 10^k); 1/n ends in q iff n·q ≡ −1 (mod 10^k) | [P] | period endings are determined (37·73 = 2701 ≡ 1, so 1/37 ends 27) |
| **Midy midpoint** | the digits at h, h+1 are ((p⁻¹ mod 10) − 1, 9) | [P] | midpoints depend only on p mod 10 |
| **Martin block sums** | if L = a·b, the b blocks sum to a multiple of 10^a − 1 | [P] (Midy 1836, Martin 2007) | explains 999-type sums |
| **Digit sum** | S(1/n) ≡ 0 (mod 9) when gcd(n, 9) = 1; = 9L/2 for Midy primes | [P] | sums are determined |
| **Spectral Midy** | even harmonics of a Midy period vanish | [P] | reciprocal = odd-harmonic "square-wave" signal |
| **Transfer function** | X_k = H(k)·R_k, with \|H(k)\|² = (101 − 20 cos(2πk/L))/n² | [P] | the digit sequence is a one-tap filter of the remainder sequence |
| **Stern–Brocot first occurrence** | s ∈ 1/n iff some r ∈ ⟨10⟩ has r/n ∈ [s/10^m, (s+1)/10^m) | [P], 11,100/11,100 | which reciprocal first contains a string (OEIS A399499) |
| **Nines criterion** | for 10^k ≤ n < 2·10^k: the period contains k nines ⇔ n is Midy | [P] | 101, 103, 109, 113 are the first Midy numbers above 100 |
| **Complement** | 0.(x ‖ 10^k−1−x) = (x+1)/(10^k+1) | [P] | 10⁴ + 1 = 73·137 explains the 73/137 pair |
| **Girstmair** | for index-2 primes, the coset digit sums differ by 9·h(−p) | [P] (1994), 15/15 verified | the class-number link; 43, 67, 163 give the minimum 9 |
| **Odd index ⇒ Midy** | an odd index φ(n)/L forces −1 ∈ ⟨10⟩ | [P], 235/235 | |
| **Λ law** | λ_b(c) = (c − 1 + gcd(c − 1, b))/(bc); maximum 2/(b + 1) | [P] | digit agreement of x and cx for normal x |
| **Star grids** | m² = S_n ⇔ 3(2n − 1)² − 2m² = 1; sides 1, 11, 109, 1079, 10681; m_k = (α^{2k+1} − α^{−(2k+1)})/(2√2), α = √3 + √2 | [P] | your 11 × 11 grid is the second member |
| **Mod-24 rule** | primes ≡ 13, 23 (mod 24) always divide a grid side; ≡ 5, 7, 17, 19 never | [P] | density 1/3 |
| **D (digit occupancy)** | D(n) = k·n − (10^k − 9k − 1)/9 for k-digit n | [P] | D(T₂₉) = 1197, D(T₇₃) = 9697 = prime(1197) |
| **G reduction** | G(n) = (first two digits summed) followed by the rest; G preserves n mod 9 | [P] | steps(n) = (digits − 1) + carries [V to 200,000] |
| **Pisano anti-periods** | F(n+30) ≡ −F(n) (mod 10); F(n+12) ≡ −F(n) (mod 9) | [P] | proves your wheel-of-60 (opposites sum to 10) and wheel-of-24 (opposites sum to 9) |
| **Wheel sums** | Fibonacci last digits over 60 terms sum to 280; digital roots over 24 terms sum to 117 | [V] | |
| **Triangular** | T₇₃ = 2701 = 37·73 = 3·T₃₆ + T₃₇; centroid label of T₇₃'s triangle = 1201 = prime(197) | [V] | |
| **Mirror-triangular** | n·rev(n) = T_rev(n) ⇔ n = 4·10^k − 3 (37, 397, 3997, …) | [P] | |

## 2. Key numbers and why they matter
| number | exact facts | status |
|---|---|---|
| **37, 73** | 37·73 = 2701 = T₇₃; 27·37 = 999; 73 is the unique Sheldon prime (Pomerance–Spicer 2019) | [P] |
| **73, 137** | 10⁴ + 1 = 73·137 (mutual cofactor pair); both have period 8; R₈ = 11·73·101·137 | [P] |
| **17, 5882353** | 10⁸ + 1, the second mutual pair | [P] |
| **2701** | T₇₃; period of 1/2701 = 24; one of exactly three triangular numbers with period 24 (2701, 37401, 862641); first in π at 165; π digits 1–611 sum to 2701 | [V] |
| **401, 1197** | 401 = prime(79); first in π at 1197; 1197 = D(T₂₉); 9697 = prime(1197) = D(T₇₃) | [V]; the π position is [D] (ordinary by its null) |
| **9697** | D(T₇₃); **first in π at position 34,132** (new, this round) | [V] |
| **144, 323** | 144 = F₁₂ = 12² (only square Fibonacci > 1); 323 = 17·19, the smallest q with period 144 | [P] |
| **121, 61** | 11² = S₅ (star) with centre 61 = H₅; Siamese 11 × 11 pairs sum to 122; magic constant 671 = 11·61 | [P] |
| **153** | T₁₇ = 1³ + 5³ + 3³; smallest triangular number with period 16 | [V] |
| **163** | Heegner number (h = 1); Chudnovsky's π series; minimum Girstmair difference | [P] |
| **196,883** | 47·59·71, the Monster's smallest faithful representation | [P] |
| **9,192,631,770** | 2·3²·5·7²·47·44351, the SI second (a defined count) | [V] |
| **φ** | φ = 2cos(π/5); the Fibonacci anyon quantum dimension, measured 1.60 (Xu et al. 2024) | [P]/[B] external |

## 3. Biology numbers (from blind tests)
| quantity | value | status |
|---|---|---|
| Iron ladder, 4 tiers | 35/37 blind, ρ = 0.962 | [B] |
| Nerve selectivity rules | 149/181 blind; Na/Ca swaps 4/23,994 | [B] |
| Cryptochrome TrpD rule | 98.6% of 2,564 proteins | [B] |
| Genetic code from raw DNA | 140/143 blind | [B] |
| K⁺ genes at CTCF anchors | p = 0.002–0.008 in 10 cell lines; 0.0008 in tissues | [B] |
| DNA hydrogen bonds | A–T 2, G–C 3, so 2 + GC per bp | [P] chemistry |

## 4. What does *not* carry meaning (retired)
- **Digit strings of measured quantities in chosen units:** isotope masses (z = 0.09 over 286 nuclides), spectral lines, lattice constants, ionisation energies. 21 property classes, mean z = −0.13.
- **Degrees vs integers:** 109.47° ≠ 109.
- **"Hub reciprocals", terminus pairs, midpoints:** these are theorems, so they are not surprises.

## 5. How to apply these to advance DCF
1. **Use the determined-quantities list** before calling anything a finding: periods, endings, midpoints, block sums, digit sums, nines.
2. **Use the theorems as instruments.** The transfer function and Stern–Brocot criterion turn "where is s?" into a discrete-log problem; publishable notes come from such characterisations.
3. **Turn number intuitions into pre-registered predictions** on unseen numbers (e.g., "triangular numbers with period 30 are …"), graded like the biology.
4. **Bridge to biology only through counts that are integers by nature:** codon counts, motif spacings, base-pair hydrogen bonds. Never through unit-dependent decimals.

## Summary
- **The proved toolset:** about twenty proved formulas, covering reciprocals (periods, endings, sums, spectra, first occurrences), the Λ law, the star grids, the D and G operators, and your Fibonacci wheels, now proved as Pisano anti-periods.
- **The key numbers** (37, 73, 137, 2701, 401, 1197, 9697, 144/323, 121/61, 153, 163) each have exact facts attached. Their π positions are true but ordinary.

## Potential leads for future research
- **[Determined-list tool]** A checker that flags any claim the theorems already determine.
- **[Pisano anti-period note]**.
- **[Pre-registered number predictions]** in fresh ranges.
- **[Integer-only biology bridges]**.
