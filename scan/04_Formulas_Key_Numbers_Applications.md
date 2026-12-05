# DCF Scan 04: Formulas, Key Numbers, and How Each Advances DCF
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 4 December 2026 (round L4001)

This is a working sheet. Full statements and proofs are in `handoff/H2_FORMULAS_THEOREMS.md` and Paper v0.38.

**Labels:**
- **[P]** proved;
- **[V]** verified by computation;
- **[lit.]** classical result.

---

## A. Formulas, grouped by what they let you do
### A1. Read a reciprocal without computing it
| formula | use |
|---|---|
| L = ord_n(10); digit d_{j+1} = (10r_j − r_{j+1})/n | the period, and digits from remainders |
| Σd = 9·Σr/n (Remark 1.1) | the digit sum from the remainder sum; balance ⟺ the remainders average n/2 |
| Terminus: R_n ≡ −n⁻¹ (mod 10ᵏ) | the last k digits of the period, instantly |
| Midy ⟺ 10^{L/2} ≡ −1 (mod n) ⟺ the even harmonics vanish | the half-complement test |
| Window w starts at position j + 1 ⟺ r_j ∈ [wn/10ᵏ, (w + 1)n/10ᵏ) (Prop 5) | an exact position search at any depth (BSGS / Pohlig–Hellman) |
| Midy–Martin: the blocks of a sum to a multiple of 10^a − 1 | marks chunk sums as forced |
| X_k = H(k)·R_k, \|H\|² = (101 − 20cos(2πk/L))/n² | the reciprocal as a filtered geometric signal |
| digit sum of 1/q = 4.5·(L − h(−q)) (K₂, Girstmair) | class numbers from digits (1/163 → 360) |
| Σd(a/q) − 4.5L = (9/k)·miss(a/λ₀) (Theorem X) | the decimal ↔ recurrence dictionary |

### A2. Recurrences, balance and fields
| formula | use |
|---|---|
| Fibonacci balanced ⟺ m = 5ᵏ (B); Lucas and Pell never (B_L, B_P) | balance classification |
| plus x(n+1) = ax + x(n−1): balanced ⟺ u.d. ⟺ odd p \| a² + 4 (BG) | which moduli a recurrence fills evenly |
| minus x(n+1) = ax − x(n−1): primes of a² − 4, a ≢ ±1 mod 9, the "six" exception (BG−) | the norm +1 family |
| mean lr(c + λu^k) = (q − 1)/2 + Σχ̄(λ)(B₁,χ − χ(−1)A_χ(c)) (M′) | reads L-values from a mean |
| h(D) = (h·R from the orbits) ÷ log(growth of x(n+1) = t·x(n) ± x(n−1)), with t² ∓ 4 = Du² (H2*) | **the class number of every quadratic field from integer recurrences** |
| cyclic cubic: h = the Eisenstein root-extraction depth (C3) | cubic class numbers and the fundamental-unit recurrence |

### A3. Gary's operators (see Scan 06)
- G preserves n mod 9.
- "Passes through 23" ⟺ n ≡ 23 (mod 90).
- D(n) = k·n − (10ᵏ − 9k − 1)/9; the D-orbit is 9 + 2ᵏ.

### A4. Chromatin (Manuscript 3)
- **Excess.** The observed share of anchored K⁺ genes minus the matched-null mean. The null for each gene is its 50 nearest neighbours in z(log length) and z(density); the p-value is dependence-aware.
- **Partner fraction.** The share of loops whose other end lies within 5 kb of a TSS (K⁺ 0.184 against matched 0.381, p = 0.0001).

### A5. Physics bounds (no free integers) [lit.]
- Landauer: kT ln 2 = 0.0185 eV at 310 K.
- Margolus–Levitin: 2E/(πℏ).
- Bekenstein: 2πRE/(ℏc ln 2).
- Pair production: 1.022 MeV.

### A6. Visual microphone
- Recoverable frequency f < fps/2.
- An alias of f appears at |f − k·fps|; for example, 150 Hz at 240 fps appears at 90 Hz.

