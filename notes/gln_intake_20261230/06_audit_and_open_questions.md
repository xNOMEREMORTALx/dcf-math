# 06 · Audit and Review Digest (issues, atlas, independent checks)

**Compiled for:** Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 30 December 2026

**Labels:** [SOURCED] from the public page named · [VERIFIED] I recomputed it. I read each issue page through a summarising fetch tool; I did not read the full comment threads, and exact quotations are not claimed.

## A. What has been checked, and what has not
| layer | status |
|---|---|
| Lean kernel accepts the proofs; only three standard axioms | 5 of 8 independent runs passed (Sutherland), none rejected; comparator unfinished [SOURCED] |
| `Challenge.lean` has no hidden axioms or placeholders other than the 516 comparator `sorry`s | confirmed by my grep: 0 `axiom`, 0 `native_decide`, 516 `sorry` [VERIFIED]; issue #235 reports the same 516 (429 theorems + 87 Prop-valued class instances) and no `opaque`, `unsafe`, `partial`, `implemented_by`, `extern` [SOURCED] |
| The statements mean what their names say | **open**; under review (items B–E) |

## B. Issue #179 — independent statement-fidelity and kernel-graph audit (author: LostInIntrospection) [SOURCED]
- Scope: checks `Challenge.lean` definitions against classical counterparts for vacuous premises, hidden restrictions, circularity; also inspects the dependency graph of the export. Challenge.lean SHA-256 matches the pinned manifest.
- Verdicts on 15 names in 12 rows: **13** rated `faithful_to_classical` (the Riemann hypothesis results, `grandRiemann`, automorphic and Sato–Tate results, local Langlands results `words`/`LLC`, `automorphic_to_galois`, `galois_to_automorphic`, `functoriality_all_representations`, both Ramanujan results, both Selberg/eigenvalue-1/4 results, both base-change/Artin results); **1** `faithful_to_stated_abstraction` (`points_are_zeros_definition`, quantifies over abstract fields and a Hilbert space); **1** `non_standard_requires_expert_review` (`shtukas_definition`, uses a custom `GaussianFoundations` axiomatisation instead of classical Drinfeld shtukas).
- No vacuity or circularity found in the audited statements; **14 of the 29 headlines remain unaudited**. The standard-RH clause links directly to Mathlib's `_root_.RiemannHypothesis`, not the local `def RiemannHypothesis` (line 23778).
- Reported by the author: `Results.words` (L37621) asserts `LocalCorrespondence.LLC` unconditionally and `LLC` (L8289) asserts `∃ a ε r, IsLocalLanglandsData a ε r`.

