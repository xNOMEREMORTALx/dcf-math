# DCF L4237: [E42] cannot be answered with this data — in 0 of 7 transitions does the model spread exceed the noise floor, so "radial wins" is noise. And that retracts L4233's claim that the n ball was eased at all (blind 2 of 3)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 24 December 2026

**Pre-registration:** `PREREGISTERED_L4237_nball.txt`, SHA-256 `0a7c5511…243c`, hashed, committed and pushed before any physical model was computed.
**Raw output:** `rounds_out/L4237_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4237_grade_output.txt`.

**Leads:** **[E43]** closed · **[E42]** **not** closed — the measurement has no power to decide it, and a claim from L4233 is retracted.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. The grade
| | prediction | result | verdict |
|---|---|---|---|
| **G1** | the n ball's best model is an animation ease, not a physical one | **radial 4, cosine 1, smoothstep 1, linear 1** — physical wins 4 to 2 | **FAIL** |
| **G2** | the two physical models cannot be told apart at this precision | gaps 0.020–0.068 vs noise floor **0.1395** | **PASS** |
| **G3** | transition duration scales with quantum-number distance | **correlation 0.52** | **PASS** |

**2 of 3.** I rated G1 at 70% and it failed.

## 2. But the G1 "failure" is not a finding — the test had no power [✗][P]
**Before reading anything into "radial wins 4 of 7", I checked whether the five models are separable at all. They are not.**

> **In 0 of 7 transitions does the spread across all five models exceed the noise floor.** Full spread per transition: **0.042 to 0.074**. Mean best-fit residual: **0.1395** — two to three times larger.

And the decisive pair:

> **radial versus linear differ by 0.004 to 0.016 — an order of magnitude below the noise.**

**So the model ranking is noise, and [E42] is undecidable with this measurement.** I pre-registered this possibility explicitly: *"a null result here means 'cannot tell', not 'no physical element'. I will say so rather than claim E42 closed if the models tie."* **They tied. E42 stays open.**

## 3. And that retracts a claim from L4233 [✗]
L4233 reported that **"the n ball is the only eased component"** — smoothstep or cosine in 6 of 7 fits, against straight lines for ℓ and m — and I opened lead E42 on the strength of that asymmetry.

**The same noise analysis kills it.** In L4233 the mean residuals were linear 0.1905, smoothstep 0.1977, cosine 0.2008 — separations of about 0.01 against residuals of 0.19. **The n ball's apparent easing was never distinguishable from a straight line.**

> **I retract L4233's claim that the n ball behaves differently from ℓ and m. There is no measured asymmetry — only an unmeasured one.**

**What survives from L4233 is the part that did not depend on model ranking:** linear beat the eases on the *aggregate* of 24 fits, the balls move synchronously, and five of eighteen steps are dipole-forbidden. **Those still say cosmetic.** What does not survive is the n-ball asymmetry and the lead built on it.

**One transition is genuinely anomalous [V]:** **(6,2,1) → (5,1,1)**, 18 points, residual **0.55** — four times every other transition. That is the long 16-frame gap at frames 150–165, and no model fits it. It is likely a pause or a multi-step blend rather than a single transition, and it is the only place in the animation where the ball does something no simple curve describes.

## 4. [E43] closed [V][B]
**G3 passed: transition duration correlates with the quantum-number distance travelled, r = 0.52.** Longer jumps take more frames. Durations run 2 to 17 against distances of 1 to 5.

**That is itself an animation signature, and a mild one** — a physically driven sequence has transition rates set by matrix elements and detunings, not by how far the quantum numbers move on a chart. **A timeline that allots more frames to bigger jumps is a storyboard.** [E43] closes consistently with [E41].

## Summary
- **[E42] is undecidable with this data, and I am not claiming it.** The five models' residuals differ by 0.04–0.07 against a 0.1395 noise floor; **radial and linear differ by 0.004–0.016.** In 0 of 7 transitions does the spread clear the noise. The G1 failure measures my test's power, not the animation's physics.
- **L4233's "the n ball is the only eased component" is retracted.** Those separations were ~0.01 against residuals of ~0.19. There was never a measured asymmetry, and lead E42 was opened on an artefact.
- **What survives from L4233 still says cosmetic:** linear beating the eases in aggregate, synchronised balls, and five dipole-forbidden steps including Δℓ = −3.
- **[E43] closed:** duration correlates with distance travelled, **r = 0.52** — a storyboard allotting more frames to bigger jumps, not a physical rate.
- **One anomaly worth noting:** (6,2,1) → (5,1,1) has residual 0.55, four times any other, over the 16-frame gap at frames 150–165. No simple curve describes it.

## Potential leads for future research
- **[E44 power before precision]** Two rounds in a row now have turned on whether a measured difference clears the noise, and in both cases the honest answer came from checking afterwards. **Add a standing step to the protocol: when a round ranks models, compute the spread against the residual in the harness itself and refuse to report a winner when the spread is smaller.** That is a cheap change to the method and it would have caught both.
- **[E45 the anomalous transition]** Frames 150–165, (6,2,1) → (5,1,1), residual 0.55. Read those frames individually — if the ball reverses or pauses mid-flight it is a composite, and the trajectory in L4229 should record it as two steps, not one.
- **[E40 carried, now the blocker]** A proper colour-template frame reader would cut the noise floor and could make E42 decidable. It is now the prerequisite for any further animation work rather than a nicety.
- **[E38 carried, still the best physics route]** The Stark effect as a non-vacuous function on the (m₁, m₂) grid.
- **[E39, E37, A6 reframed, E34, E32, E36, E16, E17, E4, E19, E20, A7, A8 carried]** As listed in `LEADS_consolidated_20261224.md`.
