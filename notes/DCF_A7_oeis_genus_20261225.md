# DCF [A7] partially closed: the Fibonacci genus dimensions are OEIS **A020876**, with a linear recurrence we did not have
### Gary NOMEREMORTAL Mason · 25 December 2026 · lookup supplied by Gary (OEIS blocks automated search)

**Labels:** **[P]** proved · **[V]** verified · **[L]** cited · **[D]** description only.

---

## The hit [L][V]
The L4173 chiral Fibonacci genus dimensions **2, 5, 15, 50, 175, 625** return **3 results** on OEIS. The exact match is:

> **A020876** — a(n) = ((5+√5)/2)^n + ((5−√5)/2)^n, also written **(√5·φ)^n + (√5/φ)^n** where φ is the golden ratio.
> Data: **2, 5, 15, 50, 175, 625**, 2250, 8125, 29375, 106250, 384375, 1390625, …
> Linear recurrence **a(n) = 5a(n−1) − 5a(n−2)**; g.f. **(2−5x)/(1−5x+5x²)**. Author N. J. A. Sloane; status approved.

**Our indexing: genus-g dimension = A020876(g−1).** Verified against the Verlinde formula for g = 1…8: 2, 5, 15, 50, 175, 625, **2250, 8125** — agreement to machine precision at every genus.

## Why it is the right sequence, not a coincidence [P]
The Fibonacci modular category has quantum dimensions d₁ = 1, d_τ = φ, so its total dimension is

> **D² = 1 + φ² = 3.618033988… = √5·φ exactly.**

That identity is the whole match: **A020876's two bases are √5·φ and √5/φ**, which are exactly D² and its Galois conjugate. The Verlinde genus formula Σ_a (D/d_a)^(2g−2) = (D²)^(g−1)·(1 + φ^(2−2g)) is therefore A020876 term for term. **This is a derivation, not a numerical coincidence.**

## What we gain [P]
**A closed form and a recurrence the project did not have:**

> **dim(g) = 5·dim(g−1) − 5·dim(g−2)**, verified on our own values: 5·5−5·2 = 15, 5·15−5·5 = 50, 5·50−5·15 = 175, 5·175−5·50 = 625.

Also from the entry: **a(2n) = L(2n)·5ⁿ** (Lucas) and **a(2n+1) = F(2n+1)·5^(n+1)** (Fibonacci) — so the even-genus dimensions carry a Lucas number and the odd-genus ones a Fibonacci number, each times a power of 5. That ties the L4173 anyon work directly to the Fibonacci/Lucas thread in `/areas/fibonacci-lucas-statistics.md`.

## One collision to register, not a link [D]
A020876's first comment reads: *"Number of no-leaf edge-subgraphs in Moebius ladder M_n."* **Given L4217 built a Möbius strip and a Klein bottle from the 121-cell lattice, this will look like a connection. It is not one, pending evidence.** The Möbius ladder is a cubic circulant graph; our Möbius band is a triangular-lattice strip. **Two origins, no shared cause found — the collision register entry stands unless someone derives one from the other.**

## Still open in [A7]
Gary supplied the genus search only. **The Tonnetz torus counts `6, 6, 18, 12, 30, 30, 48, 36, 72, 60, 96, 72, 126` (from n = 7) have not been looked up** — `https://oeis.org/search?q=6,6,18,12,30,30,48,36,72,60,96,72,126`. The L4165 closed form is (J₂(n) − c(n)·φ(n))/2, so a hit there would be a cross-check on that formula rather than new content.

## Summary
- **The L4173 genus dimensions are OEIS A020876**, indexed as dim(g) = A020876(g−1), verified to g = 8.
- **The match is derived, not numerical**: A020876's bases √5·φ and √5/φ are exactly D² = 1 + φ² and its conjugate for the Fibonacci category.
- **New to us: dim(g) = 5·dim(g−1) − 5·dim(g−2)**, plus a(2n) = L(2n)·5ⁿ and a(2n+1) = F(2n+1)·5^(n+1), tying the anyon work to the Fibonacci/Lucas thread.
- **One collision registered**: A020876 counts subgraphs of the **Möbius ladder**, which is not our Möbius band. No shared cause.
- **[A7] remains half open**: the Tonnetz f(n) lookup was not supplied.

## Potential leads for future research
- **[A7b]** The Tonnetz f(n) OEIS lookup, URL above.
- **[E57] ANSWERED NEGATIVELY in L4253**: the split is a golden-ratio identity, not topology. The dimensions reduce to φ^k + φ^(−k), which is L(k) for even k and √5·F(k) for odd k. The Ising control has no such structure — its 5-adic valuation never exceeds 2 while the Fibonacci one grows unbounded. **The orientable-double-cover guess is withdrawn.**
- **[E58] ANSWERED in L4253**: the third is **A228343**, ordered trees with bicolored boundary edges. It matches for exactly six terms then diverges — **2251 against our 2250, 8142 against our 8125**. A six-term agreement proved nothing, and this is now a standing caution.
