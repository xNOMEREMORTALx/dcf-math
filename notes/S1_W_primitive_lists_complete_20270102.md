# The primitive hydrogen interval lists are complete, and what the intervals are

**Gary NOMEREMORTAL Mason** · Digital Cosmos Framework · 2 January 2027

*Cross-reference: a parallel session reached the same completeness result independently the same day (`notes/hydrogen_harmonic_completeness_20270102.md`, enumeration to 10¹³). Its OEIS citation A362593 (0, 1, 4, 17, 63, 190, 545, …) also confirms the 190 eleven-smooth and 545 thirteen-smooth counts found here.*

**Development, not graded. No round number used. Record unchanged.** Leads closed: **[L4373-S1]** (completeness proofs) and **[L4381-W]** (wavenumber ratios). Not for medical use.

## 1. Completeness (lead L4373-S1): proved, by citation

A transition n₁ → n₂ of hydrogen has wavenumber R·(n₂² − n₁²)/(n₁n₂)². It is a *primitive S-limit pair* when gcd(n₁, n₂) = 1 and n₁, n₂, n₂ − n₁ and n₂ + n₁ are all S-smooth.

**Reduction.** If (n₁, n₂) is primitive, then n₁ + (n₂ − n₁) = n₂ is a solution of the S-unit equation x + y = z in pairwise coprime S-smooth positive integers (gcd(n₁, n₂ − n₁) = gcd(n₁, n₂) = 1). So every primitive pair comes from one of the S-unit triples, together with the extra condition that n₂ + n₁ is also S-smooth.

