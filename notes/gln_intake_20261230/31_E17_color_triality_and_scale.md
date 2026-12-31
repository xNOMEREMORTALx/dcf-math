# 31 — Does the vanishing structure touch colour charge and confinement? Z3 test, and where scale could enter
*Gary NOMEREMORTAL Mason · DCF · 31 Dec 2026 · development, not graded, record unchanged*

## 1. The structural parallel that exists
- Colour charge: SU(3) has centre ℤ/3 (triality). A colour-neutral state is one whose triality-weighted combination vanishes (three quarks, or quark + antiquark).
- Here: the alternating sum T = Σ(−1)^k r_k is a ℤ/2-twisted sum over the period; it vanishes when the remainders pair off. The ℤ/3 analogue is a sum with period-3 weights w_{k mod 3} (weights summing to 0, "neutral").

## 2. Test [development; n = 400…1500, bases 2–16, a ≤ 6, cases with 3 ∣ c; r_k = q^k mod n]
- Closed form (proved by the same geometric-series argument as note 27; checked on every case, 0 failures): for weights (1,−1,0), T₃ ≡ (1−q)(q^c−1)/(q³−1) (mod n); for weights (1,1,−2), T₃ ≡ (1+q−2q²)(q^c−1)/(q³−1) (mod n).
- Vanishing needs n to divide that closed form: weights (1,−1,0): 0 vanishings among 4,585 cases where it fails; 4,476 of 9,622 (0.465) where it holds. Weights (1,1,−2): 0 of 3,260 where it fails; 3,853 of 10,947 (0.352) where it holds.
- Shuffle null (same weights on shuffled remainders): 0.0042 and 0.0085 against observed 0.315 and 0.271 over all cases; the alternating ℤ/2 sum gives 0.2746 against 0.0071 in the same range.

So the ℤ/3-twisted sums behave exactly like the ℤ/2 sum: same mechanism (a divisibility condition on a geometric series, then a size condition), similar vanishing shares. **Reading:** the phenomenon is "a periodic weight pattern of period m on a ℤ/c cycle of residues", not specific to 2 or to 3. Any period-m neutral weight vector (weights sum 0) would give the same kind of result. Nothing here singles out three.

## 3. Where do these numbers interact with physics? Scale, energy, time
- None of these quantities carries a unit. n, b, q = bᵃ, c and r_k are integers in a chosen base; the results hold for bases 2–16 equally. A statement about colour confinement needs a scale (Λ_QCD ≈ 200 MeV, confinement radius about 1 fm, time about 3×10⁻²⁴ s for light to cross 1 fm). No quantity in these identities produces any of them, and choosing a base b or period n to match one would be a free choice, not a prediction.
- Confinement in QCD is a dynamical statement (the energy of a colour flux tube grows linearly with separation, string tension about 0.9 GeV/fm). The digit sums are exact number theory; they contain no dynamics.
- What the parallel can legitimately support: (i) a mathematical model for colour-neutral combination as a vanishing twisted sum; (ii) the earlier Tonnetz triality results (A₂ cosets, ℤ/3 grading) already in the quarantine ledger. Neither says anything about energy or time.
- A guiding-geometry reading (the numbers organising a lattice such as the A₂ weight lattice, which does underlie SU(3)) is mathematically real for the A₂ lattice itself (notes 09–11); the link from that lattice to *these digit sums* is not established.

## Summary
The ℤ/3 analogue of the alternating sum has the same structure (a Lean-style geometric-series congruence, 0 vanishings when it fails, 0.27–0.47 when it holds) and vanishes far above the shuffle null, but so would any periodic neutral weighting, so it does not single out colour. These are unitless integer identities and contain no energy, time or length scale, so no scale-based link to confinement follows. The relation to colour charge stays a structural analogy (ℤ/3 centre ↔ period-3 neutral weights).

## Potential leads for future research
- **[E17ad General period m]** prove the closed form for weights of period m (any neutral vector) and tabulate vanishing shares for m = 2…8; if the share depends only on how many weights are nonzero, the "triality" reading is empty; if m = 3 is special, that would be a genuine signal.
- **[E17ae Z3 vs ω]** test weights given by cube roots of unity inside ℤ[ω]/(p) (primes p ≡ 1 mod 3), where a primitive cube root exists mod p: vanishing there is the exact ℤ/3-eigenmode, closer to SU(3) centre structure.
- **[E17ab Spread of t]** P(t = 0) ∝ 1/√c; explains the decline of the share with n.
- **[E17ac Blind round L4325]** n = 5001–7000, predict share in [0.27, 0.33].
- **[Not pursued]** any energy/time matching to Λ_QCD or the fm scale: no free-parameter-free definition exists in this framework.
