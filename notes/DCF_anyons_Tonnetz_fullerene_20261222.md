# Anyon braiding, the Tonnetz and the fullerene: where braiding can live, and where it cannot
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 22 December 2026
**Status: DEVELOPMENT, NOT GRADED.** No pre-registration; nothing here enters the 720 / 1,001 record.

**Labels:** **[P]** proved · **[V]** verified by computation this session · **[L]** from a source I looked up (named) · **[G]** general knowledge, not checked · **[D]** description only.

**Scripts and raw outputs:** `notes/dev_anyon_20261222/` (`anyon_tonnetz.py`, `fib_braid.py`, `fib_modular.py`, `sl2_count.py`, `dev_orbits.py` and their `_output.txt`).

---

## 1. The one-line answer
**Braiding needs a surface, and the two objects give opposite kinds of surface.**
- **The Tonnetz is a flat torus** (genus 1, no curvature, no defects). Topology lives in its two independent loops, which is exactly what anyon models use: a lattice model on it has a ground-state degeneracy that nothing local can change.
- **A fullerene is a sphere** (genus 0) whose curvature is concentrated in **twelve pentagons**. There is no topological ground-state degeneracy, but each pentagon is a defect that carries a **non-abelian holonomy** in the electron's valley index.

So "braiding" shows up on both sides, for different reasons: **global topology** on the Tonnetz, **local defects** on the fullerene. Neither gives anyons in C60.

## 2. The Tonnetz side, computed
**Toric code on the Tonnetz triangulation [V].** I built the Kitaev stabiliser code on the Tonnetz complex (qubits on edges, star and plaquette operators) and computed the ground-state degeneracy exactly over GF(2) as 2^(|E| − rank A − rank B):

| Tonnetz (n; a, b) | V | E | F | χ | GSD |
|---|---|---|---|---|---|
| 12-TET (12; 3, 4) | 12 | 36 | 24 | 0 | **4** |
| (12; 1, 2) | 12 | 36 | 24 | 0 | **4** |
| 19-TET (19; 3, 4) | 19 | 57 | 38 | 0 | **4** |
| 31-TET (31; 5, 9) | 31 | 93 | 62 | 0 | **4** |
| 53-TET (53; 17, 14) | 53 | 159 | 106 | 0 | **4** |
| smallest torus (7; 1, 2) | 7 | 21 | 14 | 0 | **4** |
| degenerate (12; 4, 4) | 12 | 12 | 4 | 4 | 1 |
| degenerate (12; 3, 3) | 12 | 18 | 12 | 6 | 1 |

**GSD = 4 = 2^(2g) with g = 1 on every torus pair**, the standard ℤ₂ toric-code answer, and 1 on the degenerate cases. **The 12-note Tonnetz is a 12-site toric code.** For a Fibonacci (golden) string-net on the same complex the torus degeneracy would be 2, one state per anyon type **[G]**.

**The real structural link: both carry an SL(2, ℤ) action [P][V].**
- **In anyon theory,** the mapping class group of the torus is SL(2, ℤ), and it acts on the ground-state space through the modular matrices S and T **[G]**.
- **On the Tonnetz,** the same group acts on the generator pair: (a, b) ↦ (a, b)·M. I verified that the **order-3 element**, (a, b) ↦ (b, −(a+b)), and the swap (a, b) ↦ (b, a) both leave the six edge-directions {±a, ±b, ±(a+b)} fixed, so they map a Tonnetz torus to itself: **0 exceptions for n ≤ 40 [V]**.

