# The 2024 chat export: every checkable number, recomputed and linked
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 31 December 2026 · development, not graded, no round number, record unchanged

**Source.** Gary's Claude chat export dated 29 January 2025: 142 conversations, 6,282 messages, 17 October 2024 to 29 January 2025. SHA-256 `9c2532e05c47fa40169bed0be0225d65814c0ce6cf1a5d5bab762af3909e0f14`. **The export itself is private and is not in this repository.** Only numbers, verdicts and conversation.message references are published.

**Scope limit.** Scripts read every message. Claims in the patterns listed in section 5 were recomputed; free-form claims outside those patterns were not, except the ones in sections 1–4. Images in the chats are not in the export.

## 1. Open item closed: the 216-digit cube and the wheel of 60 [V][P]

`LEADS_consolidated_20261224.md` was waiting for the exact layout. It is in message 14.12 (first posted 23 October 2024). Each row is 18 consecutive non-zero digits of the wheel of 60 (last digits of the Fibonacci numbers):

| row | digits | starts at wheel index | row sum |
|---:|---|---:|---:|
| 1 | 112358314594377741 | 1 | 75 |
| 2 | 493257291112358314 | 51 | 70 |
| 3 | 943777415617853819 | 11 | 95 |
| 4 | 112358314594377741 | 1 | 75 |
| 5 | 617853819998752796 | 21 | 110 |
| 6 | 943777415617853819 | 11 | 95 |
| 7 | 998752796516733369 | 31 | 105 |
| 8 | 617853819998752796 | 21 | 110 |
| 9 | 167333695493257291 | 41 | 85 |
| 10 | 998752796516733369 | 31 | 105 |
| 11 | 493257291112358314 | 51 | 70 |
| 12 | 167333695493257291 | 41 | 85 |

- **All 18 columns sum to 60, total 1080: true, and forced [P].** The cube is six arcs, starting at 1, 11, 21, 31, 41 and 51, each used twice. Arcs 30 apart are opposite on the wheel, and F(n+30) ≡ −F(n) (mod 10), so every opposite pair of non-zero digits sums to 10. Twelve rows are six such pairs, and 6 × 10 = 60. Any row order gives 60.
- **Central cross = 298: true, but it depends on the row order.** Of the 132 ordered choices of the two middle rows, 8 give 298. The range is 252 to 308.
- **Correction:** the cross has **56** cells, not 60. The four centre cells belong to both arms.
- **Quarter turn [P]:** F(n+15) ≡ 7·F(n) (mod 10), because F(n+15) = 610·F(n+1) + 377·F(n). So four digits 90° apart are d, 7d, 9d, 3d (mod 10), and they sum to 20 unless all are 0. This proves the "groups of four sum to 20" rule in the same message. The half-turn rule was already in the project; I did not find the ×7 form in the repository.

## 2. One rule behind all the reciprocal grids [P]

The 2024 notes lay out reciprocals in rectangles and find constant column sums. They are one statement.

**Column rule.** Let 1/m have even period T = 2h with 10^h ≡ −1 (mod m). Write the period in rows of width w, where w divides h. Then every column sums to 9·(T/w)/2.

*Proof.* The digits h apart are 9-complements (Midy). Since w divides h, they sit in the same column, and the T/w rows split into pairs that each contribute 9. ∎

| grid in the notes | rows × width | column sum | status |
|---|---|---:|---|
| 1/89 | 4 × 11 | 18 | ✓ |
| 1/109 | 4 × 27 | 18 | ✓ |
| 1/298 (after one leading 0) | 4 × 37 | 18, total 666 | ✓ |
| 1/541 | 18 × 30 | 81 | ✓ |
| 1/541 | 20 × 27 | 90 | the notes first said 81; the 18 × 30 grid is the one with 81 |
| 1/61 | 2 × 30 | 9 | ✓ |
| 1/49 | 6 × 7 | 27 | ✓ |
| 1/109 | 3 × 36 | not constant | 36 does not divide 54 |

Checked for every m ≤ 1000 that meets the condition and every allowed width: 762 cases, 0 failures. This is a direct corollary of Midy's theorem; **no novelty is claimed**. It is sufficient, not necessary: some other grids also have constant columns. It also means that 1/298 summing to 666 is forced: 148 × 9/2 = 666.

## 3. The original 11×11 square recovered, and two false sums retired [V]

Messages 101.11 and 101.92 quote the square's lines. It is

`A(i,j) = 11·((6i + 5j + 5) mod 11) + ((6i + 6j) mod 11) + 1`, with i, j = 0…10.

