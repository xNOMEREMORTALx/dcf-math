# DCF L4229: the animation's trajectory mapped — 14 eigenstates, n never above 6, and **62% of its frames are mid-transition superpositions**. But three of my four predictions failed on my own measurement apparatus, not on the physics (blind 1 of 4)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 24 December 2026

**Pre-registration:** `PREREGISTERED_L4229_gif.txt`, SHA-256 `e8ff6cbf…dddd`, hashed, committed and pushed before the harness ran.
**Raw output:** `rounds_out/L4229_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4229_grade_output.txt`.
**The GIF is Ben Bartlett's work (@bencbartlett) and is not committed** — only measurements of it are recorded.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. The grade, and whose fault it was [✗]
| | prediction | result | verdict |
|---|---|---|---|
| **D1** | the (n, ℓ, m) reading is self-consistent in all 197 frames | **152/197** | **FAIL** |
| **D2** | radial rings = n − ℓ − 1 on ≥ 80% of stable frames | **8/39 = 20.5%** | **FAIL** |
| **D3** | the law fails more often on transition frames than stable ones | 0.779 vs 0.795 — **no difference** | **FAIL** |
| **D4** | the animation never exceeds n = 6, so never reaches the 121-state shell | **max n = 6** | **PASS** |

**1 of 4, and three of the failures are measurement faults of mine, not findings about hydrogen.** Diagnosed after grading:

1. **The centre was wrong by 18 pixels.** I used the brightness-weighted centroid, which is *not* the nucleus for a lobed state — it sat at (217.8, 198.2) where radial symmetry puts the nucleus at **(200, 198)**. Every compact-state radial profile was corrupted, which is the whole of D2.
2. **The marker detector could not handle sliding balls.** It picked the most saturated row, and when a ball was mid-slide it fell back to row 0 — producing the impossible |m| > ℓ in 45 frames, which is the whole of D1. The three balls are also *different colours* with different saturations (red for n, purple for ℓ, teal for m), and the dashes behind them are themselves tinted, so a single threshold cannot work.
3. **D3 did not fail because transitions behave well — it failed because my measurement was too noisy to tell.** The two rates differ by 1.6 percentage points. That is not evidence either way.

**The failures stand.** A harness fault is not the parser-only grader fix the protocol allows, so the fixed version ships as **amendment a, development, not graded** (`rounds/dcf_gif_L4229a_amendment.py`).

## 2. What the corrected measurement shows [V, development]
Reading each ball's position **continuously** — per-column auto-thresholds, sub-row centroid — rather than snapping to six discrete rows:

> **62% of the 197 frames (122) are mid-transition. Only 38% (75) sit on an eigenstate.**

**That is the substantive finding, and it confirms what your October session suspected.** The balls do not jump between values; they *slide*. The animation is interpolating superposition coefficients, so for most of its running time **the thing on screen is not any hydrogen eigenstate at all** — it is a weighted blend of two. The node laws were never going to hold on most frames, and my D2/D3 predictions were poorly posed for that reason as well as badly measured.

**The trajectory, 14 distinct eigenstates:**

| | states visited |
|---|---|
| n = 2 | (2,0,0) |
| n = 3 | (3,1,1) |
| n = 4 | (4,0,0), (4,1,0), (4,1,1) |
| n = 5 | (5,0,0), (5,1,1), (5,2,1), (5,3,1) |
| n = 6 | (6,0,0), (6,1,1), (6,2,1), (6,3,1), (6,4,1) |

The path climbs ℓ at fixed n, steps n up, climbs ℓ again, then unwinds: **n = 6, ℓ = 4 → 3 → 2, then down through n = 5, 4, 3 to (2,0,0) at the end.** It is a guided tour of the quantum numbers, not a physical process.

## 3. What this settles about 121 [B]
**D4 passed, and it is the one prediction that was correctly posed.** The indicator panel has six rows and **the animation never exceeds n = 6**. The largest shell it shows holds 36 states; every shell it touches totals 91.

> **It never reaches the n = 11 shell, which is the only place 121 states appear.** As with PoorLeno's plate in L4225 — 30 panels, and 121 is not a square pyramidal number — **this animation has no 121 in it either.**

**So both images you have been watching are now checked and neither carries the grid.** What does carry it is the thing L4225 found: hydrogen's n = 11 shell holds exactly 121 states, organised by SO(4) as an 11 × 11 grid of (m₁, m₂) pairs. **That is a fact about the eleventh shell, not about any picture of the first six.**

## 4. On the motion [D]
L4225 established the physics and nothing here changes it: a definite-m state has a φ-independent density and a steady azimuthal current ∝ m. **So visible travelling brightness in this animation is the interpolation between states — the 62% — not a stationary state circulating.** The indicator ball sliding *is* the mechanism: it is the animator's prescribed path through coefficient space.

## Summary
- **Blind 1 of 4.** Three predictions failed on my own apparatus: an 18-pixel centre error from using the brightness centroid instead of the nucleus, and a marker detector that could not follow sliding balls of three different colours. The failures stand; the fix ships as development-only amendment a.
- **The corrected reading gives the real finding: 62% of frames are mid-transition superpositions**, only 38% sit on an eigenstate. The balls slide rather than jump — the animation interpolates coefficients, exactly as your October session suspected.
- **The trajectory is 14 eigenstates**, climbing ℓ at fixed n from n = 2 up to n = 6, ℓ = 4, then unwinding back down to (2,0,0).
- **D4, the one well-posed prediction, passed: n never exceeds 6.** The animation never reaches the n = 11 shell, so it contains no 121 — just as PoorLeno's plate does not.
- **Both images are now checked and neither carries the grid.** The 121 lives in hydrogen's eleventh shell and its SO(4) 11 × 11 structure (L4225), not in any picture of the first six shells.

## Potential leads for future research
- **[E40 a proper frame reader]** The amendment works but still loses the ℓ and m balls in some frames. A clean reader would template-match each ball by its own colour (red, purple, teal) rather than by saturation, and would report sub-row position with an error bar. Worth doing once properly, since any future animation Gary brings will need the same tool.
- **[E41 measure the interpolation]** With continuous ball positions in hand, the actual interpolation curve between two states can be extracted — linear, eased, or physical. If it is physical, the frames would track a genuine two-state Rabi beat and the node structure would follow a known law; if it is eased, it is pure animation. **Pre-register which before fitting.** This is the sharpest remaining question about the GIF.
- **[E38 carried, still the best route]** The Stark effect as a non-vacuous function on the (m₁, m₂) grid — the only path I can see that would make the hydrogen correspondence more than an index-set match.
- **[E39, E37, A6 reframed, E34, E32, E36, E16, E17, E4, E19, E20, A7, A8 carried]** As listed in `LEADS_consolidated_20261224.md`.
