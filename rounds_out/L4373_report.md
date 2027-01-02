# L4373: the L4241 H4 diagnosis fails blind — and the real cause is shared factors, not hydrogen
**Gary NOMEREMORTAL Mason** · Digital Cosmos Framework · 2 January 2027

**Result: 0 of 2 predictions passed.** Against a size-matched control, hydrogen transition pairs with upper level 31 to 60 are still enriched in "all four parts 5-smooth" by a factor of **2.09** (permutation p = 0.0001).

- **L4241's post-grading explanation was wrong.** That explanation was "the control was not size-matched", and matching size does not remove the excess.
- **The failures stand.**
- **A development check afterwards finds the actual cause, and it is arithmetic, not physics.** When n₁ and n₂ share a factor 2, 3 or 5, so do n₂ − n₁ and n₂ + n₁. Among coprime pairs the enrichment vanishes entirely.

## Protocol

| step | commit |
|---|---|
| Pre-registration, harness and grader frozen, hashed and pushed before running | `a631d37` |
| Raw output committed and pushed before grading (`rounds_out/L4373_raw.json`) | next commit |
| Graded (`rounds_out/L4373_grade_output.txt`) | this commit |

- **Quality gate: PASS.** The harness reproduces L4241's seen share of 0.12874 for n₂ ≤ 30.
- **Erratum to the pre-registration text (no effect on the method):** it says 1,365 blind pairs. The frozen definition (1 ≤ n₁ < n₂, 31 ≤ n₂ ≤ 60) gives Σ(n₂ − 1) = **1,335**. The harness follows the definition.

## Question

- **L4241 H4 (failed):** in the Rydberg formula, a transition n₁ → n₂ has wavenumber (n₂ − n₁)(n₂ + n₁)/(n₁n₂)². It is a 5-limit (just-intonation) ratio when n₁, n₂, n₂ − n₁ and n₂ + n₁ are all 5-smooth. For n₂ ≤ 30 this happened at 3.69 times the rate of four independent uniform draws.
- **The post-grading diagnosis:** three of the four quantities are small, and small numbers are more often 5-smooth. With a size-matched control the ratio fell to 1.42.
- **What had never been done:** testing that diagnosis on pairs it had not been tuned on.

## Method (as frozen)

- **Blind pairs:** every pair with n₂ from 31 to 60.
- **Size-matched control:** each of the four columns (n₁, n₂, n₂ − n₁, n₂ + n₁) is independently shuffled across pairs, 20,000 times. This keeps every column's size distribution exactly and breaks only the link between them.

## Results

| # | prediction | result | verdict |
|---|---|---|---|
| P1 | enrichment E in [0.6, 1.6] | obs 0.02772 vs control 0.01325 → **E = 2.09** | **FAIL** |
| P2 | permutation p ≥ 0.01 | **p = 0.0001** | **FAIL** |

Column smoothness rates in the blind set: n₁ 0.49, n₂ 0.27, n₂ − n₁ 0.49, n₂ + n₁ 0.21.

## Why (development, not graded)

Splitting every pair set into coprime and non-coprime pairs:

| pair set | all pairs: obs / control → E | coprime pairs only: obs / control → E |
|---|---|---|
| n₂ ≤ 30 (seen) | 0.1287 / 0.0909 → 1.42 | 0.0289 / 0.0455 → **0.64** |
| n₂ 31–60 (blind) | 0.0277 / 0.0133 → 2.09 | **0 / 0.0038 → 0** |
| n₂ 61–120 | 0.0089 / 0.0026 → 3.40 | **0 / 0.0007 → 0** |

- **The whole excess comes from pairs with a common factor.** If 2, 3 or 5 divides both n₁ and n₂, it divides their sum and difference too, so the four smoothness events rise and fall together. The shuffled control cannot see that link, which is why it reads as "enrichment". The effect grows with range because shared factors make up a larger share of the rare all-smooth cases.
- **Coprime pairs show the opposite: a shortage, then none at all.** Above n₂ = 30 not a single coprime pair has all four parts 5-smooth.
- **This is a known theorem.** The S-unit equation x + y = z, with coprime x, y, z built only from the primes 2, 3 and 5, has finitely many solutions (Mahler 1933; Evertse 1984). An exhaustive search to n₂ = 3,000 finds exactly **8 primitive pairs**: (1,2), (1,3), (2,3), (1,4), (1,5), (3,5), (4,5), (1,9). The largest upper level is **n₂ = 9**. (Hydrogen examples: 2→3 is Balmer-α, with wavenumber ratio 5/36.) So 5-limit hydrogen ratios are **finitely many in primitive form**. Every larger one is a scaled copy of a small one.

## What this means for the framework

- **Hydrogen is not special here.** The pair set is *every* integer pair, and the Rydberg formula just happens to use n₁, n₂, n₂ ± n₁. Any process indexed by integer pairs would show the same "enrichment".
- **The music link is real, but it is number theory.** The 5-limit transitions of hydrogen reduce to a finite primitive list of 8 pairs (n₂ ≤ 9), plus its multiples. That is a clean, citable statement for the Tonnetz work (E46, L4245).
- **Lesson for the audit policy:** a size-matched control is not enough when the quantities are arithmetically linked (sums, differences and multiples of the same integers). The control must also preserve **shared-factor structure**, for example by stratifying on gcd. Proposed as standing rule **E47b**.

## Summary

The post-grading explanation of L4241 H4 ("the control wasn't size-matched") was tested blind on 1,335 unseen hydrogen transition pairs and failed: a 2.09-fold excess remains, p = 0.0001 (0 of 2 predictions passed). A development split then shows the true cause. The excess comes entirely from pairs sharing a factor 2, 3 or 5. Among coprime pairs, all-smooth cases are finite, just 8 pairs with n₂ ≤ 9 (exhaustive to 3,000), as the S-unit theorem requires. The effect is integer arithmetic, not hydrogen physics or synchronicity.

## Potential leads for future research

- **[L4373-S1 primitive 5-limit list]** Exhaustive search to n₂ = 3,000 gives 8 coprime pairs, with n₂ ≤ 9. Prove the list complete from the published {2,3,5} S-unit solution tables (for example de Weger 1987). Publish it as the complete set of primitive just-intonation hydrogen transitions, with a proof of completeness via the known S-unit solution tables.
- **[E47b gcd-stratified controls]** Add to the audit policy: for quantities built from the same integers (sums, differences, products), shuffle controls *within* gcd classes. Pre-register the next Tonnetz round (E46) with this control.
- **[L4373-B blind confirmation of the gcd account]** Freeze a prediction for n₂ = 121–240 (unseen): coprime-only E = 0 (no all-smooth coprime pairs), and the gcd-stratified control removes the excess (E in [0.6, 1.6]).
- **[E46 Tonnetz of the primitive list]** Place the primitive 5-limit transitions on the (b, c) Tonnetz lattice. With the list finite, the shape is a closed question.