## C. Issue #155 — statement-level notes on `Challenge.lean` [SOURCED]
1. **Measure constant at line 947** (`PsiJ` uses `selfDualVolume₂ ψ ^ (j*m)`, Haar measure normalised with the unit polydisc of volume 1): by the author's hand computation it is the ψ-self-dual measure; a Lean check shows rescaling by `a` multiplies the epsilon factor by `a^((n−m−1−2j)·m)`, so at most one scale gives a j-independent ε (the Jacquet–Piatetski-Shapiro–Shalika theorem (2.7)(iii)(2), p. 391, asserts one ε for every j). The Haar volume of ϖᵏ·𝒪 in `adicCompletion` is not formalised. For #137 the author says the concern does not affect the range where `PsiJ` is used.
2. **`IsRecs` versus `LocalCorrespondence.LLC`:** the file never connects them; `IsRecs` is a specification with no uniqueness claim, `LLC` asserts existence and uniqueness; read against Wedhorn's survey they match, but **22 of the 29 headlines rest on `IsRecs`**; the author suggests adding an explicit equivalence or uniqueness statement.
3. **No bridge to Mathlib's `RiemannHypothesis`:** `riemannZeta` does not occur literally in `Challenge.lean`; the author sketches a bridge statement (proof not attempted; the missing step is the Euler factor of the trivial character at each prime through `rec'`). No owner replies were visible.
(Issue #186 later notes that Results.riemann_hypothesis_standard_and_pairs already carries Mathlib's `_root_.RiemannHypothesis` as a separate parallel conjunct at `Challenge.lean:37637`, reported as proved at `Results/Main.lean:137`. I confirmed that the statement on line 37637 ends with the conjunct `_root_.RiemannHypothesis`; line 137 of `Results/Main.lean` does fall inside the proof term of that theorem, but I did not trace which sub-term proves that conjunct.)

## D. Issue #235 — five line-level questions (author: Anuja-Khatri) [SOURCED]
1. `hasse_weil_smooth_proper` names the smooth proper case, but its automorphy clause (`Field.HasseWeilSerre`, line 24290) uses `IsVariety` (line 9620), which needs a closed immersion into projective space; smooth proper non-projective varieties exist from dimension three. A commenter (itzikgolo, 30 Dec, AI-assisted) says there are routes (`Complete.Result → Complete.GoodReduction`) that need only `IsSmoothProper`, but says it is unclear whether every extra clause carries over.
2. `IsLocalLanglandsData` guards 15 clauses across 12 headlines; existence is asserted only in `LocalCorrespondence.LLC` (line 8289), reached only through `words`.
3. 52 definitions in the statement layer use `Classical.epsilon` (arbitrary value when no witness exists).
4. `SymplecticTransfer.glMeas` (line 78) is a global high-priority instance setting `borel` as the measurable structure on every `GL ι A`.
5. `Cover.Compl` (line 29052) picks an arbitrary element of `Nonempty (Completes v)`.
- Reading notes: 397 bare names resolve to repository definitions that hide Mathlib names with the same spelling (30 distinct names including `Rep`, `Class`, `Flow`, `IsIrreducible`, `IsBaseChange`, `IsAlgebraic`); 916 `attribute [-instance]` lines erase 42 instances; the notations `𝕂` and `𝕎` (lines 18091, 18093) use `hygiene false`.
- What held up: no definition trivially true or constant in its parameters; none of the 733 structures/classes is empty; all 516 `sorry`s are comparator stubs; no `axiom`, `native_decide` etc.; 115 `autoImplicit` sections have no misspelled names that become free variables; every README claim and alphaXiv entry maps one-to-one onto the 29 declarations; the Riemann clause uses Mathlib's `_root_.RiemannHypothesis`; five headlines restate others.
- My own checks agree with: 516 `sorry`; 733 structures+classes (689 + 44 by my parser); five restated headlines (names in `03`).

## E. Issue #231 and others [SOURCED]
- #231 asks "which of the claims are currently proved and machine-checked, and which are aspirational?" (status question, no resolution seen).
- #206 (by the atlas author) provides the architecture overview (see F).

## F. Atlas of the repository (`KokunoYumeto/gln-atlas`; AI-made, work in progress) [SOURCED]
- 129,497 Lean files indexed (129,496 solution + `Challenge.lean`), 1,563,715 declarations, 700 topics, six subject maps, 29 target theorems; licence CC0 (atlas text), upstream Apache-2.0.
- Architecture as described in issue #206: **automorphic core** (`Functoriality`, `Reciprocity`, `ArtinConjecture`, `GaussianModel`, `AutomorphicForms` in a loop that closes reciprocity in both directions); **p-adic and motivic trunk** (`PadicHodgeTheory`, `Reciprocity.FontaineMazur`, resolution of singularities in `AlgebraicGeometry`); **standalone blocks** `AnabelianGeometry` (42,847 files) and `PCurvature` (659 files, five steps in the p-curvature proof); 22 of the 29 headlines branch off the two trunks; 24 theorems in `Results.Main`, 3 in `Results.Definitions` (these only show three frameworks have examples), 2 in `Results.Beyond` (rest on `GaussianModel` alone; the atlas reads them as Arthur's Ramanujan conjecture and Shahidi's tempered conjecture for split groups).
- Atlas caveats: AI-written; Lean names sometimes suggest more than the definitions deliver; imports show where an argument might be located, not that every imported result is needed. Result 18 (section conjecture): 57 proof references serve its 55 clauses (the Sutherland table counts 62 conjuncts).

## G. Independent checks by others [SOURCED]
`moralomonte/rhexas-gln` reports independent `con-ron --compare` and `con-leche --compare` runs for **2 of the 29 headlines** (e.g. `Results.p_curvature_theorem`: PASS, 29,033 declarations accepted, five kernels) using a streaming slicer on a 32 GB PC, plus Lean "bridge" theorems about non-vacuity (e.g. `bridge_nonvacuous_grand_riemann_over_Q`). I did not inspect the code.

## H. Open questions for readers
1. Do the definitions behind the 14 unaudited headlines capture the classical statements?
2. Is the projective restriction in `hasse_weil_smooth_proper` intended (issue #235 Q1)?
3. Does the comparator complete, and does `con-ron` get a verdict on the full export?
4. Is a bridge theorem from the repository's `GrandRiemann` to Mathlib's `RiemannHypothesis` needed beyond the parallel conjunct already present?
5. Authorship and the role of AI in producing 18 million lines; unconfirmed.
