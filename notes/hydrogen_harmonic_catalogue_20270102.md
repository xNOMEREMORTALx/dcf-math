# The harmonic hydrogen transitions as musical intervals (leads L4381-W, L4381-T, partial L4373-S1)
**Gary NOMEREMORTAL Mason** · Digital Cosmos Framework · 2 January 2027 · **catalogue note: exact arithmetic, no statistics, not graded**

L4377 and L4381 established that every 5-limit or 7-limit hydrogen transition is a smooth multiple of a short list of primitive pairs: 8 pairs at the 5-limit and 24 at the 7-limit. This note:

- writes each primitive pair as an exact interval;
- places it on the Tonnetz lattice;
- proves the Lyman part of both lists complete.

All values are ratios, so they are identical in every unit system.

## 1. The Lyman series: each line sits a superparticular interval below the series limit

For the Lyman series (n₁ = 1), the wavenumber is ν = R(1 − 1/n²) and the series limit is R. So

> **limit ÷ line = n² / (n² − 1) = n² / ((n − 1)(n + 1)),** a superparticular ratio (m + 1)/m with m = n² − 1.

| n | limit : line | interval | cents | limit |
|---|---|---|---|---|
| 2 | 4/3 | perfect fourth | 498.0 | 5 |
| 3 | 9/8 | major whole tone | 203.9 | 5 |
| 4 | 16/15 | diatonic semitone | 111.7 | 5 |
| 5 | 25/24 | chromatic semitone | 70.7 | 5 |
| 6 | 36/35 | septimal quarter-tone (diesis) | 48.8 | 7 |
| 7 | 49/48 | slendro diesis | 35.7 | 7 |
| 8 | 64/63 | septimal comma (Archytas) | 27.3 | 7 |
| 9 | **81/80** | **syntonic comma** | 21.5 | 5 |
| 15 | 225/224 | septimal kleisma | 7.7 | 7 |
| 49 | 2401/2400 | breedsma | 0.7 | 7 |

In words: Lyman-α sits a perfect fourth below the ionisation limit, Lyman-β a whole tone below it, and the 9th line exactly one syntonic comma below it. The syntonic comma is the tuning gap between Pythagorean and just intonation.

### Theorem (completeness of the Lyman lists)

**Statement.** The Lyman pair (1, n) is 5-limit (or 7-limit) exactly when n²/(n² − 1) is a 5-smooth (or 7-smooth) superparticular ratio. This holds because n, n − 1 and n + 1 are all smooth if and only if n² and n² − 1 are.

**Proof.**
- Størmer's theorem (Størmer 1897) says that for any finite set of primes, only finitely many superparticular ratios (m + 1)/m have m and m + 1 smooth.
- Lehmer's method (Lehmer 1964) computes those lists completely: **10** ratios for {2, 3, 5}, largest 81/80, and **23** ratios for {2, 3, 5, 7}, largest 4375/4374.
- Reproduced here by exhaustive enumeration to 10¹²: 10 and 23.
- The Lyman pairs are exactly the members of those lists whose numerator is a square: **5 at the 5-limit** (n = 2, 3, 4, 5, 9) and **10 at the 7-limit** (n = 2–9, 15, 49). ∎

So the Lyman part of L4373-S1 is **proved**. The non-Lyman pairs (n₁ ≥ 2) still rest on exhaustive search: to n₂ = 3,000 at the 5-limit and 200,000 at the 7-limit.

## 2. All primitive pairs: ν/R, octave-folded interval, Tonnetz coordinates

The columns:
- **ν/R** = 1/n₁² − 1/n₂², the wavenumber as a fraction of the Rydberg constant.
- **Folded:** ν/R multiplied by a power of 2 to bring it into one octave [1, 2).
- **(3, 5, 7):** the exponents of 3, 5 and 7 in ν/R, which give its position on the Tonnetz lattice.
- **✓5** marks a 5-limit pair. Every pair in the table is 7-limit.

| n₁→n₂ | ν/R | folded | cents | (3, 5, 7) | ✓5 |
|---|---|---|---|---|---|
| 1→2 | 3/4 | 3/2 | 702.0 | (1, 0, 0) | ✓ |
| 1→3 | 8/9 | 16/9 | 996.1 | (−2, 0, 0) | ✓ |
| 2→3 (Balmer-α) | 5/36 | 10/9 | 182.4 | (−2, 1, 0) | ✓ |
| 1→4 | 15/16 | 15/8 | 1088.3 | (1, 1, 0) | ✓ |
| 3→4 (Paschen-α) | 7/144 | 14/9 | 764.9 | (−2, 0, 1) | |
| 1→5 | 24/25 | 48/25 | 1129.3 | (1, −2, 0) | ✓ |
| 2→5 | 21/100 | 42/25 | 898.2 | (1, −2, 1) | |
| 3→5 | 16/225 | 256/225 | 223.5 | (−2, −2, 0) | ✓ |
| 4→5 (Brackett-α) | 9/400 | 36/25 | 631.3 | (2, −2, 0) | ✓ |
| 1→6 | 35/36 | 35/18 | 1151.2 | (−2, 1, 1) | |
| 1→7 | 48/49 | 96/49 | 1164.3 | (1, 0, −2) | |
| 2→7 | 45/196 | 90/49 | 1052.6 | (2, 1, −2) | |
| 3→7 | 40/441 | 640/441 | 644.8 | (−2, 1, −2) | |
| 5→7 | 24/1225 | 1536/1225 | 391.7 | (1, −2, −2) | |
| 1→8 | 63/64 | 63/32 | 1172.7 | (2, 0, 1) | |
| 7→8 | 15/3136 | 60/49 | 350.6 | (1, 1, −2) | |
| 1→9 | 80/81 | 160/81 | 1178.5 | (−4, 1, 0) | ✓ |
| 5→9 | 56/2025 | 3584/2025 | 988.4 | (−4, −2, 1) | |
| 7→9 | 32/3969 | 4096/3969 | 54.5 | (−4, 0, −2) | |
| 1→15 | 224/225 | 448/225 | 1192.3 | (−2, −2, 1) | |
| 9→16 | 175/20736 | 175/162 | 133.6 | (−4, 2, 1) | |
| 7→25 | 576/30625 | 36864/30625 | 321.0 | (2, −4, −2) | |
| 24→25 | 49/360000 | 6272/5625 | 188.5 | (−2, −4, 2) | |
| 1→49 | 2400/2401 | 4800/2401 | 1199.3 | (1, 2, −4) | |

