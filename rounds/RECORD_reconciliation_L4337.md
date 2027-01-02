# Record reconciliation, L4205 to L4337 (proposed, not applied)

**Author:** Gary NOMEREMORTAL Mason (tally by Claude) · 1 Jan 2027. Follows `RECORD_reconciliation_L4201.md` (778 of 1,067, plus 3 split, at L4201). Totals are read from each round's `rounds_out/*_grade_output.txt` "TOTAL" or "SCORE" line. Failures stand. The README record line is **not edited**; Gary decides.

## dcf-math side (23 graded rounds)
| Round | Score | Round | Score | Round | Score |
|---|---|---|---|---|---|
| L4205 | 4/4 | L4233 | 1/3 | L4265 | **0/3** |
| L4209 | 6/6 | L4237 | 2/3 | L4269 | 3/3 |
| L4213 | 6/6 | L4241 | 6/7 | L4277 | 3/3 |
| L4217 | 4/5 | L4245 | 3/4 | L4309 | 4/5 |
| L4221 | 3/4 | L4249 | 2/4 | L4313 | 4/4 |
| L4225 | 5/5 | L4253 | 3/4 | L4317 | 4/4 |
| L4229 | 1/4 | L4257 | 4/4 | L4321 | 8/8 |
| | | L4261 | 4/4 | L4325 | 9/9 |

Subtotal **89 of 106**.

## dcf-genefinder side (10 graded rounds)
L4281 3/3 · L4285 3/4 · L4289 3/4 · L4293 1/4 · L4297 **0/4** · L4301 1/4 · L4305 3/5 · L4329 4/6 · L4333 **1/7** · L4337 4/6.
Subtotal **23 of 47**. Gene-finder rounds are weaker than the number-theory rounds (49% vs 84%); L4333 1/7 and L4297 0/4 are the worst.

## Combined
112 of 153. Proposed line: **890 of 1,220 pre-registered predictions passed, plus 3 split** (778/1,067 + 112/153).

## Things to check before the README is changed
- **No grade file:** L4273 has only `L4273_tool_output.txt`; it is not counted (same gap as R2).
- **L4229:** counted at the original 1 of 4; the `a` amendment (`dcf_gif_L4229a_amendment.py`) is not counted separately.
- **L4265 (0 of 3) and L4269 (3 of 3)** are separate rounds and both are counted; the failure stands.
- **Possible double count:** I could not tell whether the 778 already included gene-finder rounds past L4137. The gene-finder rounds listed here all have numbers above L4201, so they should be new, but check `RECORD_reconciliation_L4201.md` first.
- **L4141** (frozen, waits on three genomes) is still not counted; L4145 and L4149 remain unpublished.

## Summary
Since L4201, 23 number-theory rounds passed 89 of 106 and 10 gene-finder rounds passed 23 of 47, so the proposed running record is 890 of 1,220 plus 3 split.

## Potential leads for future research
- **[R1 cadence]** Apply this reconcile, then reconcile every fourth round, not in batches.
- **[R2 grade files]** Back-fill the missing L4273 grade and L4153, L4157, L4161 so the tally is scriptable; a `tools/dcf_tally.py` would do this.
- **[Gene-finder weak rounds]** L4297, L4301, L4333: check whether the GC-rich predictions share one failure cause.
- **[L4141 GC-rich test]** Still needs three genomes from Gary.
