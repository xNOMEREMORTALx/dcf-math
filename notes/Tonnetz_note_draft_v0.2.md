# Distinct triadic Tonnetze in n-tone equal temperament, and a torus with a glide-reflection semitone
### Note draft v0.2 · Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 29 December 2026
*v0.2: Proposition 3 is now Theorem 3, with a proof; the related literature on Ádám's conjecture and on free vertex-transitive actions (Šuch 2011) is added.*
*Target: Journal of Mathematics and Music (short note), after the literature check in §6. Status: development, not graded.*

---

## Abstract (draft)

A generalised Tonnetz T(a, b, c) in n-tone equal temperament (a + b + c = n) has vertices ℤ/n and triangles {x, x+a, x+a+b}, {x, x+b, x+a+b}. Catanzaro (2011) showed it is a torus exactly when a, b, c are distinct, none equals n/2, and gcd(a, b, c) = 1.

We add three results about the shape of these tori once the note names are forgotten:

1. **Isomorphism.** Two torus Tonnetze in n-TET are isomorphic as triangulated surfaces iff their step patterns differ by multiplication by a unit of ℤ/n. In 12-TET the neo-Riemannian T(3,4,5) is therefore the same torus as the chromatic T(1,3,8), and the five triadic tori collapse to three.
2. **Count.** The number of distinct Tonnetz tori in n-TET equals the number T(n) of 6-regular torus triangulations (Brehm–Kühnel), minus a correction from scaled lattices that vanishes for square-free n. For prime p this gives ⌊(p−1)/6⌋, Brehm–Kühnel's own corollary.
3. **A non-Tonnetz with ℤ/n symmetry (proved).** A 6-regular torus with a regular ℤ/n symmetry that is *not* a Tonnetz exists iff n ≡ 4 (mod 8) and n ≥ 12. It is unique: Lutz's A₆(n), on which the semitone shift acts as a glide reflection. In 12-TET it is the torus of the 12 chromatic clusters {x, x+1, x+2} and the 12 sus chords {x, x+2, x+7}.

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

**Prior art and context.**
- Nurowski (arXiv:2605.25649, 2026) shows that isomorphisms between the 12-TET and 10-TET systems *can be* induced by affine note maps. Theorem 1 is the converse, that *every* isomorphism has this form, for all n.
- The 1-skeleton of T(a,b,c) is the circulant graph Cₙ(a, b, c). "Isomorphic iff related by a multiplier" is **Ádám's conjecture** for circulant graphs. It is false for graphs in general (16-vertex counterexamples) and true for Cayley-isomorphism (CI) groups (Muzychuk; Toida's conjecture, proved 2001–02).
- Theorem 1 says the Ádám property holds unconditionally for triangulated tori. That is consistent, because a surface isomorphism must preserve the triangles, not just the edges. It is not implied by the graph results.
- We have not found Theorem 1 stated elsewhere (§6).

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

## 4. The glide-cyclic torus (Theorem 3)

**Definition.** A 6-regular torus is *cyclic* if ℤ/n acts regularly on its vertices (Lutz). Every Tonnetz is cyclic through its translations.

**Theorem 3.** For n ≥ 7, a cyclic 6-regular torus on n vertices that is not a Tonnetz exists **iff n ≡ 4 (mod 8)**, and then it is **unique**. Its ℤ/n generator is a glide reflection. In the 120° basis (1, ω) its translation lattice is L = ⟨(n/2, 0), (n/4 + 1, 2)⟩, and its translation group is ℤ/2 × ℤ/(n/2). It is Lutz's A₆(n).

**Proof.** Work in the Eisenstein integers ℤ[ω]. The torus is ℤ[ω]/L with T = ℤ[ω]/L of order n.

1. **The generator is a glide.** The generator g lifts to an isometry of the tiling, x ↦ Mx + t with M ∈ D₆.
   - If M is a rotation of order r ≤ 6, the plane map is a rotation about some point. Then gʳ is the identity, so g has order ≤ 6 < n.
   - If the plane map is a pure reflection, g has order 2.
   - If M = I, g is a translation, which would make T cyclic.
   - So g is a glide reflection. Hence g(z) = R z + t with R a reflection in D₆. Up to conjugation by D₆, which only replaces the torus by an isomorphic one, either:
   - **(A)** R z = z̄, with axis along the norm-1 vector f = 1; or
   - **(B)** R z = −z̄, with axis along the norm-3 vector f = 1 + 2ω.