**Tonnetz pattern (exact).** Each lattice coordinate is *either* zero or positive, or a *negative even* number. It is never a negative odd number.

*Proof.* For coprime n₁, n₂, the factors n₂ ± n₁ share no prime with n₁n₂. So for each prime p, the exponent v_p(ν/R) = v_p((n₂ − n₁)(n₂ + n₁)) − 2·v_p(n₁n₂) comes from only one side. It is either ≥ 0 (from the difference and sum) or −2·v_p(n₁n₂) (from the squares). ∎

In the table the exponents take only the values {−4, −2, 0, 1, 2}. On the lattice, every harmonic transition is a small "difference × sum" factor over a perfect square.

## 2b. Every series repeats the Lyman ladder (lead L4381-B)

For the series ending on level n₁ = k, the limit is R/k², and line n sits **n² / (n² − k²)** below it. Writing x = n/k, this is x²/(x² − 1). **It depends only on the ratio n/k.**

**The Lyman ladder repeats.** Line n = k·m of series k sits exactly as far below its limit as Lyman line m sits below the Lyman limit. In every series, the lines at n = 2k, 3k, 4k, 5k, 9k give a fourth, a tone, a semitone, a chromatic semitone and the syntonic comma.

**Each series also has its own lines.** These are the n coprime to k, where the reduced interval is n²/((n − k)(n + k)). It is smooth exactly when n − k, n and n + k are smooth. The lists below come from an exhaustive search to n = 300,000.

| series | own lines, 5-limit | own lines, 7-limit (adds) |
|---|---|---|
| Balmer (n₁ = 2) | n = 3: 9/5 (just minor seventh, 1017.6 c) | n = 5: 25/21 (301.8 c); n = 7: 49/45 (147.4 c) |
| Paschen (n₁ = 3) | n = 5: 25/16 (augmented fifth, 772.6 c) | n = 4: 16/7 (septimal, 1431.2 c); n = 7: 49/40 (351.3 c) |
| Brackett (n₁ = 4) | n = 5: 25/9 (1768.7 c) | — |

Brackett's only own line is n = 5, at both limits. Its lines at n = 6 and 10 share a factor 2 with 4, so they reduce to Balmer's 9/5 and 25/21. So Balmer-α (3 → 2) sits a just minor seventh (9/5) below the Balmer limit, and Balmer-β (4 → 2) a perfect fourth below it, the same interval as Lyman-α.

## 2c. Figure (lead L4381-T)

`figures/hydrogen_harmonic_tonnetz_20270102.png` (script: `tools/dcf_fig_hydrogen_tonnetz.py`). It shows the 24 primitive transitions on the (3, 5) Tonnetz plane, in five panels by the exponent of 7 (0, 1, 2, −2, −4), marked by series: Lyman, Balmer, n₁ ≥ 3. Every point is labelled. The 5-limit plane (7⁰) holds exactly the 8 5-limit pairs.

## 3. What the note does not claim

These are exact facts about the Rydberg formula ν ∝ 1/n₁² − 1/n₂², and they hold for any spectrum of that form. They are not evidence that hydrogen "is musical" in a physical sense, and no statistical significance is claimed. The musical names are the standard names of these ratios in tuning theory.

## Summary

Each Lyman line lies a superparticular interval below the ionisation limit: a fourth, a whole tone, a semitone, down to the syntonic comma at n = 9 and the breedsma at n = 49. Størmer's theorem, with Lehmer's complete lists (10 and 23 ratios, reproduced here to 10¹²), proves that the Lyman harmonic lines are exactly 5 at the 5-limit and 10 at the 7-limit. All 24 primitive harmonic transitions are tabulated with exact intervals and Tonnetz coordinates.

## Potential leads for future research

- **[L4373-S1 non-Lyman completeness]** Prove the n₁ ≥ 2 pairs complete. Each one satisfies two S-unit equations at once, a + (b − a) = b and a + b = b + a. The published complete solution sets for {2, 3, 5} (de Weger 1987) and {2, 3, 5, 7} would settle it.
- **[L4381-B done]** See §2b. Open follow-up: a completeness proof for each series' own lines, which need three smooth numbers in arithmetic progression (n − k, n, n + k). That is again a finite S-unit problem.
- **[L4381-T done]** See §2c.
- **[Comma chapter]** The syntonic comma (81/80) at Lyman-9 and the septimal comma (64/63) at Lyman-8 are clean, exact statements to replace any unit-dependent "121.6 nm" readings in the older corpus.

## Sources

- C. Størmer, "Quelques théorèmes sur l'équation de Pell x² − Dy² = ±1 et leurs applications", *Skrifter Videnskabs-selskabet (Christiania), Mat.-Naturv. Kl.* I (1897), no. 2.
- D. H. Lehmer, "On a problem of Størmer", *Illinois Journal of Mathematics* 8 (1964), 57–79.
- B. M. M. de Weger, *Algorithms for Diophantine Equations*, CWI Tract 65, Amsterdam (1989); thesis, Leiden 1987.