**The triples are known completely.** de Weger (1989, *Algorithms for Diophantine Equations*, Theorem 6.3) solved x + y = z in coprime 13-smooth integers: 545 solutions with x ≤ y. Exactly **63** of them are 7-smooth, the largest being **1 + 4374 = 4375** (OEIS A303332, which states this from de Weger's tract).

**Our enumeration agrees exactly.** `tools/dcf_sunit_enum.py` lists every coprime S-unit triple with z ≤ 10¹⁵ (33,406 seven-smooth numbers, 7 seconds):

| S | smooth numbers ≤ 10¹⁵ | coprime triples (x ≤ y) | largest | primitive hydrogen pairs |
|---|---|---|---|---|
| {2, 3, 5} | 6,466 | **17** | 3 + 125 = 128 | **8** |
| {2, 3, 5, 7} | 33,406 | **63** | 1 + 4374 = 4375 | **24** |
| {2, 3, 5, 7, 11} (z ≤ 10¹²) | 44,696 | **190** | 3584 + 14641 = 18225 | **54** |
| {2, …, 13} (z ≤ 10¹²) | 114,831 | **545** | 91 + 1771470 = 1771561 = 11⁶ | **124** |

The counts at 10¹⁵ are identical to those at 10⁵, and the 63 matches de Weger. The 13-smooth enumeration (to 10¹², 6 minutes) reproduces **all 545** of de Weger's solutions, an independent check of both his count and our code. Since the 17 five-smooth triples are the 7-smooth triples without a factor 7, both lists are covered by his theorem.

**Therefore:** the 8-pair 5-limit list (L4373) and the 24-pair 7-limit list (L4381) are **complete**. No primitive just-intonation or septimal hydrogen transition exists beyond n₂ = 9 and n₂ = 49 respectively. Every such transition is a smooth multiple of one of these. (The proof rests on de Weger's theorem as quoted by OEIS A303332; we have not re-derived his lattice-reduction bounds.)

## 2. What the intervals are (lead L4381-W)

`tools/dcf_wavenumber_intervals.py` prints the exact factor w = (n₂² − n₁²)/(n₁n₂)², its octave reduction, cents, (3, 5, 7) lattice coordinates, and the reciprocal 1/w octave-reduced. Full table (24 rows) below.

**The clean reading is the Lyman series.** For n₁ = 1, w = 1 − 1/n², so 1/w = n²/(n² − 1) is a **superparticular ratio**, and the ten primitive Lyman lines are exactly ten named intervals:

| line | 1/w | name |
|---|---|---|
| 1 → 2 | 4/3 | perfect fourth |
| 1 → 3 | 9/8 | major whole tone |
| 1 → 4 | 16/15 | diatonic semitone |
| 1 → 5 | 25/24 | chromatic semitone |
| 1 → 6 | 36/35 | septimal diesis |
| 1 → 7 | 49/48 | slendro diesis |
| 1 → 8 | 64/63 | septimal comma |
| 1 → 9 | **81/80** | **syntonic comma** |
| 1 → 15 | 225/224 | septimal kleisma |
| 1 → 49 | 2401/2400 | breedsma |

In words: the Lyman line from level n sits exactly a superparticular interval n²/(n² − 1) below the series limit. This is an **identity** (determined, not a finding). Which lines are 7-limit is decided by **Størmer's theorem** (1897) on consecutive smooth numbers: n − 1, n and n + 1 must all be 7-smooth, and the only such n are 2–9, 15 and 49 (48, 49, 50). So the list of named commas above is exactly the 7-limit superparticular squares, and it is finite for the same reason the pair list is.

Other series give the rarer names: 2 → 3 (Balmer-α) is 9/5 (just minor seventh) and 3 → 4 (Paschen-α) is 9/7 (septimal major third). The remaining pairs give unnamed 5- and 7-limit ratios.

### Full table

| n1 -> n2 | wavenumber factor w | w octave-reduced | cents | (3,5,7) of w | name | 1/w octave-reduced | name |
|---|---|---|---|---|---|---|---|
| 1 -> 2 | 3/4 | 3/2 | 702.0 | (1, 0, 0) | perfect fifth | 4/3 | perfect fourth |
| 1 -> 3 | 8/9 | 16/9 | 996.1 | (-2, 0, 0) | minor seventh (Pyth.) | 9/8 | major tone |
| 2 -> 3 | 5/36 | 10/9 | 182.4 | (-2, 1, 0) | minor tone | 9/5 | minor seventh (just) |
| 1 -> 4 | 15/16 | 15/8 | 1088.3 | (1, 1, 0) | major seventh | 16/15 | diatonic semitone |
| 3 -> 4 | 7/144 | 14/9 | 764.9 | (-2, 0, 1) | septimal minor sixth | 9/7 | septimal major third |
| 1 -> 5 | 24/25 | 48/25 | 1129.3 | (1, -2, 0) |  | 25/24 | chromatic semitone |
| 2 -> 5 | 21/100 | 42/25 | 898.2 | (1, -2, 1) |  | 25/21 |  |
| 3 -> 5 | 16/225 | 256/225 | 223.5 | (-2, -2, 0) |  | 225/128 |  |
| 4 -> 5 | 9/400 | 36/25 | 631.3 | (2, -2, 0) |  | 25/18 |  |
| 1 -> 6 | 35/36 | 35/18 | 1151.2 | (-2, 1, 1) |  | 36/35 | septimal diesis |
| 1 -> 7 | 48/49 | 96/49 | 1164.3 | (1, 0, -2) |  | 49/48 | slendro diesis |
| 2 -> 7 | 45/196 | 90/49 | 1052.6 | (2, 1, -2) |  | 49/45 |  |
| 3 -> 7 | 40/441 | 640/441 | 644.8 | (-2, 1, -2) |  | 441/320 |  |
| 5 -> 7 | 24/1225 | 1536/1225 | 391.7 | (1, -2, -2) |  | 1225/768 |  |
| 1 -> 8 | 63/64 | 63/32 | 1172.7 | (2, 0, 1) | octave-reduced 63/32 | 64/63 | septimal comma |
| 7 -> 8 | 15/3136 | 60/49 | 350.6 | (1, 1, -2) |  | 49/30 |  |
| 1 -> 9 | 80/81 | 160/81 | 1178.5 | (-4, 1, 0) |  | 81/80 | syntonic comma |
| 5 -> 9 | 56/2025 | 3584/2025 | 988.4 | (-4, -2, 1) |  | 2025/1792 |  |
| 7 -> 9 | 32/3969 | 4096/3969 | 54.5 | (-4, 0, -2) |  | 3969/2048 |  |
| 1 -> 15 | 224/225 | 448/225 | 1192.3 | (-2, -2, 1) |  | 225/224 | septimal kleisma |
| 9 -> 16 | 175/20736 | 175/162 | 133.6 | (-4, 2, 1) |  | 324/175 |  |
| 7 -> 25 | 576/30625 | 36864/30625 | 321.0 | (2, -4, -2) |  | 30625/18432 |  |
| 24 -> 25 | 49/360000 | 6272/5625 | 188.5 | (-2, -4, 2) |  | 5625/3136 |  |
| 1 -> 49 | 2400/2401 | 4800/2401 | 1199.3 | (1, 2, -4) |  | 2401/2400 | breedsma |

The (3, 5, 7) column gives each point's place on the 3-D just-intonation lattice. **Lead L4381-T** is done as `figures/hydrogen_primitive_7limit_lattice.png` (script `tools/dcf_fig_hydrogen_lattice.py`), plotting 1/w: the eight 5-limit pairs lie in the 7⁰ plane, the sixteen septimal ones at 7^±1, ±2 and (1 → 49) 7⁴.

## 3. Addendum (later on 2 January): the 11- and 13-limit lists (lead S1-c)

`data/hydrogen_primitive_pairs_13limit.csv` lists all **124** primitive 13-limit pairs with their prime limit, exact wavenumber factor, interval 1/w (octave-reduced) and cents: 8 are 5-limit, 16 more 7-limit, 30 more 11-limit and 70 more 13-limit. Complete by the same argument (all 545 of de Weger's 13-smooth triples reproduced).

The Lyman lines added at the 11- and 13-limits continue the superparticular pattern n²/(n²−1): 100/99, 121/120 (the 1 → 11 line, the "n = 11 shell" of L4241), 144/143, 169/168, 196/195, 441/440, 625/624, 676/675, 729/728, 3025/3024, 4096/4095, 4225/4224, 9801/9800 and, largest, **1 → 351 = 123201/123200** (350, 351 and 352 are all 13-smooth). Størmer's theorem again fixes the list.

## Files

- `tools/dcf_sunit_enum.py` — S-unit triple and primitive-pair enumeration (usage: `python3 -I dcf_sunit_enum.py 15 out.json`)
- `tools/dcf_wavenumber_intervals.py` — the interval table
- `data/hydrogen_primitive_pairs_13limit.csv` — all 124 primitive 13-limit pairs with intervals
- `tools/dcf_fig_hydrogen_lattice.py`, `figures/hydrogen_primitive_7limit_lattice.png` — the lattice figure

## Summary

Both primitive hydrogen interval lists are now proved complete, and the 11- and 13-limit lists (54 and 124 pairs) with them: every pair reduces to a coprime S-unit triple, de Weger's theorem gives exactly 63 seven-smooth triples (largest 1 + 4374 = 4375), and an independent enumeration to 10¹⁵ reproduces 17 and 63 and derives the same 8 and 24 pairs. The exact interval table shows the ten primitive Lyman lines are the superparticular ratios n²/(n² − 1) from the perfect fourth down to the syntonic comma (1 → 9) and the breedsma (1 → 49), a finite list fixed by Størmer's theorem. All of it is integer arithmetic; none of it is a physical claim beyond the Rydberg formula.

## Potential leads for future research

- **[S1-c done, see §3]** The 124-pair table is in `data/`. **[S1-b]** The 11-limit and 13-limit lists follow from the same theorem: **54** and **124** primitive hydrogen pairs (largest upper levels n₂ = 135, from (121, 135), and n₂ = 351, from (1, 351)), complete because our enumeration reproduces all 545 of de Weger's 13-smooth triples. A table of them, with intervals, is the next small step.
- **[W-b music chapter]** The Lyman-line comma table (fourth → syntonic comma → breedsma) is the cleanest single exhibit for "hydrogen and tuning": exact, finite, and entirely number theory.
- **[E47b into the audit policy]** Still open from L4381.
