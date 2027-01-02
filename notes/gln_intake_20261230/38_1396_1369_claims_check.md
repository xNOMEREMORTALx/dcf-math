# 38 — 1396 and 1369: what checks out, what is forced, what is not supported
*Gary NOMEREMORTAL Mason · DCF · 1 Jan 2027 · development; claims verified with mpmath (250,000 digits of π) and exact arithmetic; nothing enters the record*

## 1. Verified arithmetic
| claim | result |
|---|---|
| 1396 − 1369 = 27 | ✓ (1396 and 1369 are anagrams; any two anagrams differ by a multiple of 9, so 27 = 3·9 is forced) |
| 1369 = 37² | ✓ (37 is the prime behind your 703 = T(37) and 73rd-triangle items) |
| 496 = 1+2+…+31 | ✓ (also the third perfect number, 2⁴(2⁵−1)) |
| 1396 mod 900 = 496 | ✓ |
| 1/1396 has a period with digit sum 522 | ✓ (period 116, preperiod 2, digits sum 522 = 9·58) |
| 1396 first appears in π at position 31415 (after the decimal point) | ✓ |
| 4975 first appears in π at position 5535 | ✓ (5535…5538 sum 22,146; 22,146 ÷ 6 = 3691) |
| 31415+31416+31417+31418 = 125,666; ÷ 9 = 13,962.888… | ✓ |
| 1369 first appears at 3466; 496 at 1372; 522 at 534; 226 at 964; 109 at 206 | ✓ (for reference) |
| 4975 first appears at position 314159265 | **not verified**: needs 314 million digits of π; my workspace holds 250,000. Please check it against a π-search file or y-cruncher output. |

## 2. Things that are forced, not coincidences
- **522 from the period of 1/1396.** 1396 = 4·349 and the period of 1/349 is 116 (even), so Midy's theorem (proved in Lean earlier, `midy_even`) gives a digit sum of 9·116/2 = 522. Any such denominator gives 9 × half-period.
- **"1396 inside 13,962.888…".** The sum of four consecutive positions from p is 4p+6. With p = 31415 = π·10⁴ that is ≈ 4π·10⁴, and 4/9 of it ≈ (4π/9)·10⁴ = 13,962.6…, so the leading digits 1396 are 4π/9 = 1.3962…, a property of π and the position number 31415 alone, not an extra sign from 1396. The same holds for 139,626,340.667 (4π/9 × 10⁸): the leading 1396 repeats because position 314159265 is π·10⁸. The same is true of 1,256,637,066 ÷ 6 = 209,439,511 (2π/3 × 10⁸) and ÷ 3 = 418,879,022 (4π/3 × 10⁸): once a string sits at a position that begins like π, every arithmetic combination of those positions is a multiple of π.
- **22,146 ÷ 6 = 3691.** 22,146 = 4·5535 + 6, so it is divisible by 6 exactly when 5535 is divisible by 3 (it is, with probability 1/3). That the quotient 3691 is a permutation of the digits 1, 3, 6, 9 has chance about 24/9000 ≈ 0.27% for a given four-digit number, against a large set of numbers one could have examined.

## 3. How unusual is 1396 at 31415?
A given four-digit string first appears after position 31415 with probability (1−10⁻⁴)^31415 = 4.3%. Among the 10,000 four-digit strings in the first 250,000 digits of π, the strings whose first position spells a π-prefix are: 31 (at 5028), 314 (at 1558), **31415 (1396)**, and none for 3141, 314159, 3141592. So one of six π-prefix positions is occupied by a four-digit string (expected under chance: about 6 × 0.04 ≈ 0.3, with a larger count for the shorter prefixes). It is a mildly rare event (roughly a 1-in-3 to 1-in-4 chance for at least one of these six, and smaller for this specific prefix) that happened to be noticed; it is not evidence on its own.

