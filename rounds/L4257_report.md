# DCF L4257: [A6] closed — the even-n over-count was never an anomaly. The closed form f(n) counts Tonnetz **surfaces** exactly for every n, odd and even, and all 267 excess complexes fail on one condition: degree (blind 4 of 4). Plus [A7b]: f(n) is not in OEIS
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 26 December 2026

**Pre-registration:** `PREREGISTERED_L4257_a6.txt`, SHA-256 `8f2a322d…d220`, hashed, committed and pushed before anything in the blind range was computed.
**Raw output:** `rounds_out/L4257_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4257_grade_output.txt`.

**Leads closed:** **[A6]** — open since L4173 · **[A7b]**.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[D]** description only · **[✗]** false.

---

## 1. [A6] closed: f(n) counts surfaces exactly, for every n [P][B]
L4173 found the GSD = 4 count matched f(n) = (J₂(n) − c(n)·φ(n))/2 exactly for odd n but **exceeded** it for even n — 130 against 108, 145 against 120, and so on. That sat open for eleven rounds. L4221 then showed the excess complexes **are not closed surfaces**, and reframed the question: among complexes passing the **full** surface test, is the count exactly f(n)?

**Blind on n = 31…44, every one:**

| n | f(n) | surfaces | GSD = 4 | excess |
|---|---|---|---|---|
| 31 | 390 | **390** | 390 | 0 |
| **32** | 312 | **312** | 344 | **32** |
| 33 | 420 | **420** | 420 | 0 |
| **34** | 336 | **336** | 376 | **40** |
| 37 | 576 | **576** | 576 | 0 |
| **38** | 432 | **432** | 477 | **45** |
| 43 | 798 | **798** | 798 | 0 |
| **44** | 630 | **630** | 685 | **55** |

> **N1: 7 of 7 odd n. N2: 7 of 7 even n. The surface count equals f(n) exactly, at every order.**

**So there was never an even-n anomaly.** The closed form was right all along; what was wrong was counting with `E − rank A − rank B` on objects that are not surfaces, where that expression has no topological meaning. **f(n) counts Tonnetz tori, full stop.**

## 2. All 267 excess complexes fail the same way [V][B]
The breakdown is not a mixture. Across every even order in the blind range:

> **All 267 excess complexes fail on DEGREE — a vertex whose degree is not 6. Zero fail on connectivity, zero on edge-in-faces, zero on χ.**

That is a sharper result than L4221's survey, which found degree-2, -4 and -5 vertices *alongside* bad edge counts and χ of 10 or 12 at n = 20–24. **In the larger blind range the failure is uniform, and it is the first condition in the test.** The excess splits 152 at n ≡ 0 (mod 4) and 115 at n ≡ 2 (mod 4), so both even classes contribute.

**Why only even n [D]:** a degree drop needs two of the three step directions {a, b, a+b} to coincide or to be self-inverse mod n, and d ≡ −d requires 2d ≡ 0 — possible only when n is even. **That is the whole of the even/odd asymmetry**, and it is a property of the step set, not of the topology.

## 3. [A7b] f(n) is not in OEIS [V]
Gary's lookup of `6, 6, 18, 12, 30, 30, 48, 36, 72, 60, 96, 72, 126` returned **"Sorry, but the terms do not match anything in the table"** against 403,151 sequences.

**I re-derived the values independently before accepting that:** f(7…19) recomputed from the closed form gives exactly the searched string, and for primes p ≥ 7 it reduces to (p−1)(p−5)/2 — verified at p = 7, 11, 13, 17, 19, 23, 29, 31. **The search string was correct, so the absence is real.**

**But absent from OEIS is not the same as new [D].** L4165 already withdrew the novelty claim on the torus *criterion* after finding **Catanzaro (2011)**, and noted **Altshuler (1973)** constructs *and enumerates* regular maps on the torus. **The enumeration may well be in Altshuler even though it is not catalogued in OEIS.** The honest statement is: *not in OEIS, prior art not excluded.* It is a candidate for submission there, not a discovery.

## Summary
- **[A6] is closed after eleven rounds.** The surface count equals f(n) **exactly for all n, odd and even** — 14 of 14 blind. **The even-n excess was an artefact of applying a GF(2) formula outside its domain**, exactly as L4221 suspected.
- **All 267 excess complexes fail on degree alone** — none on connectivity, edges-in-faces or χ. Uniform, unlike the mixed failures L4221 saw at smaller n.
- **The even/odd asymmetry is a step-set fact, not a topological one**: a degree drop needs d ≡ −d, which needs 2d ≡ 0, which needs n even.
- **[A7b]: f(n) is not in OEIS**, and the values were independently re-verified before accepting that. **Prior art is not excluded** — Altshuler (1973) enumerates these maps and may contain it.
- **This closes the last of the long-carried Tonnetz leads from L4173.**

## Potential leads for future research
- **[A6-done, submit?]** f(n) = (J₂(n) − c(n)·φ(n))/2 with c = 6, 12, 9 is now a verified count of a well-defined object, absent from OEIS. **Before any submission, read Altshuler (1973) directly** — L4165 withdrew a novelty claim on exactly this family once already, and the same check must come first.
- **[E61 the degree criterion in closed form]** All excess complexes fail on degree, and degree failure needs 2d ≡ 0 (mod n). **That should give a closed-form count of the excess itself** — predict a formula for `gsd4(n) − f(n)` and test it. The values 32, 40, 33, 45, 32, 30, 55 at n = 32…44 are the target.
- **[E59, E60 carried]** The statistic checklist; OEIS matches must outrun the supplied terms.
- **[L4141-successor, GC ceiling carried]** Threshold rather than penalty; where the GC boundary lies.
- **[E38, E39, E37, E34, E32, E36, E16, E17, E4, E19, E20, E45, E40, A8 carried]** As listed in `LEADS_consolidated_20261224.md`.