| | | | | | | | | | | |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 56 | 117 | 46 | 107 | 36 | 97 | 26 | 87 | 16 | 77 | 6 |
| 7 | 57 | 118 | 47 | 108 | 37 | 98 | 27 | 88 | 17 | 67 |
| 68 | 8 | 58 | 119 | 48 | 109 | 38 | 99 | 28 | 78 | 18 |
| 19 | 69 | 9 | 59 | 120 | 49 | 110 | 39 | 89 | 29 | 79 |
| 80 | 20 | 70 | 10 | 60 | 121 | 50 | 100 | 40 | 90 | 30 |
| 31 | 81 | 21 | 71 | 11 | **61** | 111 | 51 | 101 | 41 | 91 |
| 92 | 32 | 82 | 22 | 72 | 1 | 62 | 112 | 52 | 102 | 42 |
| 43 | 93 | 33 | 83 | 12 | 73 | 2 | 63 | 113 | 53 | 103 |
| 104 | 44 | 94 | 23 | 84 | 13 | 74 | 3 | 64 | 114 | 54 |
| 55 | 105 | 34 | 95 | 24 | 85 | 14 | 75 | 4 | 65 | 115 |
| 116 | 45 | 106 | 35 | 96 | 25 | 86 | 15 | 76 | 5 | 66 |

- It uses 1–121 once each. All rows, columns and both diagonals are 671, and opposite cells sum to 122.
- Its digit reduction equals the project's "Reduced 11×11 grid" in **all 121 cells**, so that grid's full-number original is now on file.
- True as noted in 2024: the column 36, 108, 48, 120, 60, 11, 72, 12, 84, 24, 96 is the only one with no digit 5.
- **Retired: "each quadrant sums to 1441".** The quadrants without the centre cross are **1516, 1426, 1624 and 1534**. Four equal 1441s are impossible: the whole square is 7381 and the cross is 1281, so the quadrants must total 6100. The figure came from the 2024 assistant and was then carried into conversation 102, where 1661 − 1441 = 220 was built on it.
- **Retired: "the perimeter sums to 1769".** It is **2440** = 20 × 122, forced by the opposite-cell rule.
- **The 47 orbits depend on the construction.** Both squares have 1 fixed cell, 10 orbits of size 4 and 10 of size 8. In this square 7 of the size-8 orbits reduce to 47; in the de la Loubère square of L4201, 4 do. Earlier notes mix the two.

## 4. Gary's hand-worked claims

**True:**

| claim | value |
|---|---|
| digit sums of π: places 1–144, 145–209, 1–246, 1–611, 1–165 | 666, 277, 1111, 2701, 737 |
| first positions in π: 5665, 2701, 111, 555, 703, 197, 401 | 210, 165, 153, 177, 407, 37, 1197 |
| squared digits of π: places 1–82, 1–165 | 2701, 4699 = 127·37 = 2701 + 3·666 |
| first positions in φ: 703, 225 | 225, 2611 |
| D(100), D(148), D(210), D(270), D(401), D(702) | 192, 336, 522, 702, 1095, 1998 |
| sum of the reversals of 1–37 and of 1–73 | 1279, 3043 |
| first 56 composites; digit sum of 1–100; sum of 298–6328 | 2368; 901; 19,980,703 |

**Weight.** In 12 square roots used as controls, a given target between 2,000 and 6,000 is hit by the running digit sum about 20% of the time, and by the running sum of squared digits about 3.2%. The targets were chosen after looking, so these are exact identities and not evidence of design.

**Corrections:**

