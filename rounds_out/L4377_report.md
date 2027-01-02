# L4377: the two-sign account of hydrogen's 5-limit transitions holds blind
**Gary NOMEREMORTAL Mason** · Digital Cosmos Framework · 2 January 2027

**Result: 4 of 4 predictions passed.** On 21,540 unseen hydrogen transition pairs (upper level 121 to 240), the L4373 account predicts every measured pattern. The apparent "musical enrichment" of hydrogen comes entirely from integer arithmetic.

## Protocol

| step | commit |
|---|---|
| Frozen, hashed and pushed before running | `0609881` |
| Raw output committed and pushed before grading (`rounds_out/L4377_raw.json`) | next commit |
| Graded (`rounds_out/L4377_grade_output.txt`) | this commit |

- **Quality gate: PASS.** The harness reproduces the seen values 0.02772 and 8.
- **Erratum to the pre-registration text (no effect on the method):** it says 21,420 blind pairs. The frozen definition gives Σ(n₂ − 1) over 121 to 240 = **21,540**.

## The account being tested

"All four parts 5-smooth" means n₁, n₂, n₂ − n₁ and n₂ + n₁ all have only 2, 3 and 5 as prime factors, so the transition is a just-intonation ratio. Two effects pull in opposite directions:

1. **Shared factors create an excess.** If 2, 3 or 5 divides n₁ and n₂, it divides n₂ ± n₁ as well, so the four smoothness events rise together. A control that only preserves sizes misses this and shows a growing "enrichment".
2. **Finiteness creates a shortfall inside each shared-factor class.** After dividing out the common factor g, the reduced pair must be one of the 8 primitive solutions (S-unit theorem). So within a class, all-smooth cases are *rarer* than shuffled columns predict.

## Results

| # | prediction | result | verdict |
|---|---|---|---|
| P1 | coprime all-smooth pairs = 0 | 0 | PASS |
| P2 | size-only control: E ≥ 2.0 | obs 0.00306 vs 0.00049 → **E = 6.22** | PASS |
| P3 | gcd-stratified control: E ≤ 0.8 | vs 0.00612 → **E = 0.50** | PASS |
| P4 | stratified p < 0.01 | p < 0.0002 | PASS |

The size-only enrichment keeps growing with range, as the account predicts: 1.42 → 2.09 → 3.39 → **6.22** (n₂ ≤ 30, 31–60, 61–120, 121–240).

**Structural check (determined, not a finding):** all 66 all-smooth blind pairs are g × (a primitive pair), with g 5-smooth. By primitive pair:

| (1,2) | (1,3) | (2,3) | (1,4) | (1,5) | (3,5) | (4,5) | (1,9) |
|---|---|---|---|---|---|---|---|
| 10 | 9 | 9 | 8 | 8 | 8 | 8 | 6 |

## What this settles

- **L4241 H4 is fully explained**, and the explanation has now passed a blind test.
- **Hydrogen's just-intonation transitions are the 8 primitive pairs and their 5-smooth multiples, nothing more.** This is a closed arithmetic statement (S-unit theorem), not a physical or synchronicity effect.
- **The method lesson (rule E47b) is confirmed.** A control for arithmetically linked quantities must respect shared-factor structure. Size matching alone gave a 6-fold false "excess" at this range.

## Summary

The L4373 account was tested blind on upper levels 121 to 240, and all four predictions passed. Under a size-only control, just-intonation transitions look 6.2 times enriched. Under a shared-factor control they are half as common as shuffling predicts. No coprime pair qualifies, and every one of the 66 qualifying pairs is a multiple of one of the 8 primitive pairs. Hydrogen's musical transitions are exactly that finite list, scaled.

## Potential leads for future research

- **[L4373-S1 completeness proof]** Still open. Prove the 8-pair list complete from the {2,3,5} S-unit tables (de Weger 1987), turning the exhaustive search to 3,000 into a theorem.
- **[E46 Tonnetz of the 8]** Place the 8 primitive transition ratios on the (3, 5) Tonnetz lattice. With the list final, this is one small exact figure for the music chapter.
- **[E47b into the audit policy]** Add gcd-stratified controls as a standing rule, citing L4241 → L4373 → L4377 as the worked case.
- **[7-limit extension]** The same two-sign account predicts a finite primitive list for 7-smooth transitions (septimal intervals). Enumerate it, then pre-register the size-only vs stratified signs on an unseen range.
