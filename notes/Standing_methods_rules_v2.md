# DCF standing methods rules (v2)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 2 January 2027
*v1 (17 November 2026, `notes/Standing_methods_rules_v1.md`) is kept unchanged; rules 1–16 stand as written there. v2 adds **section F**, rules for tests of numerical patterns, learned in rounds L4237–L4381. Each rule names the rounds that taught it. Every future pre-registration should apply them.*

## A–E. Rules 1–16
Unchanged: see v1. In summary:
- **A.** Untrusted numbers, position checks, look-elsewhere.
- **B.** Absence calls need measured sensitivity.
- **C.** Similarity searches: align directly, calibrated floors, reciprocal hits, scaled shuffle floors.
- **D.** Grid effects, clusters, reachable thresholds, length confounds.
- **E.** Freeze–hash–run, identify files by content, test the test.

## F. Tests of numerical patterns

17. **Power before precision (E44; L4237, L4241).** When a round ranks models or readings, compute their spread against the residual noise first. If the spread does not clear the noise floor, no "best" model is named. The `separable()` guard does this in code.

18. **Size-matched controls (E47; L4241).** A base-rate control must match the *size distribution* of the real quantities, not merely their range. Small integers are more often smooth, prime or "framework-like".

19. **Shared-factor controls (E47b; L4373, L4377, L4381).** When the quantities tested are built from the same integers (sums, differences, products, as in n₁, n₂, n₂ ± n₁), a size-matched shuffle is **not enough**. A common factor makes their properties rise and fall together.
    - Shuffle **within gcd classes**, or test coprime cases separately.
    - The worked case: hydrogen's "5-limit enrichment" read 3.69 against a uniform control (L4241) and 6.22 against a size-matched control (L4377). Against a gcd-stratified control it was a *deficit*, 0.50.
    - The primitive lists behind it are finite by the S-unit theorem (`notes/hydrogen_harmonic_completeness_20270102.md`).

20. **Calibrate the prediction against the null (E49; L4241, L4245).** Compute the control's expected value at pre-registration time and write it in the file, so the prediction is set against that number rather than against intuition.

21. **State what the statistic shows under the alternative (E59; L4237–L4253).** The pre-registration says what result the effect would produce, not only what chance produces. A statistic that cannot move under the alternative is a void test, not a pass.

22. **OEIS matches must outrun the supplied terms (E60; L4253).** An identification is checked at least four terms past those searched before it is interpreted. (A228343 matched six terms and diverged at the seventh.)

23. **The operation is part of the look-elsewhere (L4357 → L4361).** When a curiosity was found with a particular operation (sum of squared digits, a gematria table, a stride), choosing that operation for a test is post-hoc selection, just as choosing the target number is.
    - Test it **only on fresh data**: new constants, new ranges.
    - The worked case: the d² walk excess, p = 0.004 on the four constants where it was first seen (L4357), was at chance on ten unseen constants (L4361, 12 against 10.85 expected).

24. **Framework-number density needs a matched null (L4349, L4357, boundaries note).** The anchor set is dense among small numbers: 12 of the 90 two-digit numbers are FW primes, and most anchors begin with 1. So any count of "hits on framework numbers" is compared with the expected count for numbers of the **same length and leading digit**, never with a flat rate. One striking hit per constant or per data set is the chance rate (π 2,701; √2 2,701; φ 888; √7 888; e 2,368; ζ(3) 2,368).

25. **Count distinct values, not steps, in running walks (L4357, L4361).** A 0 digit leaves a running sum unchanged and double-counts a hit (e at k = 71 and 72, √2 at k = 83 and 84).

26. **Determined quantities are not findings (Audit clause 9; L4373, L4377, completeness note).** Before scoring a count, ask whether a theorem fixes it. Examples:
    - Midy and Martin sums and period endpoints;
    - the list of smooth differences given by the S-unit solutions;
    - the absence of coprime smooth pairs beyond the primitive list;
    - the percentages reachable with b predictions.

    Report them, labelled "determined", with no z-score.

27. **Report a p-value for every prediction (L4365-b; p-curve note).** Grade files print `p = x` or `P(null ≥ obs) = x` for every statistical prediction, and `TOTAL a of b` for the record tally. Exact checks print the count they verified. This keeps calibration checks (L4365, the p-curve note) complete.

28. **Reserve the round number by pushing the freeze (L4349 collision).** When more than one session works on a repository, push the freeze commit *before* running anything, then recheck the LEDGER. Two sessions froze "L4349" four seconds apart, and the second had to be kept as an uncounted replication.

## Summary
- **v2 adds twelve rules (17–28)** for tests of numerical patterns, each tied to the rounds that taught it. They cover: power, size-matched and gcd-stratified controls, calibration against the null and the alternative, OEIS look-ahead, operation selection, framework-number density, walk double counting, determined quantities, p-value reporting, and round-number reservation.
- **Rule 19 (E47b) is new from L4373–L4381,** and it closes the E47b lead.

## Potential leads for future research
- **[Rules-check tool — done]** `tools/dcf_prereg_lint.py` (advisory, always exits 0). On the 277 existing pre-registrations it flags 229 for at least one core v2 item. Most of those predate v2 and name graders only in LEDGER.md. It also flags L4381's missing explicit pass rule: the grader applied one, but the text never stated it.
- **[Methods paper §5]** Rules 19, 23 and 24 are three clean, worked failure modes, each with a blind resolution (L4377, L4361, L4365). They fit the methods paper's failure-mode chapter.
- **[Rule audit, carried from v1]** Re-read Manuscripts 2 and 3 against rules 4–8.
