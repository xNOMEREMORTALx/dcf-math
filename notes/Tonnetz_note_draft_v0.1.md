# Distinct triadic Tonnetze in n-tone equal temperament, and a torus with a glide-reflection semitone
### Note draft v0.1 · Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 28 December 2026
*Target: Journal of Mathematics and Music (short note), after the literature check in §6. Status: development, not graded.*

---

## Abstract (draft)

A generalised Tonnetz T(a, b, c) in n-tone equal temperament (a + b + c = n) has vertices ℤ/n and triangles {x, x+a, x+a+b}, {x, x+b, x+a+b}. Catanzaro (2011) showed it is a torus exactly when a, b, c are distinct, none equals n/2, and gcd(a, b, c) = 1.

We add three results about the shape of these tori once the note names are forgotten:

1. **Isomorphism.** Two torus Tonnetze in n-TET are isomorphic as triangulated surfaces iff their step patterns differ by multiplication by a unit of ℤ/n. In 12-TET the neo-Riemannian T(3,4,5) is therefore the same torus as the chromatic T(1,3,8), and the five triadic tori collapse to three.
2. **Count.** The number of distinct Tonnetz tori in n-TET equals the number T(n) of 6-regular torus triangulations (Brehm–Kühnel), minus a correction from scaled lattices that vanishes for square-free n. For prime p this gives ⌊(p−1)/6⌋, Brehm–Kühnel's own corollary.
3. **A non-Tonnetz with ℤ/n symmetry.** For 7 ≤ n ≤ 200, a 6-regular torus with a regular ℤ/n symmetry that is *not* a Tonnetz exists iff n ≡ 4 (mod 8). It is unique: Lutz's A₆(n), on which the semitone shift acts as a glide reflection. In 12-TET it is the torus of the 12 chromatic clusters {x, x+1, x+2} and the 12 sus chords {x, x+2, x+7}.

---

## 1. Setting

A torus Tonnetz is the regular triangular tiling A₂ divided by the sublattice

> L(a,b) = ker( ℤ² → ℤ/n, (i, j) ↦ i·a + j·b ).

The tiling's unit steps (1,0), (0,1), (1,1) become the intervals a, b, a + b. The quotient ℤ²/L is cyclic of order n. Conversely, every 6-regular triangulation of the torus is A₂/L for some sublattice L of minimum norm ≥ 7 (Altshuler 1973; Negami). In this language, Catanzaro's criterion says that L(a,b) has index n and contains no vector of norm 1, 3 or 4.

## 2. Isomorphism (Theorem 1)

**Theorem 1.** T(a,b,c) ≅ T(a′,b′,c′) as triangulated surfaces iff (a′,b′,c′) is a rearrangement of (ua, ub, uc) mod n for some u ∈ (ℤ/n)^×.

**Proof.**
1. A combinatorial isomorphism of two such tori lifts to an automorphism x ↦ Mx + t of the tiling, with M in the 12-element group D₆. So the tori are isomorphic iff M·L = L′ for some M ∈ D₆.
2. M·L(a,b) is the kernel of φ∘M⁻¹. Since M permutes the six unit vectors, φ∘M⁻¹ sends them to ±a, ±b, ±c in some order. So M·L(a,b) is the lattice of a rearrangement or inversion of the same triad.
3. Two surjections ℤ² → ℤ/n have the same kernel iff they differ by an automorphism of ℤ/n, that is, by a unit. ∎

**Check.** Lattice-symmetry classes and unit-orbit classes agree for every n ≤ 40 (`tonnetz_classes.py`).

**Prior art.** Nurowski (arXiv:2605.25649, 2026) shows that the isomorphisms between the 12-TET and 10-TET systems *can be* induced by affine note maps. Theorem 1 is the converse, that *every* isomorphism has this form, for all n. We have not found it stated elsewhere (§6).

**12-TET:**

| class | triads | relation |
|---|---|---|
| A | T(3,4,5) ≅ T(1,3,8) | ×5 (circle of fifths ↔ chromatic) |
| B | T(1,2,9) ≅ T(2,3,7) | ×7 |
| C | T(1,4,7) | alone |

## 3. Count (Theorem 2)

**Theorem 2.** Let T(n) be the number of 6-regular torus triangulations with n vertices (OEIS A129033, closed form in Brehm & Kühnel). The number of distinct torus Tonnetze in n-TET is

> Tonn(n) = T(n) − Σ_{e ≥ 2, e² | n} C(n/e², ⌈7/e²⌉),

where C(k, m) counts D₆-classes of index-k sublattices with cyclic quotient and minimum norm ≥ m.

**Proof.**
1. A torus is a Tonnetz iff ℤ²/L is cyclic.
2. By Smith normal form, a non-cyclic L is uniquely e·L′, with e ≥ 2, e² | n, and L′ cyclic of index n/e².
3. The norm condition scales by e².
4. D₆ commutes with scaling, so classes of L correspond to classes of L′. ∎

**Corollaries.**
- For square-free n, Tonn(n) = T(n).
- For prime p, Tonn(p) = ⌊(p−1)/6⌋. This is Brehm–Kühnel's Corollary 2, rederived independently.

**Check.** The decomposition matches brute force for 7 ≤ n ≤ 100 (`g2b_check.py`).

**Relation to L4165.** L4165 counts *labelled* generator pairs, f(n) = (J₂(n) − c·φ(n))/2. Theorem 2 counts *unlabelled* tori. By Theorem 1, f(n) is Tonn(n) weighted by orbit sizes under the units.