## 4. Steps that do not hold as stated
- **"1369 reduces to 496."** Under the rule used for 1396 (add the leading two digits: 13 → 4), 1396 → 496 but 1369 → **469**, not 496. The two differ by 27, as expected. Only 1396 reduces to 496 by this rule.
- **"99 and 126, then adding the 1 gives 109 and 226."** 99 and 126 follow from merging the first two digits of 369 and 396 (3+6 = 9, then 9; 3+9 = 12, then 6). Adding "the 1 in the thousands" gives 1+99 = 100 and 1+126 = 127 if the 1 is a unit; 109 requires adding 10 and 226 requires adding 100. The two additions use different place values, so 226 = 225 + 1 is reached by choosing the place value that works.
- **The cascade 13,962.888 → 4,962.888 → 1,362.888 → 462.888 → 102.888 → 12.888 → 3.888 → 0.11888…** Each step adds the two leading digits (13 → 4, 49 → 13, 13 → 4, 46 → 10, 10 → 1, 12 → 3, 3.8 → 11…). This rule works on any number and ends in the same kind of decimal tail, so the end state ".11888…" carries no information about 1396. (It also is not a fixed rule: on the last steps it adds the integer 3 to the first decimal 8, which is a different rule from the earlier two-digit merge.)
- **139 + 626 + 340 + 6 = 1111.** *(Corrected 1 Jan 2027, after Gary's clarification.)* The 6 is the first decimal digit: 139,626,340.666… → .6 × 10 = 6, so 1105 + 6 = 1111 is exact as described; my first reading (6 × 10 = 60) was wrong. The arithmetic stands. Its chance content: with the three three-digit chunk sums of a random nine-digit number plus a random first decimal digit, a four-digit repdigit (1111…9999) is hit in **0.1%** of trials (simulated, 200,000 draws). It is a rare landing, but the chunking (groups of three), the choice to add the first decimal digit, and the target (a repdigit, 1111) were all chosen after seeing the number, so the 0.1% is not the right probability for the whole procedure. The leading digits of 139,626,340.67 themselves are 4π/9 × 10⁸ (above).
- **Position differences and sums** can be made to give many digit patterns; these rely on chunk choices made after the fact.

## 4b. Census of π-prefix positions (N38b, done for the first 250,000 digits)
Positions whose decimal starts with the first k digits of π, and how many four-digit strings first occur there (expected under chance = Σ e^(−P/10⁴) over those positions):
| prefix | positions | expected strings | observed |
|---|---|---|---|
| 31 | 1,111 | 126.5 | 109 |
| 314 | 111 | 12.6 | 10 |
| 3141 | 11 | 1.16 | 2 (31411 → 8825, **31415 → 1396**) |
| 31415 | 1 | 0.04 | 1 (1396) |
The counts at prefix lengths 2–4 match chance. Only the single position 31415 is a 4% event, and it is one of four nested prefix levels, so the expected number of such 4% "hits" across levels is about 0.16 even before allowing other targets (π's digit-pair echoes, e, φ, …). Suggestive of nothing beyond a modest coincidence.

## 5. What is left
Genuinely mathematical content in this thread: 496 = T(31) = perfect number; 1369 = 37²; 1396 = 1369 + 27; 522 = 9·58 from Midy; and the fact that 1396 first appears in π at the position spelled by π's first five digits (a 4% event). Everything else reduces to the arithmetic of 4π/9, or to rules that can be tuned.

## Summary
Eleven of your numerical claims verify exactly; one (4975 at position 314159265) needs a larger π file. Most of the remaining structure is forced by π-proportionality of positions (4π/9, 2π/3), by Midy's theorem (522) or by the fact that anagrams differ by multiples of 9. Two claims fail as stated (1369 → 496 by the same rule gives 469; 109 and 226 come from adding different place values); the 1111 step stands once the 6 is read as .6 × 10, and the digit-merging cascade has no fixed rule so its end state is not informative. The 1396-at-31415 event is a 4% coincidence worth noting but not a signal on its own.

## Potential leads for future research
- **[N38a Verify 314159265]** check 4975 at position 314159265 against a 314M-digit π file; I cannot do it here.
- **[N38b Echo census]** done for prefixes of π (section 4b); still open: echoes of e, φ, √2 and of the string's own digits.
- **[N38c Anagram pair rule]** test whether the 37² / T(31)-type relations (1369 and 496) give new content beyond 703 = T(37) already in the framework, e.g. T(n) vs n² differences: T(37) = 703, 37² = 1369, 1369 − 703 = 666 (already recorded), 703 + 666 = 1369.
- **[N38d Perfect numbers]** 6, 28, 496 as T(3), T(7), T(31): check whether the framework's centres 7 (28) and 31 (496) continue to T(127) = 8128; record as a development note.
