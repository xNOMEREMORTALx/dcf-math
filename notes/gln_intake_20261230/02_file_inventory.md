# 02 · File Inventory of `constantterm/gln` (all 129,503 paths)

**Compiled for:** Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 30 December 2026

**Method:** I made a metadata-only (no file contents) shallow clone and listed every path in the commit tree (`git ls-tree -r --name-only HEAD`). Commit `9924a353b78b2920c20fdf585ae0e302d6206451`, dated Tue 29 Dec 2026 01:49:26 −0500, message "README" (the tip of `main` as I fetched it; Sutherland's check was against `2e2c0bfdd88e`, an earlier or equal revision of the same project; I did not compare the two).
**Labels:** [VERIFIED] counted by me from the path list · [GLOSS] my one-line reading of a folder from its name.

## Totals
- **129,503 paths**: 129,497 `.lean` files plus 6 non-Lean files (`LICENSE`, `README.md`, `comparator.json`, `lake-manifest.json`, `lakefile.toml`, `lean-toolchain`).
- 1 challenge file (`Challenge.lean`). The count of solution `.lean` files other than `Challenge.lean` is 129,496, matching the "129,496 files" quoted by Sutherland.
- 15 top-level source directories; 171 directories at depth 2, 1,713 at depth 3, 9,516 at depth 4; maximum depth 9, mean 5.21 path components.
- File names are descriptive, not obfuscated. (A Hacker News comment on Sutherland's earlier verification pages says identifiers in those earlier releases were obfuscated; that is not the case for the paths here.)
- Most common file names: `Main.lean` (7,314), `Defs.lean` (2,840), `Statement.lean` (1,471), `Basic.lean` (983), `Part01.lean` (692), `Part02.lean` (554), `Statements.lean` (447), `Part03.lean` (411), `Existence.lean` (401), `Reduction.lean` (360).

## Top-level directories
| Directory | Files | Reading [GLOSS] |
|---|---|---|
| `AnabelianGeometry` | 42,847 | Anabelian geometry: absolute and pro-p Grothendieck conjecture, section conjecture, reciprocity law, Teichmüller forms, covering towers, Grothendieck–Teichmüller, Hilbertian fields. |
| `GaussianModel` | 26,908 | The repository's own 'Gaussian model' framework for automorphic forms: foundations, forms as covers, rank two and Steinberg cases, Ramanujan, finite covers, Maass forms, quaternion forms, Arthur parameters, Langlands group (folder names only; I did not read the contents). |
| `ArtinConjecture` | 24,666 | Artin conjecture: Galois fields, all fields, soluble layers, proofs for all fields. |
| `AutomorphicForms` | 7,839 | Automorphic forms on GL_n over number fields, unramified places, eigenvalue-one-quarter (Maass) material. |
| `Functoriality` | 6,318 | Functoriality: small rank, statements, tensor products, admissible classes, icosahedral, all fields. |
| `AbcConjecture` | 5,183 | A folder named AbcConjecture (number fields, foundations, preliminaries, Serre uniformity). Not among the 29 headline theorems; its role in the Langlands claims is not established by me. |
| `Reciprocity` | 5,016 | Reciprocity: regular weight, Fontaine–Mazur, all weights, local Langlands. |
| `AlgebraicGeometry` | 2,747 | Algebraic geometry: curves and abelian schemes, resolution of singularities, flattening, blow-ups. |
| `AbelianVarieties` | 2,470 | Abelian varieties: p-adic period bound, Mumford–Tate, theta functions, isogeny estimates, uniform bounds, elliptic curves. |
| `Results` | 1,742 | Entry modules for the 29 headline theorems (`Main`, `Definitions`, `Beyond`, `All`), plus `Clauses` (966 files), `AllFields` (770) and `Fronts` (2). |
| `Motives` | 1,235 | Motives: abelian varieties, Weil conjectures, shtukas, weights. |
| `ZilberPink` | 939 | A folder named ZilberPink (Siegel, modular curves, Shimura, Mumford–Tate complexity, Khovanskii, effective versions). Not among the 29 headlines; its role is not established by me. |
| `ForMathlib` | 767 | Supporting library of lemmas intended as additions to Mathlib (number theory, analysis, linear algebra, valuations, elimination, modular forms, Lie, probability, etc.). |
| `PCurvature` | 659 | p-curvature: Grothendieck–Katz, Hull, units, zero estimates, Frobenius, conjugate connections, monodromy, trace formula. |
| `PadicHodgeTheory` | 160 | p-adic Hodge theory: de Rham and period rings. |

## Second level (every subdirectory with its file count) [VERIFIED]

### AnabelianGeometry — 42,847 files, 14 subfolders
`Foundations` (16,885), `AbsoluteGrothendieckConjecture` (11,189), `ProPGrothendieckConjecture` (7,438), `AtEveryPrime` (3,274), `ProPReciprocityLaw` (952), `TeichmullerForms` (739), `GrothendieckTeichmuller` (669), `ReciprocityLaw` (568), `CoveringTowers` (513), `PadicSection` (233), `SectionConjecture` (145), `HilbertianFields` (122), `RiemannExistence` (88), `TameKummerData` (32)

### GaussianModel — 26,908 files, 20 subfolders
`FormsAsCovers` (5,970), `SteinbergRankThree` (3,443), `RankTwo` (3,303), `SteinbergForms` (3,274), `Foundations` (2,161), `AllRanks` (1,204), `Ramanujan` (1,142), `FiniteCovers` (990), `QuaternionForms` (874), `MaassForms` (843), `RationalPoints` (759), `ArthurParameters` (724), `Varieties` (576), `Cohomology` (439), `Arakelov` (363), `AbcAndZeta` (341), `TensorProducts` (284), `LanglandsGroup` (192), `Corollaries` (25), `(files directly inside)` (1)

### ArtinConjecture — 24,666 files, 4 subfolders
`GaloisFields` (11,867), `AllFields` (4,579), `SolubleLayers` (4,150), `AllFieldsProofs` (4,070)

### AutomorphicForms — 7,839 files, 3 subfolders
`GeneralLinear` (7,533), `UnramifiedPlaces` (236), `EigenvalueOneQuarter` (70)

### Functoriality — 6,318 files, 8 subfolders
`SmallRank` (5,389), `Statements` (681), `TensorProducts` (126), `AdmissibleClasses` (64), `Icosahedral` (32), `AllFields` (14), `ClassesOfFields` (7), `Bridges` (5)

### AbcConjecture — 5,183 files, 4 subfolders
`NumberFields` (3,080), `Foundations` (2,039), `Preliminaries` (62), `SerreUniformity` (2)

### Reciprocity — 5,016 files, 4 subfolders
`RegularWeight` (2,210), `FontaineMazur` (2,177), `AllWeights` (512), `LocalLanglands` (117)

### AlgebraicGeometry — 2,747 files, 4 subfolders
`CurvesAndAbelianSchemes` (2,182), `Resolution` (498), `Flattening` (58), `BlowUps` (9)

### AbelianVarieties — 2,470 files, 9 subfolders
`PadicPeriodBound` (1,132), `MumfordTate` (637), `ThetaFunctions` (240), `IsogenyEstimate` (197), `UniformBounds` (128), `EffectiveTheta` (92), `EllipticCurves` (27), `ThetaHeight` (9), `ThetaSpan` (8)

### Results — 1,742 files, 4 subfolders
`Clauses` (966), `AllFields` (770), `(files directly inside)` (4), `Fronts` (2)

### Motives — 1,235 files, 5 subfolders
`AbelianVarieties` (1,187), `WeilConjectures` (37), `Shtukas` (9), `SquareRootCancellation` (1), `Weights` (1)

### ZilberPink — 939 files, 16 subfolders
`Siegel` (378), `SiegelEffective` (149), `ModularCurves` (128), `Modular` (63), `MumfordTateComplexity` (51), `ModularCurvesEffective` (38), `ModularEffective` (36), `Shimura` (35), `Khovanskii` (15), `ShimuraEffective` (14), `UniversalFamily` (14), `ModularTori` (5), `Tori` (5), `EllipticPowers` (4), `AbelianType` (2), `UniversalFamilyEffective` (2)

### ForMathlib — 767 files, 53 subfolders
`NumberTheory` (194), `Analysis` (47), `LinearAlgebra` (47), `NumberField` (37), `Valuation` (33), `Elimination` (31), `Modular` (26), `Algebra` (24), `Polynomial` (24), `Lie` (22), `CommutativeAlgebra` (20), `Complex` (20), `LFunction` (17), `Field` (16), `Combinatorics` (15), `ValuedLattice` (14), `Probability` (13), `Circuit` (12), `WittJet` (12), `(files directly inside)` (11), `CatZeroCone` (10), `Compatibility02` (9), `GroupTheory` (9), `Height` (8), `Compatibility` (7), `Operators` (7), `Calculus` (6), `Curve` (6), `RepresentationTheory` (6), `AsymptoticSpectrum` (5), `Group` (5), `PowerSeries` (5), `Topology` (5), `Derivation` (4), `Entropy` (4), `Growth` (4), `LaurentSeries` (4), `Computability` (3), `GeometryOfNumbers` (3), `AlgebraicTopology` (2), `Arithmetic` (2), `Birational` (2), `Convex` (2), `Elliptic` (2), `Padic` (2), `Representation` (2), `WittVector` (2), `AlgebraicGeometry` (1), `ClassField` (1), `FieldTheory` (1), `Hermitian` (1), `Lattices` (1), `Projective` (1)

### PCurvature — 659 files, 25 subfolders
`Hull` (144), `GrothendieckKatz` (69), `Units` (69), `ZeroEstimate` (67), `Frobenius` (63), `ConjugateConnections` (46), `Monodromy` (38), `TraceFormula` (33), `AbelianIntegrals` (15), `KatzTheorems` (15), `Basic` (14), `VectorBundles` (14), `GaussianExtension` (10), `UniversalBoxes` (10), `StepanovMethod` (9), `ReductionToIrreducible` (7), `DifferentialEquations` (6), `TameSystems` (6), `Germs` (5), `(files directly inside)` (4), `Cusps` (4), `EquivalentForms` (4), `RiemannHilbert` (4), `CircleEstimates` (2), `Statement` (1)

### PadicHodgeTheory — 160 files, 2 subfolders
`DeRham` (108), `PeriodRings` (52)

## Notes
- The path list contains `AbcConjecture` and `ZilberPink` folders. The README and the 29 headline theorems do not mention them. A separate Sutherland verification page exists for an "abc-lean" release by Sernau (287 theorems, 558,981 lines), so ABC-type material has also been released on its own; whether `gln` reuses it, and what the `ZilberPink` folder is for, I did not check.
- `lakefile.toml` declares 53 `lean_lib` targets (see 01_repository_facts_and_build.md); `Top` … `Top8` are the default targets.
- Directory sizes (bytes) are not known to me: I did not fetch file contents. Sutherland's page lists 99.7 GB for the solution export; that is the kernel-export size, not the on-disk source size.