| n | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 24 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tonn(n) | 1 | 1 | 1 | 1 | 1 | **3** | 2 | 2 | 4 | 3 | 2 | 4 | 3 | 5 | 6 | 9 |
| T(n), A129033 | 1 | 1 | 2 | 1 | 1 | 4 | 2 | 2 | 4 | 5 | 2 | 5 | 3 | 6 | 6 | 11 |

Microtonal systems: 19-TET has 3 distinct triadic tori, 31-TET has 5, 53-TET has 8.

## 4. The glide-cyclic torus (Proposition 3, computational)

**Definition.** A 6-regular torus is *cyclic* if ℤ/n acts regularly on its vertices (Lutz). Every Tonnetz is cyclic through its translations.

**Proposition 3 [verified for 7 ≤ n ≤ 200].**
- A cyclic 6-regular torus on n vertices that is not a Tonnetz exists iff n ≡ 4 (mod 8).
- It is unique.
- Its ℤ/n generator is a glide reflection.
- Its translation lattice is ⟨(n/2, 0), (4, 2)⟩, so its translation group is ℤ/2 × ℤ/(n/2).
- It is isomorphic to Lutz's A₆(n), generated by the triangles [0,1,2] and [0, 2, (n+2)/2].

**What is proved.** A glide generator g has g² a translation of order n/2, and non-cyclic translations force 4 | n.

**What is open.** The exclusion of n ≡ 0 (mod 8), and uniqueness.

**Evidence.**
- The census reproduces Lutz's genus-1 counts for n = 7…21.
- Brute-force graph isomorphism confirms that A₆(12), A₆(20) and A₆(28) are not Tonnetze.
- Lattice development confirms that A₆(n) *is* a Tonnetz for n ≡ 0 (mod 8).

**In 12-TET**, A₆(12) has:
- the 12 pitch classes as vertices, 36 edges with intervals 1, 2 and 5, and 24 triangles;
- as triangles, the 12 chromatic clusters (set class 012) and the 12 sus chords {x, x+2, x+7} (set class 027).

It is a torus with the same counts as the neo-Riemannian Tonnetz, built from two chord types, on which moving every note up a semitone is a mirror-glide rather than a slide.

**Relation to L4217.** L4217 found a 121-cell *Klein bottle* with a glide gluing. Proposition 3 concerns *orientable* tori whose symmetry, not whose gluing, is a glide.

## 5. Discussion

The topological question (which triads give a torus) is settled by Catanzaro. The questions here are about *shape*:
- Theorem 1 makes the classical M₅/M₇ duality the *only* source of coincidence between Tonnetze.
- Theorem 2 reduces their number to a classical count.
- Proposition 3 shows that "a 12-note torus with semitone symmetry" is not the same thing as "a Tonnetz".

That last point fits Gary's original picture of two hexagrams stacked into a torus. The 12 notes can wrap into a torus in more than one way, and one of the ways is a reflection.

## 6. Before submission

- **Literature, Theorem 1:** search regular-map literature (Coxeter–Moser; Brehm–Kühnel §3; Thomassen; Knödler's prime-case work) for "isomorphism ⇔ unit multiplier".
- **Literature, Proposition 3:** search Lutz and Brehm–Kühnel for glide-cyclic tori; check Yust's two-chord-type Tonnetz graphs for the 012/027 torus.
- **Proof, Proposition 3:** case analysis over R-invariant lattices (rectangular vs centred) with the explicit form above.
- **Code:** all scripts are in `notes/tonnetz_note_code/` (enumeration, classes, census to 100, glide census to 200, Theorem 2 check).

**References (to complete):**
- Altshuler (1973), *Construction and enumeration of regular maps on the torus*, Discrete Math. 4.
- Brehm & Kühnel, *Equivelar maps on the torus*, European J. Combin. 29 (2008), journal details to confirm; Stuttgart preprint 2006/013.
- Catanzaro, *Generalized Tonnetze*, J. Math. Music 5 (2011) 117–139.
- F. H. Lutz et al., *Equivelar and d-covered triangulations of surfaces II* (arXiv:1001.2779); full author list to be confirmed.
- Nurowski (arXiv:2605.25649, 2026).
- Cohn (1997), *Neo-Riemannian operations…*, J. Music Theory.
- OEIS A129033, A054318, A006061.

---

## Summary
This is the first draft of the Tonnetz note. It contains:
- **Theorem 1 (proved):** Tonnetze are the same torus exactly when their intervals differ by a unit multiplier, so 12-TET's five triadic tori are three.
- **Theorem 2 (proved):** the count of distinct Tonnetze reduces to Brehm–Kühnel's torus count minus scaled lattices; it equals ⌊(p−1)/6⌋ for primes, which is prior art.
- **Proposition 3 (verified to n = 200, proof partial):** exactly one non-Tonnetz cyclic torus exists, iff n ≡ 4 (mod 8). Its semitone symmetry is a glide reflection, and in 12-TET it is the cluster + sus-chord torus.

The code is committed with the note. Prior art is mapped, and novelty is claimed only where no source was found.

## Potential leads for future research
- **[TN1 literature]** The two searches in §6. They decide whether the note is publishable as new.
- **[TN2 glide proof]** Finish Proposition 3 by case analysis.
- **[TN3 figure]** Draw A₆(12) and T(3,4,5) side by side on the hexagonal tiling, with the glide axis marked.
- **[TN4 musical reading]** Ask a music theorist whether the 012/027 torus has been used analytically (e.g. in post-tonal voice-leading spaces).
