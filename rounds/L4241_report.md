# DCF L4241: hydrogen's spectrum *is* exactly rational, so the Tonnetz question is arithmetic — Ly-β/Ly-α = 32/27, Ly-γ/Ly-α = 5/4, and a transition is Tonnetz-representable iff n₁, n₂, n₂±n₁ are all 5-smooth. The n=11 line is exactly 120/121 and is **not** representable. No enrichment, and no Bohr-radius quantisation in DNA (blind 6 of 7)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 24 December 2026

**Pre-registration:** `PREREGISTERED_L4241_spectra.txt`, SHA-256 `042f6790…0eff`, hashed, committed and pushed before the harness ran.
**Raw output:** `rounds_out/L4241_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4241_grade_output.txt`.

**Your question:** can hydrogen spectral lines and nm scales go into the Tonnetz and torus work, and does the scaling connect to DNA bonding?

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. Yes — and the reason is that the spectrum is exactly rational [P][B]
In Rydberg units a transition's wavenumber is

> **1/n₁² − 1/n₂² = (n₂ − n₁)(n₂ + n₁) / (n₁n₂)²** — an **exact rational**, verified for all **435** pairs with n₂ ≤ 30.

Ratios of two lines are therefore exact rationals **and unit-free**. The classical Tonnetz is 5-limit just intonation — ratios of the form 2^a·3^b·5^c — so "do hydrogen's lines live on the Tonnetz" is a precise arithmetic question, not an analogy. And the criterion is clean:

> **A transition is 5-limit if and only if n₁, n₂, n₂ − n₁ and n₂ + n₁ are all 5-smooth.** 435 of 435 agreement.

**Exact ratios worth having [V]:**

| ratio | exact value | interval |
|---|---|---|
| **Ly-β / Ly-α** | **32/27** | **Pythagorean minor third** |
| **Ly-γ / Ly-α** | **5/4** | **just major third** |
| Ba-β / Ba-α | **27/20** | acute fourth |
| Ly-α / Ba-α | **5/27** | — |
| Pa-α / Ba-α | 7/20 | **not 5-limit** |

**These are exact, not approximations.** 32/27 and 5/4 are the genuine intervals, to infinite precision.

## 2. The spoiling primes are 7, 11, 13 [B]
Blind, n₂ ≤ 30: **56 of 435 transitions are 5-limit.** The primes that break representability, in order of frequency:

> **7 (228 times), 11 (125), 13 (112)**, then 17, 19, 23, 29, 31.

**This is the same pattern the project keeps meeting.** 3 broke the magic square's diagonal (L4201); 2 was the code that could not see orientation (L4221); here 7 is the first prime past the 5-limit and it does the most damage.

## 3. The n = 11 line, exactly [P][B]
> **1/1² − 1/11² = 120/121**, and it is **not 5-limit**, because 121 = 11².

**So the classical Tonnetz cannot represent the transition into the shell that carries your 121 states.** Recorded plainly as **determined, not discovered**: 1 − 1/n² = (n²−1)/n² forces it for every n, and 11 fails only because 11 is not 5-smooth. But the consequence is real — **the 121 shell is exactly where the Tonnetz runs out**, which is the third time 11 has blocked something structurally (after the Eisenstein cyclic obstruction in L4217 and the mod-11 exclusion in L4185).

## 4. H4 failed, and the fault was my control [✗]
I predicted hydrogen is **not** enriched in 5-limit ratios, with an enrichment factor in [0.6, 1.6]. The harness returned **3.69** — apparently a strong enrichment. **It is an artefact of my control.**

Post-grading diagnosis: I drew four independent values uniformly from 1…60, mean 30.5. But the real quantities have means **n₁ = 10.3, n₂ = 20.7, n₂−n₁ = 10.3, n₂+n₁ = 31.0** — three of the four are systematically *smaller*, and **small integers are far more likely to be 5-smooth**.

| control | enrichment |
|---|---|
| my uniform control (unfair) | **3.69** |
| **size-matched control** | **1.42** |

**1.42 is inside the pre-registered band.** With a fair control the prediction would have passed. **There is no real enrichment: hydrogen's 5-limit transitions are simply the ones with small 5-smooth indices.** The failure stands, but it measures my control, not the spectrum.

## 5. On nm — use ratios, not nanometres [P][B]
> Ly-α / Ba-α computed in nanometres = **0.185185185185**, in ångström = the same to machine precision, = the exact rational **5/27**.