2. **The orbit of 0.** g² is the translation by s = t + R t. This s is R-fixed, so s = σf with σ ∈ ℤ. The orbit of 0 is {ks} ∪ {ks + t}, so regularity means:
   - s has order m = n/2 in T;
   - t ∉ ⟨s⟩ + L.
3. **T must be ℤ/2 × ℤ/m.** T has an element of order n/2 but is not cyclic, so T ≅ ℤ/2 × ℤ/m with m even. By Smith normal form L = 2L′, where ℤ[ω]/L′ is cyclic of order k = n/4.
4. **The axis vector generates.**
   - Elements of 2T have order dividing k, so s ∉ 2ℤ[ω]. Hence σ is odd.
   - Since f is primitive, the order of f in T is 2α, where α is the order of f in ℤ[ω]/L′ and α | k.
   - From order(σf) = 2k we get α = k. So f generates ℤ[ω]/L′.
   - Write L′ = ker φ, with φ: ℤ[ω] → ℤ/k, φ(f) = 1 and φ(ω) = c.
5. **R-invariance forces k odd.**
   - L′ = R L′ means φ∘R = uφ for a unit u. Applying this to f = Rf gives u = 1.
   - **(A):** Rω = −1 − ω gives −1 − c ≡ c, so 2c ≡ −1 (mod k).
   - **(B):** Rω = f − ω gives 1 − c ≡ c, so 2c ≡ 1 (mod k).
   - Either way, **k must be odd**, so n = 4k ≡ 4 (mod 8). This proves the exclusion of n ≡ 0 (mod 8).
6. **Case B is degenerate.** φ(1) = φ(f − 2ω) = 1 − 2c = 0, so 1 ∈ L′ and 2 ∈ L. That is a vector of norm 4, so the surface is not a triangulation (minimum norm must be ≥ 7).
7. **Case A exists, and c is unique.** c ≡ −1/2 (mod k), so L′ = ⟨(k, 0), ((k+1)/2, 1)⟩ and L = ⟨(2k, 0), (k+1, 2)⟩.
   - For k ≥ 3, L′ contains no unit vector, since φ(±1), φ(±ω) and φ(±ω²) are all non-zero. So L has minimum norm ≥ 12.
   - Take t = ω. Then s = ω + ω̄ = −1 has order 2k, and t ∉ ℤ + 2L′ because ω's coefficient is odd. So g(z) = z̄ + ω generates a regular ℤ/n action. ∎

**Checks.**
- The derived lattice equals the brute-force census lattice, and is glide-cyclic, for every odd k from 3 to 51.
- The census itself finds exactly one such torus iff n ≡ 4 (mod 8), for 7 ≤ n ≤ 200, and reproduces Lutz's genus-1 counts for n = 7…21.
- Graph isomorphism confirms A₆(12), A₆(20) and A₆(28) are this torus and not Tonnetze.

**Context.** Šuch (2011, *Acta Math. Univ. Comenianae* 80) classifies free vertex-transitive actions of wallpaper groups on toric maps, including pg on the triangular tiling, with quotient presentations pg₁(a; b) and pg₂(a; b). He does not determine when those quotients are cyclic. Theorem 3 answers that question for the {3,6} tiling.

**In 12-TET**, the torus A₆(12) has:
- the 12 pitch classes as vertices, 36 edges with intervals 1, 2 and 5, and 24 triangles;
- as triangles, the 12 chromatic clusters (012) and the 12 sus chords {x, x+2, x+7} (027).

It has the same counts as the neo-Riemannian Tonnetz, but it is built from two chord types, and moving every note up a semitone is a mirror-glide rather than a slide.

**Figure 1** (`notes/tonnetz_note_code/tonnetz_two_tori_fig.png`, script `fig_tonnetz.py`). The neo-Riemannian Tonnetz (left) and A₆(12) (right), each shown as one unwrapped period of the hexagonal tiling.