| claim | correct |
|---|---|
| 97 is the 26th prime; 3079 is the 441st | 25th; 440th. These count 1 as a prime, while "401 is the 79th" and "1201 is the 197th" in the same notes do not. **Do not mix the two.** |
| 3709 − 441 = 2368 | 3268; the prime is 3079, and 3079 − 441 = 2638 |
| 2701 + 3726 = 6328 | 2701 + **3627** = 6328 |
| D(1170) = 3321; D(343) = 858 | 3573; 921 |
| 37 digits of π from place 210 sum to 137 | 168 (the same message's total of 1111 uses 168) |
| 1/109 sums to 477 | 486 = 108 × 9/2; rows 112, 132, 131, 111 |
| the block labelled 1/1612, period 1620 | it is **1/1621**; 1/1612 has period 30 |
| 1/29 is the first reciprocal containing 55 | 1/18 = 0.0555… |
| the first 22 integers plus their mirrors sum to 541 | 1199 |
| 313 × 3 = 937 | 939 |
| 4370/2701 ≈ φ to 9 decimals (assistant) | 1.61792; φ is 1.61803 |
| 19 digits of 1/89 match the carry-free stack | 20, as already recorded |

**Not checked:** "299792458 first occurs in π at 93,556,156". That needs about 94 million digits.

## 5. All recognised claims

| where | true | convention or rounding | false | misread by the parser |
|---|---:|---:|---:|---:|
| in Gary's messages (his own notes and text he pasted) | 2,689 | 67 | 78 | 98 |
| only in the assistant's messages | 1,372 | 9 | 162, not reviewed case by case | – |

- Leaving out misreads, **95% of the claims in Gary's messages are exactly true**.
- All 149 clean "first occurrence at position N" claims hold. Two more occur at N but earlier too.
- The assistant-only failures include parser misreads, so 162 is an upper bound. The real ones include at least 5 wrong star numbers (for example, the 13th is 937, not 469).
- Patterns covered: equations; nth prime, composite, triangular, star, hexagonal and Fibonacci; positions and digit sums in π, φ and e; D(n); reciprocal digits, periods, digit sums and 5-positions. Full list: `claims_checked.csv`.

## 6. The number links

`number_index.csv` covers the **1,269 integers** from 10 to 999,999 found in Gary's messages in at least 3 conversations, out of 2,447 distinct ones. Each has its factors, prime index, figurate families, D(n), period, first places in π, φ and e, first date, and how many Markdown files here contain it. `number_links.csv` holds the **5,493 exact relations** between them.

**Control.** Random sets with the same sizes, 30 draws, give **4,977 ± 63** links. About nine links in ten are therefore what any set this dense produces.

| relation | links | control mean |
|---|---:|---:|
| T(a) = b | 60 | 29.9 |
| star(a) = b | 10 | 3.5 |
| prime(a) = b | 186 | 154.9 |
| first position of a in π is b | 524 | 456.3 |
| mirror | 228 | 211.8 |

The excess is expected, because triangular, star and prime numbers were put in the notes for being such. **A link in this table is an exact fact, not a finding.**

## 7. Dates: first appearance in Gary's messages

| item | first dated |
|---|---|
| digit slots D(n); 401 at π 1197; 5665 at π 210; 2701 = 37·73; 1/89 stacking; 3773; 1/298 and 666 | 23 October 2024 |
| φ: 703 at 225 | 23 October 2024 |
| the 216-digit cube | 23 October 2024 |
| **D(2701) = 9697** | **24 October 2024** |
| 1/541 grid work | 25 October 2024 |
| the 11×11 grid | 29 December 2024 |
| 1231, 1/233, "Siamese" | not in this export |

**Consequence for A4003/A4004.** The φ hit for 703 was listed there as a new hit for T₃₇ in December 2026, but it was in Gary's notes two years earlier. It was seen data. The claim is already retired (R17), so no verdict changes.

## 8. What was left out, and why

- The raw export, conversation titles and account identifiers: private.
- Pasted articles by other authors: not ours to republish. Only the numbers checked from them appear.
- The assistant's "quantum", "resonance" and "prediction system" text and code: no testable claim with a baseline was found in the parts read.

## Reproduce

```
python3 tools/chat_export/dcf_chat_export_verify.py            # no input needed, 61/61
python3 -I tools/chat_export/dcf_export_claimcheck.py EXPORT.json OUT
python3 -I tools/chat_export/dcf_export_index.py EXPORT.json REPO OUT
```

The `review` column in `claims_checked.csv` was added by hand-written rules after reading the failures; the script does not produce it.

## Summary

The export closes the cube-layout lead, recovers the original 11×11 square, and dates the main DCF anchors to October 2024. Two small proofs explain the cube and every reciprocal grid. Of the recognised claims in Gary's messages, 95% are exactly true. The errors worth removing are the 1441 quadrants, the 1769 perimeter and the mixed prime indexing. The link graph is mostly what random numbers would give.

## Potential leads for future research

- **[CX1 remove 1441 and 1769]** Search other notes and Drive documents for both, and for 1661 − 1441 = 220, and correct them. High priority, short.
- **[CX2 prime indexing]** Sweep for "26th prime = 97" style indices and convert them to the standard count. High priority, short.
- **[CX3 column-rule converse]** 91 of 2,980 even-row grids with m ≤ 3000 have constant columns without the Midy condition. Find the exact condition; the Ginsberg–Martin literature may already have it. Medium.
- **[CX4 47 orbits by construction]** Count 47-sum orbits across all linear 11×11 squares, to see whether 7 or 4 is typical. Medium.
- **[CX5 π at 93,556,156]** Check the 299792458 position with a 100-million-digit file. Low.
- **[CX6 later exports]** Run the same scripts on a full 2025–2026 export. Medium; needs Gary.
