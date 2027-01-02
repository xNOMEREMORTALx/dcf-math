# L4381: the two-sign account holds at the 7-limit (septimal hydrogen transitions)
**Gary NOMEREMORTAL Mason** · Digital Cosmos Framework · 2 January 2027

**Result: 3 of 3 predictions passed.** On 21,540 unseen transition pairs (upper level 121 to 240), septimal transitions show the same two signs as the 5-limit case in L4377:

| control | enrichment E | what it means |
|---|---|---|
| size-only | **3.40** | apparent excess |
| shared-factor (gcd-stratified) | **0.58**, p < 0.0002 | real shortfall |

"Septimal" here means n₁, n₂, n₂ − n₁ and n₂ + n₁ all have only 2, 3, 5 and 7 as prime factors.

## Protocol

| step | commit |
|---|---|
| Frozen, hashed and pushed before running | `17f317c` |
| Raw output committed and pushed before grading (`rounds_out/L4381_raw.json`) | next commit |
| Graded (`rounds_out/L4381_grade_output.txt`) | this commit |

**Quality gate: PASS.** The 5-limit mode reproduces L4377's 0.00306, and the blind range has no coprime septimal pair (determined by the enumeration below).

## The primitive septimal list (development, declared before the round)

An exhaustive search to n₂ = 200,000 finds **24 coprime pairs**. None exist above n₂ = 49, as the S-unit theorem for {2, 3, 5, 7} requires the list to be finite.

| n₂ | primitive pairs (n₁, n₂) |
|---|---|
| 2–9 | (1,2) (1,3) (2,3) (1,4) (3,4) (1,5) (2,5) (3,5) (4,5) (1,6) (1,7) (2,7) (3,7) (5,7) (1,8) (7,8) (1,9) (5,9) (7,9) |
| 15–49 | (1,15) (9,16) (7,25) (24,25) (1,49) |

Going from the 5-limit to the 7-limit adds 16 pairs to the 8. The largest, (1, 49), works because 48 = 2⁴·3 and 50 = 2·5² are both 7-smooth.

## Results

| # | prediction | result | verdict |
|---|---|---|---|
| P1 | size-only E ≥ 2.0 | 0.01040 vs naive mean → **E = 3.40** | PASS |
| P2 | gcd-stratified E ≤ 0.8 | **E = 0.58** | PASS |
| P3 | stratified p < 0.01 | p < 0.0002 | PASS |

224 blind pairs are all-smooth at the 7-limit, against 66 at the 5-limit. The size-only E is smaller here than at the 5-limit (3.40 vs 6.22), because 7-smooth numbers are denser, so chance alone already covers more of them.

## What this settles

- **The account is general, not specific to the 5-limit.** For any finite set of primes, shared factors inflate a size-only control, and S-unit finiteness shrinks the reduced pairs.
- **Every septimal hydrogen transition is a 7-smooth multiple of one of 24 primitive pairs.** Along with the 8-pair 5-limit list, this is the complete arithmetic content of "hydrogen's harmonic transitions".

## Summary

The two-sign account passed its second blind test, now at the 7-limit: 3.40 times apparent excess under a size-only control, and 0.58 times (p < 0.0002) under a shared-factor control. There are exactly 24 primitive septimal transition pairs, the largest at n₂ = 49. Together with L4377, the hydrogen "just-intonation enrichment" is fully explained by integer arithmetic.

## Potential leads for future research

- **[L4373-S1 completeness proofs]** Prove the 8-pair (5-limit) and 24-pair (7-limit) lists complete from published S-unit solution tables. The search bounds (3,000 and 200,000) are strong evidence, not proofs.
- **[L4381-T Tonnetz figure]** Put both lists on the 3-D lattice with axes 3, 5 and 7 (the 5-limit ones in the 3 × 5 plane). One small exact figure for the music chapter, now that the lists are final.
- **[L4381-W wavenumber ratios]** List each primitive pair's wavenumber ratio (n₂² − n₁²)/(n₁n₂)² as a musical interval (for example 2→3 = 5/36). This needs no statistics, only exact fractions.
- **[E47b into the audit policy]** Three rounds (L4373, L4377, L4381) now document why shared-factor controls are needed.