**That action settles an open count, lead [T2-chords] [P][V].** The order-3 element acts **freely** on ordered torus pairs (no fixed points for n = 7…60 [V]), so pairs come in orbits of three. Hence, with t(n) the number of torus **chord types** (unordered gap triples, Catanzaro's object):

> **f(n) = 3·t(n)**, so **t(n) = (J₂(n) − c(n)·φ(n)) / 6**, with c = 6, 12, 9 for n odd, n ≡ 2 (mod 4), 4 | n.

- **Checked** on n = 7…60 (54 of 54) **[V]**, and every f(n) in the L4165 blind range 126…400 is divisible by 3 **[V]**.
- **Values:** 10 torus chord types in 12-TET, 42 in 19-TET, 130 in 31-TET, 416 in 53-TET.
- So the 3 in f = 3t **is** the order-3 element of SL(2, ℤ) — the same group that acts on an anyon theory's torus states. That is a shared group acting on two different objects, not a physical link.

**Fibonacci anyon data, re-verified exactly [V]** (`fib_braid.py`, `fib_modular.py`):
- S is unitary, S² = charge conjugation, quantum dimensions (1, φ), total dimension √(2√5 + 10)/2 = 1.902113;
- Verlinde gives τ × τ = 1 + τ;
- the golden F-matrix is self-inverse, σ₁ and σ₂ satisfy Yang–Baxter to 2 × 10⁻¹⁶;
- **the monodromy (σ₂²)₁₁ = (√5 − 3)/2 = −1/φ² = −0.381966**, against the measured −0.39 ± 0.04 and d_τ = 1.60 (Xu et al., *Nature Physics* 2024) **[L]**.

This confirms the project's earlier L1056 result unchanged, and the earlier boundary stands: **a reciprocal period cannot braid** — its only symmetry is the cyclic shift, an abelian ℤ/L, while braiding needs the non-abelian braid group (L1058) **[P]**.

## 3. The fullerene side, computed
**C60 is a sphere, so there is no topological degeneracy [V].** Built from the truncated icosahedron: V = 60, E = 90, all degrees 3, so F = 32 (12 pentagons + 20 hexagons) and χ = 2. A toric code on a sphere has **GSD = 1**: nothing to braid.

**But every fullerene has exactly 12 pentagons [P]**, and each is a **π/3 disclination**. The angle deficits sum to 12 × π/3 = 4π = 2 × 2π, which is Gauss–Bonnet for a sphere **[V]**.

**Those pentagons do carry non-abelian structure [L].** In graphene and fullerenes, circling an odd-membered ring exchanges the two Fermi points K and K′, and the long-range effect is modelled by a **non-abelian gauge field acting on the valley and sublattice indices** (González, Guinea and Vozmediano 1992/93; Lammert and Crespi; reviewed in Castro Neto et al., *Rev. Mod. Phys.* 2009, and in "Gauge fields in graphene", arXiv:1003.5179; for C60 specifically, arXiv:2103.14416) **[L]**. Two pentagon holonomies, written as a π/6 spinor phase times a valley exchange along different directions, **do not commute [V]** — which is what "non-abelian" means here.

**Why this is still not anyons [G].** The valley holonomy is a single-particle band-structure effect in a fixed lattice. Anyons are excitations of a topologically ordered many-body state, with a degenerate ground space and statistics under exchange. The fullerene has neither. The honest statement is: **a fullerene's pentagons are non-abelian defects of a gauge connection, not anyons.**

## 4. The two "12"s do not connect [D]
- **12 notes** = |ℤ/12|, a tuning convention.
- **12 pentagons** = forced by Euler's formula for any trivalent fullerene.

Both are small integers from unrelated arguments, as the 21 December note already recorded for the 24s. No map exists between them, so neither may be cited as a link.

## 5. What would make this physical, and why it is not pursued
A genuine anyon statement needs a **medium**: a many-body Hamiltonian with a gap, on a surface of genus ≥ 1. The Tonnetz torus is a periodic 12-site lattice (the plane modulo an index-12 sublattice, as computed on 21 December), so it is a legitimate **supercell with periodic boundary conditions** — but that is a standard torus, nothing to do with music. 12-TET is a human tuning convention, so **lead T5 stays closed**: no route runs from the Tonnetz to physical constants, spectroscopy or biology.

## Summary
- **The Tonnetz torus is exactly the setting anyons need**, and the ℤ₂ toric code on it has ground-state degeneracy 4 on every torus pair tested, 1 on the degenerate ones (verified over GF(2)).
- **The real shared structure is SL(2, ℤ)**: the torus mapping class group that acts on anyon states through S and T also acts on Tonnetz generator pairs. Its order-3 element acts freely, which **proves f(n) = 3·t(n)** and gives the chord-type count t(n) = (J₂(n) − c·φ(n))/6 — 10 types in 12-TET, 416 in 53-TET. That closes lead [T2-chords].
- **Fibonacci anyon data re-verified exactly:** monodromy −1/φ² = −0.381966 against the measured −0.39 ± 0.04.
- **A fullerene is a sphere:** no topological degeneracy (GSD 1), but its 12 pentagons are π/3 disclinations whose valley holonomies genuinely fail to commute. They are non-abelian **defects**, not anyons.
- **The two 12s are a collision**, and T5 stays closed.

## Potential leads for future research
- **[A1 chord-type OEIS]** t(n) for n = 7, 8, … is 2, 2, 6, 4, 10, 10, 16, 12, 24, 20, 32, 24, 42 — check it in OEIS by hand alongside f(n) (the site blocks automated search). Two candidate entries, one closed form.
- **[A2 string-net on the Tonnetz]** Build the golden (Fibonacci) string-net on a small Tonnetz torus (n = 7 or 12) and verify GSD = 2 and the S, T action numerically. Pure linear algebra; about half a day.
- **[A3 Altshuler orbits]** Count Tonnetz tori **up to isomorphism** (unit scaling plus the SL(2, ℤ) symmetries): 1, 1, 1, 1, 1, 3, 2, 2, 4, 3, 2, 4, 3 for n = 7…19 **[V]**. Compare with Altshuler's 1973 enumeration of {3, 6} torus maps before claiming anything.
- **[A4 pentagon holonomy, exact]** Write the C60 valley holonomy group explicitly for all 12 pentagons and identify it; check whether the product around the sphere is the identity, as it must be.
- **[A5 do not pursue]** Any claim that C60 hosts anyons, or that 12 notes and 12 pentagons are related.

## Sources
- Xu, S. et al. (2024). Non-Abelian braiding of Fibonacci anyons with a superconducting processor. *Nature Physics* 20, 1469–1475.
- Castro Neto, A. H. et al. (2009). The electronic properties of graphene. *Rev. Mod. Phys.* 81, 109 (arXiv:0709.1163): a trajectory around a pentagon exchanges the K and K′ wavefunctions, described by a gauge field acting on valley and sublattice indices, technically non-abelian.
- Vozmediano, M. A. H., Katsnelson, M. I. and Guinea, F. (2010). Gauge fields in graphene. *Phys. Rep.* (arXiv:1003.5179).
- Cortijo, A. and Vozmediano, M. A. H. (2007). Effects of topological defects and local curvature on the electronic properties of planar graphene (arXiv:cond-mat/0612374).
- Quantum holonomy based in a Kaluza–Klein description for defects in C60 fullerenes (arXiv:2103.14416).
- Catanzaro, M. J. (2011). Generalized Tonnetze. *J. Math. Music* 5, 117–139 (arXiv:1612.03519).
- Altshuler, A. (1973). Construction and enumeration of regular maps on the torus. *Discrete Math.* 4(3), 201–217.