## B. Key numbers (all recomputed)
| number | why it matters | status |
|---|---|---|
| **10001 = 73·137** | both primes have period 8; the only period-8 primes | [V] |
| **999 = 27·37** | 1/37 = 0.(027), 1/27 = 0.(037), 1/74 = 0.0(135) | [V] |
| **2701 = 37·73 = T₇₃** | period 24, digit sum 99; π position 165; D(2701) = 9697 | [V] |
| **9697 = prime(1197) = 401·24 + 73** | the closed loop | [V] |
| **401 = prime(79)** | π position 1197, φ position 1314 (= D(474), 474 = 6·79); 1/127 position 6 | [V] |
| **1197 = D(435) = D(T₂₉)** | the π position of 401 | [V] |
| **203 = 7·29** | first host of 1231 (position 65); period 84; digit sum 360 | [V] |
| **163** | h = 1 → 1/163 period 81, digit sum 360; Chudnovsky; the cubic field of conductor 163 has h = 4 | [V] |
| **196 883 = 47·59·71; 196 884** | Monster; Moonshine | [V] |
| **9 192 631 770 = 2·3²·5·7²·47·44 351** | the SI second | [V] |
| **545 140 134 = 2·3²·7·11·19·127·163** | Chudnovsky coefficient | [V] |
| **4989 = 3·1663** | period 1662, digit sum 7479; holds 8240128 (position 1546) and 2701 (position 778) | [V] |
| **23 + 90k** | the exact set Gary's reduction sends through 23 | [P] |
| **623 / 870** | pre-registered predictions passed (+3 split); biology audit 290/397 | record |
| **140/143, 48/48, 35/37, 149/181, 98.6%** | gene-finder code calls, pyrrolysine, energy tier, nerve chemistry, cryptochrome rule | blind record |
| **0.008, 0.002, 0.006** | Manuscript 3 p-values: ten cells (K⁺ set), all channels, WTC11 blind | record |

## C. Ways to apply and advance DCF (ranked by payoff per effort)
1. **Theorem H2* + C3 → a submission.** "Class numbers of quadratic and cyclic cubic fields from balance of integer recurrences" is the cleanest new mathematics. It needs a literature check (Girstmair; Hasse; saturation methods) and an outside number-theory reader. → Lead M-1.
2. **dcf_anchor.py → a reusable tool.** Any lab can ask "does my gene family sit at loop anchors?". The matched null and partner fraction are already coded inside the rounds. → Lead B-3.
3. **The pre-registration engine as the product.** The LEDGER plus the hash-before-run discipline and the 623/870 public record make a methods paper in their own right: "A verification protocol for LLM-assisted numerical research", with the quarantine pilot (Scan 07) as a new section.
4. **Phone toolkit as a classroom.** The visual microphone (Nyquist, aliasing), the gene finder, the class-number demos (option 22) and the position oracle all run offline.
5. **Exact position oracle.** Proposition 5 finds string positions in 1/n at depths of 10³⁸ in milliseconds. Offer it as a small web/phone service, and use it to settle "first host" claims instantly.
6. **Integer sequences.** Submit verified, novel sequences to OEIS after an absence check:
   - a(k) = least n whose period contains k;
   - triangular numbers by period;
   - star-grid sides.

## Summary
- The formulas fall into six working kits: reading reciprocals, recurrences and fields, Gary's operators, chromatin statistics, physics bounds and the visual microphone.
- All key numbers were recomputed today.
- The highest-payoff advances are a number-theory submission (H2*, C3), the dcf_anchor tool, the protocol paper and the offline phone classroom.

## Potential leads for future research
- **[F-1]** A one-page "formula card" PDF for the phone (Pydroid `help` menu).
- **[F-2]** A self-test row for every key number in §B (bundle 6.21).
- **[F-3]** An OEIS absence check for a(k), triangular-by-period and the 23 + 90k reduction classes.
