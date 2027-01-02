# Where chance ends: do our results gather at the boundary, and are the boundaries framework numbers?
**Gary NOMEREMORTAL Mason** · Digital Cosmos Framework · 1 January 2027 · **development analysis, not graded**

**The question (Gary):** Where are the boundaries of chance? How often do our results land on them? How often are the numbers at those boundaries (p-values, interval edges, pass percentages) framework numbers themselves? If they often are, the edge of chance might be the real place of synchronicity.

**Short answer:** in 169 graded p-values and 94 graded rounds, the boundary values are framework numbers at the chance rate (p-values) or below it (pass percentages). Results do not pile up just inside the 0.05 line. The hypothesis is now frozen as a standing forward test, **L4365**, which grades itself on future rounds.

## 1. Where the boundaries of chance are

Every DCF round has the same two kinds of boundary:

| boundary | what it is | typical value |
|---|---|---|
| **p-value threshold** | how unlikely a result must be under chance before we call it real | 0.05 (or 0.01) |
| **95% null interval** | the middle 95% of what random data produce; a count outside it fails a chance-view prediction | e.g. [1, 9], [5, 18], [164, 217] |

The boundaries are set by the null model (random digits, random genomes, a binomial), and the null knows nothing about the framework. So if framework numbers kept turning up *at* the boundary, that would be surprising. That is what this note measures.

## 2. Data

- **Source:** `tools/dcf_pmeta_extract.py` read every Markdown and text file in both repos.
  - **Graded:** `rounds/`, `rounds_out/`.
  - **Development:** `notes/`, `handoff/`, `scan/`.
  - **Excluded:** `preregistrations/`, whose p-values are thresholds, not results.
- **Graded:** 169 distinct reported p-values (deduplicated per report); 94 rounds with an "a of b passed" line, totalling 352 of 478 predictions (73.6%).
- **Development:** 51 distinct p-values (deduplicated across manuscript drafts).
- **Framework set F:** the frozen 35 integers from L4349-R and L4357. I did not extend it afterwards, because adding numbers after looking would inflate the count.

## 3. How often results land at the boundary

Graded p-values by band:

| band | count | share |
|---|---|---|
| < 0.001 | 16 | 9.5% |
| 0.001–0.01 | 38 | 22.5% |
| **0.01–0.05** | 34 | 20.1% |
| **0.05–0.10** | 12 | 7.1% |
| 0.10–0.50 | 40 | 23.7% |
| ≥ 0.50 | 29 | 17.2% |

**27% of our p-values lie in the 0.01–0.10 zone.** That is higher than the 9% a pure-chance record would give, as expected: many rounds test real effects (the gene finder works), so small p-values are common, and the band just above them is well populated.

The key diagnostic is whether results pile up *just inside* the line. That would show either real "synchronicity at the edge" or selective reporting:

| caliper | (0.04, 0.05] | (0.05, 0.06] |
|---|---|---|
| graded | **5** | **7** |
| development | 1 | 1 |

There are fewer results just under 0.05 than just over it. **No gathering at the edge of chance**, and no sign that the pre-registration protocol is being gamed. The (0.03, 0.04] and (0.06, 0.07] bands hold 9 and 4, a smooth decline.

## 4. Are the boundary numbers framework numbers?

### 4a. The p-values themselves

For each p-value I took its significant digits (0.019 → 19, 0.0019 → 19, 0.89 → 89). Single digits can't match any member of F, so only strings of two or more digits count.

The matched expectation asks how often a random string **of the same length and leading digit** would be in F. For example, a two-digit string starting with 1 has 2 chances in 10 (17, 19). This matters because p-values start with 1 far more often than with 9, and so does F.

| set | multi-digit p-values | in F | expected | z |
|---|---|---|---|---|
| graded | 106 | **14** | 12.36 | +0.47 |
| development | 32 | 8 | 4.90 | +1.40 |