**The nanometre figure is unit-dependent; the ratio is not.** That is the general form of the 121.6 nm reading retired in L4193: a dimensionless number can only be matched to another dimensionless number. **So the answer to "can we incorporate nm scales" is: incorporate the ratios, which are exact and unit-free, and leave the nm values out.** Everything in this round is unit-free for that reason.

## 6. DNA — no Bohr-radius quantisation [✗][B]
Canonical B-DNA — **0.34 nm per base pair, 3.4 nm per turn, 10 bp per turn, 2 nm diameter**, with **two hydrogen bonds for A–T and three for G–C** — tested against the Bohr radius a₀ = 0.529177 Å:

| distance | multiples of a₀ | deviation from integer |
|---|---|---|
| rise 3.4 Å | 6.43 | 0.43 |
| pitch 34 Å | 64.25 | 0.25 |
| diameter 20 Å | 37.80 | 0.20 |
| base-pair width 10.85 Å | 20.50 | 0.50 |
| refined rise 3.36 Å | 6.35 | 0.35 |
| refined pitch 33.5 Å | 63.30 | 0.30 |

> **Mean deviation 0.339, against 0.25 for a uniform real. DNA's distances are *further* from integer multiples of a₀ than chance would put them.**

**There is no Bohr-radius quantisation in DNA's geometry, and the lead should be closed rather than pursued.** Note in particular that the diameter gives **37.80**, not 37 — so a reading of 37 there does not survive either. **The connection you were looking for is not in the lengths.** If there is one, it will be in the *ratios* — which is where this round says to look for everything.

## Summary
- **Hydrogen's spectrum is exactly rational**, so the Tonnetz question is arithmetic. 435 of 435 wavenumbers equal (n₂−n₁)(n₂+n₁)/(n₁n₂)², and **a transition is 5-limit iff n₁, n₂, n₂−n₁ and n₂+n₁ are all 5-smooth.**
- **Exact intervals, not approximations: Ly-β/Ly-α = 32/27** (Pythagorean minor third) and **Ly-γ/Ly-α = 5/4** (just major third).
- **56 of 435 transitions are Tonnetz-representable**, and the spoiling primes are **7 (228), 11 (125), 13 (112)** — blind pass.
- **The n = 11 line is exactly 120/121 and is not representable**, because 11 is not 5-smooth. **The 121 shell is precisely where the Tonnetz runs out** — the third structural block 11 has produced.
- **H4 failed on my control, not the data.** My uniform draw was not size-matched; with a matched control the enrichment falls from 3.69 to **1.42**, inside the band. **No real enrichment.**
- **Use ratios, not nanometres.** The Ly-α/Ba-α ratio is 5/27 exactly in every unit system; the nm figure is not. This generalises the retired 121.6 nm reading.
- **DNA shows no Bohr-radius quantisation** — mean deviation 0.339 against 0.25 chance, *worse* than random, and the diameter gives 37.80 rather than 37. **Lead closed.**
- **[E44] implemented**: the harness now carries a `separable()` guard that refuses to name a best model when the residual spread does not clear the noise floor.

## Potential leads for future research
- **[E46 the 5-limit transitions as a Tonnetz object]** 56 transitions are 5-limit. Each is a point 2^a·3^b·5^c, so they have **(b, c) coordinates on the Tonnetz lattice itself**. Plot them: do they form a connected region, a line, or scatter? This is the one place the spectral work could genuinely join the torus work, and it is cheap. **Pre-register the expected shape before computing.**
- **[E47 size-matched controls as policy]** H4 joins L4237 as a round decided by control quality rather than by data. **The base-rate control must match the observed size distribution**, not merely the range. Worth adding beside the E44 guard as a standing rule.
- **[E48 DNA ratios, not lengths]** Lengths show nothing. The dimensionless ratios — pitch/rise = 10, diameter/rise = 5.88, width/rise = 3.19 — are the only candidates left, and pitch/rise = 10 exactly is the one non-trivial integer in the set. Check whether it is 5-limit-meaningful or just the base-pairs-per-turn count restated. My expectation is the latter.
- **[E45, E40 carried]** The anomalous transition at frames 150–165; the colour-template frame reader.
- **[E38, E39, E37, A6 reframed, E34, E32, E36, E16, E17, E4, E19, E20, A7, A8 carried]** As listed in `LEADS_consolidated_20261224.md`.

## Sources
- B-DNA canonical geometry: 0.34 nm per base pair, 3.4 nm per helical turn, 10 base pairs per turn, 2 nm diameter; A–T pairs have two hydrogen bonds and G–C pairs three; base-pair width approximately 10.85 Å; refined pitch 3.35 nm and rise 3.36 Å.
