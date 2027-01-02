# Why the gene-finder rounds L4297, L4301 and L4333 failed (and where L4117 stands)

**Author:** Gary NOMEREMORTAL Mason (read-through by Claude) · 1 Jan 2027 · development note; no round number; record unchanged.
Source: `dcf-genefinder/rounds_out/L4297_`, `L4301_`, `L4333_grade_output.txt`.

| Round | Score | Cause of the failures |
|---|---|---|
| L4297 | 0 of 4 | **Method, not science.** The selector filled only 6 GC-rich and 8 AT-rich genomes; the rule requires a band of n >= 10 to score, so all four predictions returned "n/a" and failed. |
| L4301 | 1 of 4 | **Same cause.** GC-rich band 6, AT-rich band 13. P1, P2, P4 failed on the n < 10 GC-rich band; P3 (AT-rich, rho -0.066) passed. |
| L4333 | 1 of 7 | **Science plus a weak control.** Bands filled (MID 28, GC-rich 39; P7 passed). But the "control" predictions failed: GC still orders the rate in the MID band (rho +0.819) and only just in the GC-rich band (+0.503 against a limit of 0.5). The effects themselves were null: partial rho(Delta, rate given GC) +0.247 (p 0.10) in MID and +0.069 in GC-rich; partial rho(S, rate given GC) -0.007 in GC-rich; ln-ln slope -0.079 with CI [-0.310, 0.218]. |

- **L4117** is a **void** round (the frozen gate failed: a runner regex `^GRIN` also matched GRINA, so 140 genes against the frozen 139). Its predictions were never scored, so it correctly has no `TOTAL` line and is not in the record. `tools/dcf_tally.py` lists it as "NO SCORE LINE"; that is correct, not a gap.
- **What this means.** 7 of the 8 failures in L4297 and L4301 are the selector failing to fill bands, which L4305 fixed (20 of 20 per band). Those two rounds count against the record but say nothing about E79. L4333 is the first clean test and E79 (Delta orders the rate once GC is held) came out null (Delta partial rho +0.069 here; Delta_median +0.100 in L4337, which failed). L4337 did find S predicting the rate (partial rho +0.401), so S, not Delta, is the live signal; the Delta effect shrinks with n.
- **Design lesson.** A "validity control" predicted to have |rho| < 0.5 in a band is itself a gamble: in L4333 both controls failed and this made P1 and P3 uninterpretable. Next time pre-register the control as a gate (void if it fails), not as a scored prediction, so a failed control cannot mix with a real result.

## Summary
Failures in L4297 and L4301 were selector fill failures; L4333 failed on weak GC controls and a null E79 effect; L4117 is a void, not a failure.

## Potential leads for future research
- **[Control-as-gate]** Adopt "control failure voids the round" in the next GC-band pre-registration.
- **[E79 retire?]** Several sets now show no GC-held Delta effect; propose retiring E79 unless a fourth set shows partial rho above 0.2.
- **[L4141 GC-rich test]** Still needs three genomes from you.