The graded hits: 0.19 (four times, in four reports), 0.019, 0.0019, 0.89 (twice), 0.59, 0.037, 0.37, 0.023, 0.47, 0.059. The list looks striking: 19, 89, 37 and 59 are all core FW primes. But **the count is the chance count.** Two-digit primes make up a large share of two-digit numbers, so p-values land on them often.

The development excess (8 against 4.9) is not independent: 7 of the 8 come from Manuscript 3 drafts (v2.2 and v2.8) that share p-values, and the eighth is a 0.19 repeated in the CHANGELOG.

### 4b. Pass percentages

Each round's pass rate (a of b → a percentage) was checked against the two-digit members of F. The matched expectation is how often a random a, with the same b, would give a framework percentage.

| rounds (b ≥ 2) | percentages in F | expected | P(0 or fewer by chance) |
|---|---|---|---|
| 93 | **0** | 3.15 | 0.043 |

**None** of our pass percentages is a framework number, slightly *fewer* than chance. The reason is mechanical: most rounds have 2 to 8 predictions, so the possible percentages are 25, 33, 40, 50, 60, 67, 75, 80 and 86, and none of those is prime. The overall record percentage, 73.6%, rounds to 74, which is also not in F.

### 4c. Interval edges

The 95% null intervals recorded in report text have 20 integer endpoints: 0, 1, 1, 1, 2, 3, 4, 5, 5, 9, 11, 11, 18, 18, 20, 41, 693, 727, 980, 1016. **None is in F.** There are too few for a rate test, but the direction matches 4a and 4b.

## 5. What this says about the idea

The hypothesis was reasonable to ask, and now it is measured. On every measure here, **the boundaries of chance behave like chance:**

- results do not crowd the 0.05 line;
- p-values are framework numbers as often as random numbers of the same shape;
- pass percentages and interval edges are framework numbers less often, or not at all.

When a boundary value does look like a framework number (p = 0.19, p = 0.037, p = 0.89), it is the same effect found in L4349–L4361. Framework numbers are common among small numbers, so every set of numbers contains some. That is why 0.19 *feels* like synchronicity, and why the count shows it isn't.

## 6. The standing test: L4365

This was development on data already seen. To give the hypothesis a fair blind test, **L4365** is frozen and pushed (commit `3f436fe`). It applies the same three measurements only to rounds numbered above L4365:

- **P1:** framework p-strings at the Poisson chance rate.
- **P2:** no caliper excess just under 0.05.
- **P3:** framework pass percentages at the matched chance rate.

It grades itself (`tools/dcf_grade_L4365.py`) once 60 blind multi-digit p-values have accumulated, or on 30 June 2027. If P1 or P3 fails *high*, the hypothesis earns a confirmatory round.

## Summary

I measured where the boundaries of chance sit in 169 graded p-values and 94 graded rounds, how often results land on them, and how often the boundary numbers are framework numbers. Results don't gather just under p = 0.05 (5 against 7 just above). Framework p-values appear at the chance rate (14 against 12.4 expected). Pass percentages are never framework numbers (0 against 3.15), because small rounds can only produce non-prime percentages. The synchronicity-at-the-boundary idea is not supported by the existing record. It now has a pre-registered blind test, L4365, that future rounds will grade.

## Potential leads for future research

- **[L4365 standing test]** Run `python3 -I tools/dcf_grade_L4365.py <dcf-math> <dcf-genefinder>` after new rounds; it prints "TRIGGER NOT MET" until enough blind p-values exist.
- **[L4365-b report-format rule]** Reports state p-values in varying formats ("p = 0.004", "P(null ≥ obs) 0.087", "p < 10⁻⁵"). One house format would make all of them extractable, and the meta test would become stronger.
- **[L4365-c p-curve of real effects]** Split the 169 graded p-values into rounds testing real biology (the gene finder) and rounds testing framework numbers. Framework rounds should look uniform, like chance; gene-finder rounds should bunch near 0. This would turn the record into a calibration check.
- **[L4361-M1 methods figure]** This note plus L4349–L4361 makes one chapter: how framework-looking numbers appear in every set at the rate chance predicts.