![Figure 1](tonnetz_note_code/tonnetz_two_tori_fig.png)

- In A₆(12) the horizontal rows are **whole-tone scales**, alternating between the two scales {C, D, E, F♯, G♯, A♯} and {C♯, D♯, F, G, A, B}.
- Cluster strips and sus strips alternate between those rows.
- Moving up a semitone swaps the two whole-tone rows, which is the glide.
- So this torus is literally built from Gary's two hexagrams: each whole-tone scale is one hexagram (two augmented triads, Tonnetz v2 §2), stacked in alternation.

**Relation to L4217.** L4217 found a 121-cell *Klein bottle* with a glide gluing. Theorem 3 concerns *orientable* tori whose symmetry, not whose gluing, is a glide.

## 5. Discussion

The topological question (which triads give a torus) is settled by Catanzaro. The questions here are about *shape*:
- Theorem 1 makes the classical M₅/M₇ duality the *only* source of coincidence between Tonnetze.
- Theorem 2 reduces their number to a classical count.
- Theorem 3 shows that "a 12-note torus with semitone symmetry" is not the same thing as "a Tonnetz".

That last point fits Gary's original picture of two hexagrams stacked into a torus. The 12 notes can wrap into a torus in more than one way, and one of the ways is a reflection.

## 6. Before submission

- **Literature, Theorem 1:** search regular-map literature (Coxeter–Moser; Brehm–Kühnel §3; Thomassen; Knödler's prime-case work) for "isomorphism ⇔ unit multiplier".
- **Literature, Theorem 3:** search Lutz and Brehm–Kühnel for glide-cyclic tori; check Yust's two-chord-type Tonnetz graphs for the 012/027 torus.
- **Code:** all scripts are in `notes/tonnetz_note_code/` (enumeration, classes, census to 100, glide census to 200, Theorem 2 check).

**References (to complete):**
- Altshuler (1973), *Construction and enumeration of regular maps on the torus*, Discrete Math. 4.
- Brehm & Kühnel, *Equivelar maps on the torus*, European J. Combin. 29 (2008), journal details to confirm; Stuttgart preprint 2006/013.
- Catanzaro, *Generalized Tonnetze*, J. Math. Music 5 (2011) 117–139.
- F. H. Lutz et al., *Equivelar and d-covered triangulations of surfaces II* (arXiv:1001.2779); full author list to be confirmed.
- Nurowski (arXiv:2605.25649, 2026).
- Šuch, *Vertex-transitive maps on a torus*, Acta Math. Univ. Comenianae 80 (2011) 1–30.
- Ádám (1967); Muzychuk, Klin & Pöschel (2001); Dobson & Morris (2002), on circulant isomorphism.
- Cohn (1997), *Neo-Riemannian operations…*, J. Music Theory.
- OEIS A129033, A054318, A006061.

---

## Summary
This is the first draft of the Tonnetz note. It contains:
- **Theorem 1 (proved):** Tonnetze are the same torus exactly when their intervals differ by a unit multiplier, so 12-TET's five triadic tori are three.
- **Theorem 2 (proved):** the count of distinct Tonnetze reduces to Brehm–Kühnel's torus count minus scaled lattices; it equals ⌊(p−1)/6⌋ for primes, which is prior art.
- **Theorem 3 (proved; v0.2):** exactly one non-Tonnetz cyclic torus exists, iff n ≡ 4 (mod 8). The proof is that R-invariance forces 2c ≡ ±1 (mod n/4), so n/4 is odd, and one of the two reflection cases is degenerate. Its semitone symmetry is a glide reflection, and in 12-TET it is the cluster + sus-chord torus.

The code is committed with the note. Prior art is mapped, and novelty is claimed only where no source was found.

## Potential leads for future research
- **[TN1 literature]** The two searches in §6. They decide whether the note is publishable as new.
- **[TN2 outside check]** Have one combinatorialist check the three proofs, especially the lifting step (Altshuler / Negami).
- **[TN3 figure — done]** Figure 1. Optional: mark the glide axis explicitly.
- **[TN4 musical reading]** Ask a music theorist whether the 012/027 torus has been used analytically (e.g. in post-tonal voice-leading spaces).
