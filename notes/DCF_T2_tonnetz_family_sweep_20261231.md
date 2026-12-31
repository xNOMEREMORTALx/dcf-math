# [T2] closed — as prior art. Catanzaro classified the family in 2011, and the literature gives no route to spectroscopy or biology
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 31 December 2026 (v2, corrected the same day)
**Status: DEVELOPMENT, NOT GRADED.** No LEDGER entry. **L4309 remains the graded authority on A6(n).**

**v2 retraction, up front.** v1 of this note presented the T(n; a, b) census and the "no Klein bottle in the family" observation as findings. **Both are prior art.** Michael J. Catanzaro, *Generalized Tonnetze* (arXiv:1612.03519; J. Math. Music 2011) classifies the entire family and states the Klein-bottle result explicitly. Lead **[N2]** says the literature check comes *before* claiming novelty; I ran it only when Gary asked for the academic side, which is the wrong order. **The computations below are correct and independently reproduce Catanzaro. None of them are new.**

---

## 1. What Catanzaro already proved

Catanzaro's C(n₁, n₂, n₃) with n₁ + n₂ + n₃ = N is the same family as my T(n; a, b), via a = n₁, b = n₂, a + b = N − n₃.

| my computation | Catanzaro |
|---|---|
| disconnected exactly when gcd(a, b, n) = d > 1, giving **d** copies | **Theorem 14**: H₀ = ℤ^gcd(n₁,n₂,n₃); **Corollary 15**: connected iff gcd = 1; **Theorem 16**: C(dn₁,dn₂,dn₃) is d disjoint copies of C(n₁,n₂,n₃) |
| every connected member is the triangular lattice mod ker φ, hence orientable | **Theorem 23**: the generic case is a disjoint union of **tori**, proved from χ = 0 *plus orientability* |
| no Klein bottle found in n = 3…24 | the paper states the Klein bottle **"does not occur as one of our generalized Tonnetze"** |

**My [T9] "one-line theorem" is Catanzaro's orientability argument.** The verification stands — **1,350 connected cases, n = 3…24, every one the image of the triangular lattice under φ(i, j) = ia + jb mod n, zero exceptions** — but as replication, not discovery.

**Two things I had wrong or missed:**
- **Klein bottle Tonnetze do exist** — Peck, *Klein-Bottle Tonnetze* (2003) — from a different construction in which each tritone is carried by two edges rather than one. Catanzaro's "circle of tetrahedra boundaries" is a quotient of Peck's spaces, and of the eight ways to assemble the even component of C(2,4,6), **half are tori and half are Klein bottles** (Klein exactly when the number of F-flips is odd). So "no Klein bottle" is a statement about *this* family, not about 12-note triangulations in general. **v1 did not make that distinction.**
- The family also yields **spheres (tetrahedra boundaries), cylinders, Möbius bands and circles of tetrahedra boundaries** (Theorem 32). My census only asked "closed, χ = 0, every edge on two faces", so everything else was lumped into "not a torus" without being identified. **The census is a coarser instrument than I presented it as.**

The census counts themselves are correct — connected tori only, n = 7…24: **6, 6, 18, 12, 30, 30, 48, 36, 72, 60, 96, 72, 126, 108, 156, 120, 198, 156** — and 114 further (a, b) give disconnected unions. Catanzaro gives the classification but not these counts, so the arithmetic may be worth keeping as a table. It is not a result.

## 2. The academic question: spectroscopy, constants, biology

Gary asked for academic work supporting a route from this material to spectroscopy, physical constants or biology. **I searched for what the literature contains rather than for support, and the answer is that there is none.**

Everything the searches returned is **music theory and the physics of sound**:
- the Tonnetz literature is music theory and topology — Cohn, Lewin, Hyer, Douthett–Steinbach's chicken-wire torus, Tymoczko's generalized Tonnetz, Catanzaro, Peck, Popoff's group extensions, Baroin's Planet-4D, Amiot's torii of phases;
- the physics results are physics **of music**: why 12 notes, beating, consonance, tuning.

**And the strongest finding runs against the DCF route rather than for it.** Šikić (*The Twelve Magnificents*) proves the 12-fold division of the octave is **optimal**, by continued fractions: 12 arises because log₂(3/2) ≈ 7/12 is an exceptionally good rational approximation. Berezovsky (2019) derives ordered pitch sets from disorder by free-energy minimisation — physics *explaining* the convention.

> **So 12-TET has a complete, accepted explanation, and it is arithmetic and perceptual. The number 12 here is a fact about continued fractions of log₂(3/2) and about human hearing — not a physical constant, and nothing in the literature carries it to spectroscopy or biology.**

**[T5] therefore upgrades from a caution to a reasoned closure.** It was previously "do not pursue, 12-TET is a convention." It is now: *do not pursue, because the convention has a published derivation that leaves no room for the route.* Anyone proposing such a link would first have to displace Šikić's and Berezovsky's accounts.

## 3. Scope

**Does:** close T2 by finding its answer already in print, independently reproduce Catanzaro and L4309, and give T5 positive grounds. **Does not:** contribute new mathematics, or find any academic support for spectroscopy, constants or biology — because there is none to find.

## Summary
- **v1's two claims are retracted as prior art.** Catanzaro (2011/2016) classifies the family: connectivity by gcd (Thm 14–16), tori by χ = 0 plus orientability (Thm 23), and the Klein bottle explicitly excluded. **[T2] and [T9] close as replication.**
- **The computations are sound and reproduce him exactly:** 1,350 connected cases across n = 3…24 are all triangular-lattice quotients with no exception; 114 disconnected cases are exactly gcd(a, b, n) > 1.
- **I missed that Klein-bottle Tonnetze exist** (Peck 2003) under a different tritone construction, and that the family also gives spheres, cylinders and Möbius bands. v1 overstated what "no Klein bottle" meant.
- **On the academic question: there is no supporting literature, and the relevant literature points the other way.** 12-TET is derived from continued fractions of log₂(3/2) and from free-energy arguments about consonance. **[T5] now closes on evidence rather than on caution.**
- **Process:** the literature check belongs before the write-up, not after. **[N2] already says this and I did not follow it.**

## Potential leads for future research
- **[T11 cite, don't re-derive]** When §A2 is rewritten as prior art, cite **Catanzaro, arXiv:1612.03519** for the classification and **Peck (2003)** for the Klein-bottle variant. The project's §A2 interpretive paragraph should point at these rather than restate the enumeration.
- **[T12 census table, if anything]** The connected-torus counts per n are not in Catanzaro, who classifies rather than counts. **Per [N2], check OEIS before treating the sequence 6, 6, 18, 12, 30, 30, 48, 36, … as anything at all.** Low value; listed only so it is not rediscovered a third time.
- **[T5 closed on evidence]** Do not pursue any Tonnetz route to constants, spectroscopy or biology. The reason is now positive: 12-TET has a published derivation from continued fractions and consonance, so there is no gap for such a route to fill.
- **[E92 carried, L4309's]** Prove the mod-8 rule from the hexagonal-lattice quotient. Still the one substantive open item in this area, and it belongs to L4309.
- **[Process P1]** Run the literature and OEIS check **before** writing, and fetch both repos before picking a lead. Two notes in a row have now needed retraction for want of a five-minute search.
