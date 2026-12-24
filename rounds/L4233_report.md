# DCF L4233: the animation's interpolation is **linear**, not eased — and because no physical population curve is linear, the F1 failure answers [E41] more decisively than a pass would have. With synchronised balls and five selection-rule violations, all three signatures say cosmetic (blind 1 of 3)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 24 December 2026

**Pre-registration:** `PREREGISTERED_L4233_interp.txt`, SHA-256 `5acbf7f8…287c`, hashed, committed and pushed before any curve was fitted or any transition's shape examined.
**Raw output:** `rounds_out/L4233_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4233_grade_output.txt`.

**Lead closed:** **[E41]** — is the interpolation physical or cosmetic?

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. The grade
| | prediction | result | verdict |
|---|---|---|---|
| **F1** | the interpolation is eased, not linear (≥70% of fits) | **linear beaten in only 10/24 = 41.7%** — **linear wins 14, smoothstep 6, cosine 4** | **FAIL** |
| **F2** | multi-component transitions move the balls simultaneously | **3/4 within 2 frames** | **PASS** |
| **F3** | transition durations cluster (max ≤ 3× min) | **2 to 17 frames, mean 5.4** | **FAIL** |

**1 of 3.** I rated F1 at 80% and F3 at 60%. Both failed and both stand.

## 2. Why the F1 failure is the better outcome [P][B]
**I pre-registered a limit on this round before fitting** (F5): the cosine ease **(1 − cos πt)/2 is exactly** the two-state Rabi population **sin²(Ωt/2)**, so a cosine win would have been worthless — it could not have told an animator's easing from a physical population transfer. I recorded that in advance so a cosine win could not later be misread as evidence of physics.

**Linear winning is a different matter entirely.**

> **No physical two-state population transfer is linear in time.** Rabi gives sin²(Ωt/2); adiabatic passage gives a tanh-like sigmoid; spontaneous decay gives an exponential. **A straight line is none of them.**

Mean RMS residual across all 24 fitted components: **linear 0.1905**, smoothstep 0.1977, cosine 0.2008. The ℓ ball is linear in 8 of 12 fits, the m ball in 5 of 5. **The n ball is the one exception** — smoothstep or cosine in 6 of 7 fits, which is the only place the animation eases anything.

**So the failed prediction settles [E41] decisively in the direction I could not have reached by passing it.** The interpolation is cosmetic.

## 3. Two more animation signatures [V][B]
**F2 passed:** when a transition moves more than one quantum number, the balls start and stop together — spreads of 0, 1, 1 and 3 frames. **(3,1,1) → (2,0,0) is synchronised to the frame.** A physically driven cascade has no reason to align like that; an animation timeline does.

**And the selection rules are violated [D, development].** The settled sequence breaks the electric-dipole rule |Δℓ| = 1 at **5 of 18 steps**:

| step | Δℓ |
|---|---|
| (5,0,0) → (4,0,0) | **0** |
| (4,1,0) → (4,1,1) | **0** |
| **(5,3,1) → (6,0,0)** | **−3** |
| (5,1,1) → (4,1,1) | **0** |
| (4,1,1) → (3,1,1) | **0** |

The Δℓ = −3 jump is forbidden outright for a single photon. **This is recorded as development, not graded**, because the trajectory was extracted in L4229's amendment and was therefore already seen.

**F3 failed because the durations are not a fixed timeline either** — they run 2 to 17 frames, with long pauses at 14 and 17. The animation holds some states longer than others. That is an editorial choice, not a rate.

## 4. What this means for watching it [D]
Putting L4225, L4229 and this round together, the honest account of what you are looking at:

- **38% of frames are hydrogen eigenstates** — those are real, and their ring and lobe structure is exactly what the node laws say.
- **62% are blends of two states**, and the blend is **linearly interpolated** — a shape no physical process produces.
- **The sequence is a tour, not a cascade**: five of its eighteen steps are dipole-forbidden, including a Δℓ = −3.
- **Where real motion does exist** — the steady azimuthal current of a definite-m state, L4225 — it produces **no visible change at all**, because the density is φ-independent.

> **So nothing moving on that screen is the atom moving. The brightness that travels is the animator's cross-fade; the circulation that is physically real is invisible.**

That is not a criticism of the animation, which is a teaching illustration and a good one. It is the answer to what it entails.

## Summary
- **[E41] closed, by a failed prediction.** The interpolation is **linear** — it wins 14 of 24 component fits with the lowest mean residual (0.1905 against 0.1977 and 0.2008). **No physical population transfer is linear**, so this settles the question in a way a cosine win could not have, since cosine ease and Rabi population are the same function — a limit I recorded before fitting.
- **The n ball is the only eased component** (smoothstep or cosine in 6 of 7 fits); ℓ and m are straight lines.
- **F2 passed: the balls move together**, spreads of 0–3 frames, with (3,1,1) → (2,0,0) synchronised exactly. An animation-timeline signature.
- **F3 failed: durations run 2 to 17 frames**, so there is no fixed transition length either. Some states are simply held longer.
- **Five of eighteen steps are dipole-forbidden**, including **(5,3,1) → (6,0,0) with Δℓ = −3**. Recorded as development since the trajectory was already seen.
- **The combined verdict is cosmetic**: linear blending, synchronised balls, forbidden steps. The one physically real motion in a stationary hydrogen state — azimuthal current — is invisible by construction.

## Potential leads for future research
- **[E42 the n ball's easing]** The n ball is eased where ℓ and m are linear. That asymmetry is odd enough to be deliberate — possibly the radial scale is being animated separately from the angular structure. **Pre-register whether the n-ball curve matches a radial-expectation-value interpolation ⟨r⟩ ∝ n² before fitting**, which would be the one genuinely physical element in the whole animation.
- **[E43 the held states]** The 14- and 17-frame pauses mark states the animator chose to dwell on. Check whether they are the visually distinctive ones (ℓ = 0 rings, or maximal-ℓ lobes) — a small point about what the illustration is for, answerable from the trajectory already in hand.
- **[E38 carried, still the best physics route]** The Stark effect as a non-vacuous function on the (m₁, m₂) grid.
- **[E40 carried]** A proper colour-template frame reader, now worth building since two animations have needed one.
- **[E39, E37, A6 reframed, E34, E32, E36, E16, E17, E4, E19, E20, A7, A8 carried]** As listed in `LEADS_consolidated_20261224.md`.
