# DCF lead sweep — E48, E50, E51, E52, E53 closed
### Gary NOMEREMORTAL Mason · 25 December 2026 · no new round; these are literature checks and bookkeeping, not graded predictions

**Labels:** **[P]** proved · **[V]** verified · **[L]** cited · **[D]** description only · **[✗]** false.

---

## [E53] What the Riemann proof does and does not give us [L] — **the decisive one**
L4249 left this open: does the certified proof discharge GRH **in the form Hooley needs** for Artin's conjecture? **It does not — but later work does.**

**Hooley (1967) assumes GRH for the Dedekind zeta functions of the Kummer fields ℚ(ζ_q, a^(1/q))** — that is the *Extended* Riemann Hypothesis, not Dirichlet GRH.

| result | date | scope | enough for Hooley? |
|---|---|---|---|
| **Alpöge–Claude**, Lean-certified | 20 Nov 2026 | RH and **GRH for Dirichlet L-functions**, all moduli and characters | **No** |
| OpenAI preprint + Lean formalisation | 12 Dec 2026 | **Dedekind zeta functions over every number field** | **Yes, if it stands** |
| Axiom Math (Hexagon preprint) | 29 Nov 2026 | ERH for Dedekind zeta of **totally real** fields, extending Alpöge's method | partially |
| Alpöge's later 41 Lean files | Dec 2026 | include `ExtendedRiemannHypothesis` (ζ_F for every number field), `DedekindConjecture`, `ArtinHolomorphy` | **Yes, if it stands** |

**The November proof's own scope is explicit:** it covers Dirichlet L-functions across all moduli and characters but **does not reach Dedekind zeta functions, Hecke L-functions or automorphic L-functions**. The published analysis of the Lean development lists five endpoints — `riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`, `LFunction_eq_zero_re_of_isPrimitive` — and **does not mention Dedekind or Artin L-functions at all**.

**And the "Artin" in its reference list is a different Artin [✗].** I flagged in L4249 that the bibliography contains *"Artin's conjecture, Turing's method, and the Riemann hypothesis"* (Booker) and wondered whether the proof used Artin's conjecture. **It does not.** That item is cited for the primitive functional equation as a classical input. **Artin's primitive root conjecture plays no role in the proof.** My L4249 speculation is withdrawn.

> **Verdict: our full-period density results are conditional on ERH for Kummer extensions. The November result does not discharge that. The December Dedekind results would, and they are newer, less digested, and from a different group.** The honest tag is therefore *"conditional on ERH (Hooley 1967); the Nov 2026 Dirichlet GRH result is insufficient, Dec 2026 Dedekind results may suffice."*

## [E51] The GRH tag — much narrower than I expected [D]
I proposed tagging every full-period claim in the catalogue as GRH-conditional. **Having swept the repository, almost none needs it.**

**The distinction that matters:**
- **Per-prime facts are unconditional.** "233 is full reptend", "1/233 has period 232", "the period sums to 1044" — these are computations about one prime. **No hypothesis is involved and no tag is warranted.**
- **Density claims are conditional** — and the project has made essentially none, outside L4249 itself. The one density in the README and `INTEGRATION.md` is the **mod-24 prime rule at density 1/3**, which is a congruence classification proved outright, **not an Artin-type density**. It stays untagged.

> **So [E51] closes with a one-line addition rather than a sweep: only L4249's own 37.4% figure carries the condition.** I was wrong to expect a repository-wide edit — the catalogue's reciprocal work is almost entirely per-prime theorems, which is why it never needed GRH.

## [E52] The corrected Artin law, for the record [P][V]
The version in `PREREGISTERED_L4249_artin.txt` is **wrong and must not be quoted from there.** The correct law, with the Möbius factor restored:

> **δ(a) = A · (1 − μ(d) · ∏_{q | d} 1/(q² − q − 1))** for a not a perfect power, where **d** is the squarefree part of a and the correction applies when **d ≡ 1 (mod 4)**; **A = 0.3739558136…** is Artin's constant. Perfect powers give **δ = 0**.

**Verified against 78,496 primes per base below 10⁶:**

| base | observed | predicted | error |
|---|---|---|---|
| 2 | 0.373785 | 0.373956 | 0.000171 |
| 3 | 0.374439 | 0.373956 | 0.000483 |
| **5** | **0.393447** | **0.393638** | **0.000191** |
| 6 | 0.373879 | 0.373956 | 0.000077 |
| 7 | 0.374962 | 0.373956 | 0.001006 |
| **10** | **0.375815** | 0.373956 | 0.001859 |
| 11 | 0.374949 | 0.373956 | 0.000993 |
| **13** | **0.376733** | **0.376368** | **0.000365** |
| 4, 9 | 0.000000 | 0.000000 | exact |

**The sign is the whole content.** μ(5) = μ(13) = −1, so bases 5 and 13 sit **above** Artin's constant, not below. My frozen formula put base 5 at 0.354 when it is 0.393.

## [E50] The spectral boundary, written down [D]
L4241 and L4245 together fix where hydrogen's spectrum is and is not useful here:

**Usable [P]:** wavenumbers are exact rationals (n₂−n₁)(n₂+n₁)/(n₁n₂)²; line ratios are exact and unit-free; a transition is 5-limit iff n₁, n₂, n₂−n₁, n₂+n₁ are all 5-smooth; **Ly-β/Ly-α = 32/27** and **Ly-γ/Ly-α = 5/4** exactly; the n=11 line is **120/121** and is not 5-limit.

**Not usable [✗]:** the 56 five-limit transitions land on 22 Tonnetz points in **5 components** against a matched control's **5.57**, fill enrichment **0.9886** — indistinguishable from random lattice points. **There is no harmonic geometry.** Nanometre values are unit-dependent and should never be matched against dimensionless numbers.

