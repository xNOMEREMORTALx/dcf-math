# DCF L4245: hydrogen's 5-limit transitions form **no** Tonnetz structure — 22 points in 5 components against a matched control's 5.57, fill enrichment 0.99. The spectral work and the torus work do not join here, and the control is what makes that answer trustworthy (blind 3 of 4)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 24 December 2026

**Pre-registration:** `PREREGISTERED_L4245_tonnetz_spec.txt`, SHA-256 `e2ddb252…9e11`, hashed, committed and pushed before any coordinate was computed.
**Raw output:** `rounds_out/L4245_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4245_grade_output.txt`.

**Lead closed:** **[E46]** — negatively, and cleanly.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. The grade
| | prediction | result | verdict |
|---|---|---|---|
| **J1** | the 56 transitions collapse to ≤ 30 distinct lattice points | **22** | **PASS** |
| **J2** | the point set is connected — one contiguous patch | **5 components** | **FAIL** |
| **J3** | the set is **not** more compact than a size-matched control | fill **0.4074** vs **0.4121** → **enrichment 0.9886** | **PASS** |
| **J4** | at least 8 of 12 pitch classes are hit | **11 of 12** | **PASS** |

**3 of 4.** I rated J2 at 60% and it failed.

## 2. The answer, and why the control is the point [✗][B]
**The 56 five-limit transitions land on 22 distinct Tonnetz points, in 5 disconnected components.** Here is the set, b = power of 3 across, c = power of 5 down:

```
  c=+1 | X . X . X X . X .
  c= 0 | X . X X X X . X .
  c=-1 | . . . . X . . X .
  c=-2 | . . X . X X X X X
  c=-3 | . . . . . . . . .
  c=-4 | . . . . X . . X X
         -6      -2  0   +2
```

**And the matched control says this is exactly what random points do.**

| | hydrogen | size-matched control |
|---|---|---|
| components | **5** | **5.57** (mean) |
| fill fraction | **0.4074** | **0.4121** |
| connected at all | no | **0.13% of the time** |

> **Hydrogen's 5-limit transitions are indistinguishable from a random set of 22 lattice points drawn from the same exponent ranges.** No clustering, no contiguity, no enrichment — 0.9886, which is chance to two decimal places.

**I pre-registered that J2 alone would prove nothing**: *"a set of about twenty points inside a small bounding box is connected most of the time by accident… I will NOT describe a connected set as meaningful unless J3 also shows enrichment."* As it happens the set is **not** connected either — and the control shows that connectedness was never likely at this density (0.13%). **My 60% rating for J2 was badly calibrated; I should have computed the control's rate before setting it.**

**11 of 12 pitch classes are hit** under the standard 7b + 4c map, missing only class 1. That is near-complete coverage, which is what scattered points give — **not evidence of structure, but the absence of it.**

## 3. What this closes, and what survives [D]
**[E46] is closed negatively: the spectral work and the Tonnetz/torus work do not join at the level of harmonic geometry.** The individual exact ratios from L4241 remain true and are worth keeping —

> **Ly-β/Ly-α = 32/27** (Pythagorean minor third), **Ly-γ/Ly-α = 5/4** (just major third), Ba-β/Ba-α = 27/20

— but **they are isolated facts about small 5-smooth integers, not members of a harmonic pattern.** The three individually recognisable intervals sit at (−2,0), (0,1) and nearby, and the other nineteen points go nowhere in particular.

**That is a real saving.** Three rounds of spectral work now have a definite boundary: the arithmetic is exact and useful (L4241), and the geometry is absent (here). **Future spectral leads should be about the exact rationals, not about where they sit on a lattice.**

## Summary
- **[E46] closed negatively with a trustworthy control.** The 56 five-limit transitions give **22 distinct Tonnetz points in 5 components**, against a size-matched control mean of **5.57 components** and fill enrichment **0.9886**. They are indistinguishable from random lattice points.
- **J2 failed and the failure stands.** I predicted a connected patch at 60% without first checking that random sets at this density are connected only **0.13%** of the time. The rating was uncalibrated, not just unlucky.
- **11 of 12 pitch classes are hit** (missing only class 1) — near-complete coverage, which is scatter, not structure.
- **What survives from L4241 is the arithmetic**: hydrogen's wavenumbers are exact rationals, the 5-limit criterion is exact, and 32/27 and 5/4 are genuine intervals. **What does not survive is any geometric reading of them.**
- **The E47 size-matched control did its job.** Without it, "22 points, 5 components, 11 of 12 pitch classes" could have been written up as a pattern. With it, the answer is unambiguous.

## Potential leads for future research
- **[E49 calibrate ratings against the control]** Twice now — J2 here, H4 last round — a prediction was set without first asking what the null model does. **The control's expected value should be computed at pre-registration time and stated in the file, so the rating is calibrated against it rather than against intuition.** That is a third standing rule alongside E44's separability guard and E47's size matching, and it is the one that would have caught both.
- **[E50 the spectral boundary, written down]** L4241 and L4245 together define where hydrogen's spectrum is and is not useful to this project. **One short note recording that the exact rationals are usable and the lattice geometry is not** would stop the question being reopened.
- **[E48 carried]** DNA ratios rather than lengths — pitch/rise = 10 exactly is the only non-trivial integer, and it is probably just the base-pairs-per-turn count restated.
- **[E45, E40 carried]** The anomalous animation transition at frames 150–165; the colour-template frame reader.
- **[E38, E39, E37, A6 reframed, E34, E32, E36, E16, E17, E4, E19, E20, A7, A8 carried]** As listed in `LEADS_consolidated_20261224.md`.