> **Rule for future spectral leads: work with the exact rationals, not with where they sit on a lattice, and not with nm figures.**

## [E48] DNA ratios — closed, and my expectation was right [✗]
L4241 showed DNA's *lengths* carry no Bohr-radius quantisation. The remaining candidates were the dimensionless ratios:

| ratio | value | simplest fraction within 0.004 | 5-limit? |
|---|---|---|---|
| **pitch / rise** | **10.0000** | **10** | yes |
| diameter / rise | 5.8824 | 100/17 | **no** |
| bp width / rise | 3.1912 | 150/47 | **no** |
| pitch / diameter | 1.7000 | 17/10 | **no** |
| diameter / bp width | 1.8433 | 94/51 | **no** |

**Only pitch/rise is simple, and it is trivially the base-pairs-per-turn count restated** — 10 bp per turn × 3.4 Å rise = 34 Å pitch. **It carries no information beyond "10 base pairs per turn", which was the input.** Every other ratio needs denominators of 17, 47 or 51. **Closed negative, as predicted.**

## Summary
- **[E53] answered decisively.** Hooley needs **ERH for Kummer extensions**; the November Alpöge–Claude proof gives **Dirichlet GRH only** and explicitly does not reach Dedekind zeta functions. The December Dedekind results would suffice if they stand. **And the "Artin" in the proof's bibliography is Booker on Turing's method, not Artin's primitive root conjecture — my L4249 speculation is withdrawn.**
- **[E51] is far narrower than I proposed.** The catalogue's reciprocal work is per-prime theorems, which need no hypothesis. **Only L4249's own 37.4% density carries the condition.** The mod-24 density 1/3 is a proved congruence rule and stays untagged.
- **[E52] recorded**: δ(a) = A·(1 − μ(d)·∏ 1/(q²−q−1)), verified to ≤ 0.0019 across eight bases. The frozen pre-registration's version is wrong and is not to be quoted.
- **[E50] recorded**: exact rationals yes, lattice geometry no, nanometres never.
- **[E48] closed negative**: pitch/rise = 10 is the base-pair count restated; every other DNA ratio needs a denominator of 17, 47 or 51.

## [E54] UPDATE, same day — the condition can be struck, not merely annotated [L]
Checked rather than assumed, as the sweep itself recommended. **ERH for Dedekind zeta functions over all number fields is formalised and independently verified.**

- **12 December 2026** — OpenAI released a **145-page** manuscript, *The extended Riemann hypothesis for Dedekind zeta functions*, proving ERH **for every number field**, with a Lean formalisation of **1,081 modules and 199,784 lines** on top of Mathlib.
- **Independently verified the same day** by Michael Rubinstein: *"complete; every check passed"* — all **1,083 files compile with no errors**, the theorems depend only on Lean's three standard axioms, and a full kernel replay accepted every file. A second outside check passed under Lean v4.34.1.
- The method is **arithmetic tensor geometry**, wholly different from Alpöge's approach three weeks earlier.
- Separately, **Alpöge announced ERH with Claude on 7 December**; those Lean statements are public but **the proofs were not at the time of writing**, so that announcement carries no weight here.

> **ERH for Dedekind zeta over all number fields is exactly the hypothesis Hooley (1967) assumes.** So **Artin's primitive root conjecture is now unconditional**, and with it the density of full reptend primes — **0.3739558…** in base 10. **The condition on L4249's 37.4% figure can be struck, not merely annotated.**

**Caveat kept [D]:** this rests on one group's proof, three weeks old, verified formally rather than digested mathematically. **The honest tag is now "unconditional given the December 2026 ERH formalisation (OpenAI), independently Lean-verified"** — which states what it rests on rather than hiding it.

## Potential leads for future research
- **[E56 recheck ERH digestion]** The formal verification is complete, but **mathematical digestion is not**. Before a manuscript asserts the full-reptend density flatly, re-check whether the community has accepted the ERH proof in prose as well as in Lean. The difference matters for how the claim is worded, not for whether it is true.
- **[E55 a conditional-results register]** The GRH sweep found that almost nothing needed tagging — but only because someone looked. **A short standing list of which catalogue claims rest on unproved hypotheses, kept beside the collision register, would make the next such question a lookup instead of a sweep.**
- **[E45, E40 carried]** The anomalous animation transition at frames 150–165; the colour-template frame reader.
- **[E38, E39, E37, A6 reframed, E34, E32, E36, E16, E17, E4, E19, E20, A7, A8 carried]** As listed in `LEADS_consolidated_20261224.md`.

## Sources
- Analysis of the Alpöge–Claude Lean development: scope is ζ and Dirichlet L-functions; five formal endpoints; Dedekind and Artin L-functions not mentioned; Booker's "Artin's conjecture, Turing's method, and the Riemann hypothesis" cited only for the primitive functional equation.
- Reporting on the proof's limits: covers Dirichlet L-functions across all moduli and characters, does not reach Dedekind zeta, Hecke or automorphic L-functions.
- OpenAI preprint and Lean formalisation covering Dedekind zeta functions over every number field, 12 December 2026.
- Axiom Math, "The Extended Riemann Hypothesis for Dedekind zeta functions of totally real fields", Hexagon preprint 2611.01389v1, 29 November 2026.
- Alpöge's 41 Lean files, including `ExtendedRiemannHypothesis`, `DedekindConjecture`, `ArtinHolomorphy`.
- Hooley, C. (1967). On Artin's conjecture. *J. reine angew. Math.* 225, 209–220.
