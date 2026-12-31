# 05 · Inventory of `Challenge.lean`: Declarations, Namespaces, Structures

**Compiled for:** Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 30 December 2026

**Source:** `Challenge.lean`, 37,779 lines, 1,927,468 bytes, SHA-256 `7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d` (verified equal to Sutherland's published hash).
**Method:** a text parser (not Lean) tracks `namespace`/`section`/`end` and recognises declaration keywords at the start of lines. It is approximate (macros, notation, declarations inside `structure` bodies and multi-line headers can be missed or mis-assigned). [VERIFIED as a count of what the parser found]

## Declaration kinds found by my parser
| kind | count |
|---|---|
| def | 3,367 |
| structure | 689 |
| theorem | 438 |
| abbrev | 377 |
| instance | 292 |
| class | 44 |
| lemma | 10 |
| inductive | 6 |
| **total** | **5,223** |

**Cross-checks with other counts**
- 689 `structure` + 44 `class` = **733**, equal to the "733 structures and classes" reported in audit issue #235.
- `sorry` occurrences: **516** (grep), equal to the 516 in issue #235 (429 theorems and 87 instances of Prop-valued classes, all comparator stubs).
- Axioms (`axiom` declarations) 0, `native_decide` 0 (grep).
- The comparator lists 3,858 theorem names = 29 headline + 3,829 auxiliary; Sutherland states 3,337 of the auxiliary ones are proofs Lean generates inside definitions (named `…_proof_N`). My parser finds 438 `theorem` + 10 `lemma` declarations in text; this is lower than 29 + (3,829 − 3,337) = 521 because some theorem statements are produced inside structures/instances or by syntax my regex does not catch.
- My earlier intake report (20261230) gave rougher line-count numbers (336 theorem lines, 3,351 `def`, 730 structure/class); this file supersedes them.

## Root namespaces (72 found), by number of declarations
| namespace root | declarations | breakdown |
|---|---|---|
| `MainClauses` | 1,470 | def 1130, structure 239, abbrev 81, instance 16, theorem 4 |
| `GaussianFoundations` | 919 | def 359, theorem 236, structure 149, instance 102, abbrev 36, class 36, inductive 1 |
| `GeneralLinearForms` | 484 | def 344, structure 79, abbrev 46, instance 7, class 3, theorem 3, inductive 2 |
| `SectionsAndComplements` | 364 | def 270, structure 67, abbrev 22, instance 5 |
| `PadicHodge` | 231 | def 124, theorem 42, instance 39, abbrev 22, structure 4 |
| `ShtukaTheory` | 210 | def 122, structure 39, abbrev 18, instance 15, theorem 12, class 3, inductive 1 |
| `AutomorphicRepresentationsGL` | 169 | def 134, theorem 15, abbrev 10, instance 6, structure 4 |
| `WeilDeligneTheory` | 124 | def 92, abbrev 13, structure 11, theorem 3, instance 3, lemma 2 |
| `EtaleCohomologyTheory` | 121 | def 68, instance 25, abbrev 13, lemma 7, theorem 6, structure 2 |
| `PeriodRingTheory` | 120 | theorem 45, def 42, instance 19, abbrev 10, class 2, structure 2 |
| `LocalCorrespondence` | 78 | def 54, abbrev 10, structure 8, instance 6 |
| `FontaineMazurTheory` | 76 | def 51, instance 11, theorem 6, abbrev 5, structure 3 |
| `LocalLanglandsTheory` | 62 | def 45, abbrev 9, structure 8 |
| `ReciprocityAllWeights` | 55 | def 47, structure 5, abbrev 2, theorem 1 |
| `AutomorphicRepresentation` | 53 | def 44, abbrev 5, structure 4 |
| `RamanujanSelberg` | 47 | def 33, abbrev 7, instance 3, structure 3, theorem 1 |
| `ArthurParameters` | 45 | def 34, structure 4, theorem 3, abbrev 2, instance 2 |
| `SymplecticTransfer` | 43 | def 35, instance 4, structure 2, abbrev 1, theorem 1 |
| `SymmetricPowerDeduction` | 41 | def 24, abbrev 8, structure 5, instance 4 |
| `GrothendieckKatz` | 37 | def 30, structure 4, instance 2, inductive 1 |
| `Maass` | 35 | def 15, theorem 10, structure 5, abbrev 3, instance 2 |
| `ModelCorollaries` | 35 | def 22, structure 9, abbrev 4 |
| `FiniteCoverTheory` | 30 | def 21, structure 5, theorem 2, inductive 1, abbrev 1 |
| `UnitarySimilitudeShimura` | 29 | def 17, abbrev 7, structure 4, instance 1 |
| `Results` | 29 | theorem 29 |
| `CompletedLFunctionResults` | 25 | def 24, structure 1 |
| `AutomorphicTensorProduct` | 23 | def 15, abbrev 8 |
| `AbelianMotives` | 22 | def 16, structure 5, instance 1 |
| `BaseChangeAndInduction` | 20 | def 11, theorem 5, abbrev 3, instance 1 |
| `LocalHarmonicAnalysis` | 15 | def 10, abbrev 4, theorem 1 |
| `WeilDeligneDictionary` | 15 | def 13, abbrev 2 |
| `QuaternionForms` | 15 | def 8, instance 4, theorem 2, abbrev 1 |
| `AutomorphyLiftingStatement` | 11 | def 6, abbrev 5 |
| `Weights` | 11 | def 8, abbrev 2, structure 1 |
| `CharactersWithLocalConditions` | 10 | def 5, abbrev 4, lemma 1 |
| `WittGaussValuation` | 10 | theorem 6, def 3, abbrev 1 |
| `(root)` | 10 | def 9, instance 1 |
| `RamanujanBound` | 10 | def 7, structure 2, abbrev 1 |
| `ArchimedeanLanglandsParameter` | 10 | def 9, theorem 1 |
| `ArchimedeanWeilGroup` | 9 | def 7, abbrev 2 |
| `LanglandsGroupTheory` | 9 | def 4, structure 4, abbrev 1 |
| `AutomorphicComparison` | 8 | def 6, structure 1, abbrev 1 |
| `AutomorphicRepComparison` | 7 | def 6, abbrev 1 |
| `Cover` | 7 | theorem 2, def 2, instance 2, structure 1 |
| `TotallyRealModularity` | 6 | def 4, abbrev 1, instance 1 |
| `PCurvatureTheory` | 6 | def 6 |
| `TotallyRealAndCMFunctoriality` | 5 | def 4, structure 1 |
| `IsDedekindDomain` | 5 | instance 5 |
| `SlidingFunctions` | 5 | structure 4, def 1 |
| `ArtinSatoTate` | 4 | def 3, structure 1 |
| `RankTwoForms` | 4 | def 3, structure 1 |
| `WeightedShifting` | 3 | def 3 |
| `Quarter` | 3 | def 2, structure 1 |
| `AdelicSymplecticBasics` | 2 | abbrev 2 |
| `RankinSelbergTheory` | 2 | def 2 |
| `AlgebraicGeometry` | 2 | def 2 |
| `AdmissibleField` | 2 | def 2 |
| `TransferCuspidality` | 2 | abbrev 1, def 1 |
| `AutomorphicCohomology` | 2 | instance 2 |
| `ArtinAllFields` | 2 | instance 2 |
| `FormsAsCovers` | 2 | def 2 |
| `Av` | 2 | theorem 2 |
| `LocalFactorsTheory` | 1 | def 1 |
| `GaloisComparison` | 1 | def 1 |
| `LocalCoefficients` | 1 | abbrev 1 |
| `CyclicBaseChange` | 1 | def 1 |
| `GlobalDeRham` | 1 | def 1 |
| `LanglandsQuotient` | 1 | def 1 |
| `FormsOfAllRanks` | 1 | structure 1 |
| `Automorphic` | 1 | def 1 |
| `GaussianVarieties` | 1 | instance 1 |
| `Motives` | 1 | abbrev 1 |

## What the biggest namespaces are, from their names [GLOSS]
- `MainClauses` (1,470): the statement layer for the headline clauses (arithmetic geometry, anabelian reciprocity, integral representations, abelian cusp forms). Home of `Model.GrandRiemann`, `Model.Ramanujan`, `Model.Transfers`, `Field.SatoTate`, `Proper.WeightMonodromy`, `Selberg.RiemannHypothesis`.
- `GaussianFoundations` (919): the repository's own foundations ('points are zeros', crossings, integers/lattices), including many `Smith`/`Places` objects.
- `GeneralLinearForms` (484): GL_n forms, Langlands groups, Satake systems, `MainStatements₂` (including `Isobaric`, `Ramanujan`, `Transfers` structures).
- `SectionsAndComplements` (364): section conjecture plus the 'Close' complements (non-unitary pairs, Gu/Gb/Gr/Gq/Gs result structures, Weil forms, functorial lifts).
- `PadicHodge`, `PeriodRingTheory`, `FontaineMazurTheory`, `WeilDeligneTheory`, `EtaleCohomologyTheory`, `ShtukaTheory`: arithmetic side (p-adic Hodge, period rings, Weil–Deligne, étale cohomology, shtukas).
- `AutomorphicRepresentationsGL`, `AutomorphicRepresentation`, `RamanujanSelberg`, `Maass`, `Quarter`, `QuaternionForms`, `ArthurParameters`, `SymplecticTransfer`, `SymmetricPowerDeduction`: automorphic side.
- `LocalCorrespondence`, `LocalLanglandsTheory`, `ReciprocityAllWeights`, `CompletedLFunctionResults`: local Langlands data, epsilon factors, completed L-functions.
- `GrothendieckKatz`, `PCurvatureTheory`: the p-curvature statement.
- `Results` (29): the headline theorems only.

## All `structure` and `class` declarations, by namespace [VERIFIED as parsed]

**AbelianMotives** (1): `Base`

**AbelianMotives.ClassicalResults₂.WeightOneSystems** (3): `EulerFactorsAt`, `LocalGlobalCompatibilityAt`, `Exist`

**AbelianMotives.Flags** (1): `Val`

**ArthurParameters** (4): `Cartan`, `Chevalley`, `Datum`, `Split`

**ArtinSatoTate** (1): `FrobAt`

**AutomorphicComparison** (1): `Rp`

**AutomorphicRepresentation** (4): `SmFin`, `IsAut`, `Rep`, `Fam`

**AutomorphicRepresentationsGL** (3): `Hecke`, `IsRec`, `CycExt`

**AutomorphicRepresentationsGL.Ld** (1): `IsNormPreservingLocalIso`

**CompletedLFunctionResults** (1): `Aux`

**Cover** (1): `Completes`

**EtaleCohomologyTheory** (2): `GPt`, `RestrictScalarsIdentification`

**FiniteCoverTheory** (2): `Completion`, `Completes`

**FiniteCoverTheory.Statement** (3): `HasExponents`, `IsMaassForm`, `IsMaassEigenform`

**FontaineMazurTheory.Automorphy.CMFields** (2): `IsFontaineWith`, `IsAlgebraicAtInfinity`

**FontaineMazurTheory.SatoTate** (1): `Law`

**FormsOfAllRanks.Statement** (1): `Eigenform`

**GaussianFoundations** (68): `Mat`, `Lin`, `Lin.Sub`, `RankLattice`, `Ranked`, `Complete`, `Class`, `Lax`, `Hom`, `Spec`, `Emb`, `Sited`, `Tensor`, `Divisors`, `Degrees`, `IsPacking`, `Invariant`, `World`, `Flow`, `Primes`, `PrimeDivisors`, `Code`, `Sheaves`, `Places`, `PHom`, `PartialRankEmbedding`, `Ext`, `Integers.Large`, `WeakExt`, `Flag.IsLaw`, `Flag`, `Class.IsCopyClosedClass`, `Class.Ample`, `PPoint`, `HarderNarasimhanLattice`, `Constants`, `Sections`, `Lin.Map`, `IsGeneric`, `Curve`, `Sheaf.TendsTo`, `Constants.RegularLaws`, `Sections.VanLaws`, `RegularDivisors`, `MovingDivisors`, `PurePlaces`, `IsProfile`, `Agreement`, `Graphs.Units`, `Graphs.Data`, `Graphs.Normalised`, `Graphs.Core`, `Graphs`, `GraphBoxes`, `Fibres`, `Flow.HasLength`, `Curve.Arithmetic`, `Super`, `Probe`, `LargeMatrices`, `IsGate`, `Charges`, `ChargedBitModelsWithSwapsExist`, `FirstWorld`, `FirstChargedBitModelsExist`, `IsMor`, `Crossings.Steady`, `Flag.Simple`

**GaussianFoundations.Boxes** (2): `IsForm`, `IsEven`

**GaussianFoundations.Curve** (7): `Point`, `IsSubfield`, `Divisors`, `Point.Normal`, `Point.Fine`, `IsLimit`, `IsLocal`

**GaussianFoundations.Curve.Div** (1): `Good`

**GaussianFoundations.Flag** (9): `IsJoint`, `Map`, `Score`, `Integrates`, `Map.Scales`, `Map.IsSpec`, `Map.IsEmb`, `IsYoung`, `Sq`

**GaussianFoundations.Galois** (4): `SitedFieldEmbedding`, `SubField`, `PartialFieldEmb`, `GalExt`

**GaussianFoundations.HarderNarasimhanLattice** (1): `Pair`

**GaussianFoundations.Integers** (6): `Acts`, `Theta`, `Above`, `Cover`, `PrimeNumbers`, `Realisation`

**GaussianFoundations.Motives** (24): `GateOn`, `Reads`, `Charts`, `SitedCharts`, `HasReadings`, `IsPureAt`, `System`, `Curve`, `FullCurve`, `IsCode`, `Recurrent`, `Frobenii`, `Onto`, `Tower`, `HasOrder`, `IsLayer`, `Local.Model`, `Locals`, `LiesOver`, `Frobenii.EnoughCurves`, `AllCurves`, `Appendix`, `IsPart`, `IsMarks`

**GaussianFoundations.Motives.Conductors** (1): `Matches`

**GaussianFoundations.Motives.Curve** (6): `OfField`, `Covers`, `BelongsTo`, `SharpAt`, `Sharp`, `IsFiniteEnergyCutoff`

**GaussianFoundations.Places** (3): `Orders`, `Smith`, `Fibre`

**GaussianFoundations.Points** (11): `Ground`, `Scalars`, `IsBundle`, `Point`, `Presentation`, `HardFlag`, `H1`, `RationalPointsTheorem`, `Irrep`, `IsFrobenius`, `CurveOf`

**GaussianFoundations.Points.H1** (6): `Sharp`, `SharpOn`, `IsCup`, `TheoremB`, `RationalPointsDuality`, `ZerosArePoints₂`

**GaussianFoundations.Points.Point** (2): `IsSum`, `Over`

**GaussianFoundations.Probe** (6): `Separate`, `Window`, `Shape`, `Shape.Fits`, `Bounds`, `Rich`

**GaussianFoundations.Rules** (4): `IsOpenProfile`, `Thin`, `Square`, `Factor`

**GaussianFoundations.Rules.Square** (2): `Fin`, `Diagonal`

**GaussianFoundations.Sheaf** (2): `Core`, `Moves`

**GaussianFoundations.SlidingFunctions** (12): `System`, `System.Good`, `Motive`, `Digits`, `VariesOn`, `Lead`, `Frobenius`, `IsNarrow`, `Tower`, `Extension`, `System.IsBasis`, `HasPackets`

**GaussianFoundations.SlidingFunctions.Frobenius** (5): `Slides`, `Realises`, `HasCoherence`, `SlidingFunctionCoherence`, `Theorems`

**GaussianFoundations.Statement** (1): `IsLFunction`

**GaussianFoundations.Zeros** (2): `Within`, `RadonOn`

**GeneralLinearForms.ClassicalForms** (1): `CuspFn`

**GeneralLinearForms.CompletedLFunctionComparison** (1): `Grp`

**GeneralLinearForms.Langlands.Cover** (1): `Same`

**GeneralLinearForms.Local** (1): `IsRec`

**GeneralLinearForms.MainStatements₂** (11): `CuspidalRep`, `Foundations`, `Ramanujan`, `Lifts`, `Extension`, `IsCompletion`, `Artin`, `Variety`, `Langlands`, `LanglandsGroupComplements`, `LanglandsGroupLawsOverField`

**GeneralLinearForms.MainStatements₂.Analytic** (2): `HasPoles`, `Group`

**GeneralLinearForms.MainStatements₂.Artin** (1): `Gives`

**GeneralLinearForms.MainStatements₂.Classical2** (7): `IsMaassForm`, `IsEigenform`, `IsNew`, `Normal`, `IsAdelisation₂`, `Attached`, `Shape`

**GeneralLinearForms.MainStatements₂.CuspidalRep** (2): `Component`, `Invariants`

**GeneralLinearForms.MainStatements₂.Group** (11): `Datum`, `ObeysRiemann`, `IsSatoTate`, `IsLine`, `IsLocal`, `IsArchimedean`, `Characters`, `OnGood`, `Shape`, `Group`, `GroupOnTransfers`

**GeneralLinearForms.MainStatements₂.Group.Datum** (3): `Classes`, `Lifted`, `Poles`

**GeneralLinearForms.MainStatements₂.Langlands** (5): `Bijection`, `AtPrime`, `AtInfinity`, `Transfers`, `Laws`

**GeneralLinearForms.MainStatements₂.LanglandsGroupUniqueness** (5): `Half`, `Classes`, `Side`, `Same`, `IsModel`

**GeneralLinearForms.MainStatements₂.Least2** (4): `Tied`, `Data`, `IsSystem`, `Group`

**GeneralLinearForms.MainStatements₂.Pairs** (1): `Group`

**GeneralLinearForms.MainStatements₂.Params** (5): `Sources`, `Poles`, `Laws`, `Shape`, `Group`

**GeneralLinearForms.MainStatements₂.Sato2** (3): `Components`, `SatoTateGroupClassification`, `Projection`

**GeneralLinearForms.MainStatements₂.Sato2.Components** (1): `Laws`

**GeneralLinearForms.MainStatements₂.Shape** (2): `Splitting`, `Shape`

**GeneralLinearForms.MainStatements₂.Weil2** (6): `Candidate`, `Datum`, `Free`, `OnGood`, `Shape`, `Group`

**GeneralLinearForms.MainStatements₂.Weil2.Candidate** (4): `Abelianises`, `IsWeil`, `AtPrime`, `IsQuotient`

**GeneralLinearForms.MainStatements₂.Weil2.Datum** (1): `Lifts`

**GeneralLinearForms.RamanujanBridge** (1): `Ops`

**GeneralLinearForms.RankinSelbergDefinitions** (1): `AdeleTopologyProperties`

**GeneralLinearForms.SatakeSystemBackground** (1): `CuspFormTheory`

**GeneralLinearForms.Twisted** (1): `IsArch`

**GrothendieckKatz** (4): `Connection`, `Model`, `BundleConnection`, `AlgebraicGroup`

**LanglandsGroupTheory** (3): `IsFrobenius`, `Labels`, `Equipped`

**LanglandsGroupTheory.Labels** (1): `IsFrob`

**LocalCorrespondence** (8): `LF`, `Ext`, `WD`, `Irr`, `Ms`, `IsEps`, `IsLocalLanglandsCorrespondence`, `LocalFieldModel`

**LocalLanglandsTheory** (2): `Datum`, `Compatible`

**LocalLanglandsTheory.ConjugatesUnderAutComplex** (4): `IsEquivariantAt`, `IsConjugateForm`, `IsRationalForm`, `Choices`

**LocalLanglandsTheory.Datum** (2): `IsRep`, `Laws`

**Maass** (5): `Scale`, `Chart`, `Matrices`, `Wide`, `AllFields`

**MainClauses.AbelianCuspForms** (11): `AbelianVariety`, `Pair`, `Tate`, `TateModule`, `AbelianVariety.CitedProperties`, `GaloisForm`, `WeightForm`, `CorrespondenceFinite`, `Correspondence`, `AbelianScheme`, `IsBaseChange`

**MainClauses.AnabelianReciprocity.AnabelianReciprocityLaw** (10): `Extension`, `Extension.IsAdmissible`, `SerreFactors`, `Resolution`, `SmoothCurve`, `Extension.Identification`, `ComplementsOver`, `StableGraph`, `LocalLawOver`, `Cut`

**MainClauses.AnabelianReciprocity.AnabelianReciprocityLaw.Extension** (10): `IsHyperbolic`, `Level`, `Level.Layer`, `Reciprocity`, `Entireness`, `HasLObject`, `LObjectEntireness`, `Keeps`, `VertexNormalizer`, `IsPeriodic`

**MainClauses.AnabelianReciprocity.AnabelianReciprocityLaw.SmoothCurve** (1): `Completion`

**MainClauses.AnabelianReciprocity.AnabelianReciprocityLaw.StableGraph** (1): `IsOfCurves`

**MainClauses.AnabelianReciprocity.Forms** (7): `Curve`, `Curve.Frame`, `MarkedCurve`, `Family`, `OuterAction`, `Decomposition`, `EachOnce`

**MainClauses.AnabelianReciprocity.Forms.HyperbolicCurveLGroup** (8): `IsLift`, `IsDrinfeldPair`, `IsStandardMarking`, `GroupTheory`, `GaloisTheory`, `LGroupTheorem`, `IharaIsomorphism`, `GivenCurve`

**MainClauses.AnabelianReciprocity.ProP** (1): `IsProHyperbolic`

**MainClauses.AnabelianReciprocity.Tower** (15): `IsOpenIn`, `Extension`, `Extension.Surjection`, `Lift`, `FullRepresentation`, `IsIntegralFamily`, `Cover`, `Chain`, `Chain.Cone`, `ExtensionsAreOuterActions`, `IsDeRhamOfWeightOne`, `ArtinType`, `ArtinSystem`, `Form`, `FormTower`

**MainClauses.AnabelianReciprocity.Tower.Form** (1): `IsEigenform`

**MainClauses.ArithmeticGeometry** (14): `IsGeometric`, `IsExact`, `LocalFactors`, `IsSerreFactors`, `IsCompleted`, `Riemann`, `IsAutomorphic`, `IsLambda`, `IsFunctionalEquation`, `IsobaricReciprocityFor`, `CompatibleSystem`, `CompatibleSystem.IsMember`, `Selberg`, `Existence`

**MainClauses.ArithmeticGeometry.AbelGeometry** (2): `IsEtaleModular`, `Forms`

**MainClauses.ArithmeticGeometry.AllSums** (5): `IsParameter`, `Bijection`, `OverField`, `Families`, `Composite`

**MainClauses.ArithmeticGeometry.Artin** (1): `Corresponds`

**MainClauses.ArithmeticGeometry.Chow** (9): `Correspondence`, `Hyper`, `Variety`, `Roof`, `Place`, `Motive`, `IsTensorCategory`, `IsMotiveOf`, `IsReciprocity`

**MainClauses.ArithmeticGeometry.Chow.Variety** (1): `Product`

**MainClauses.ArithmeticGeometry.Complete** (1): `Correspondence`

**MainClauses.ArithmeticGeometry.Congruence** (12): `IsCuspForm`, `Selberg`, `IsMaass`, `Hyperbolic`, `IsForm`, `IsEigenform`, `Hecke`, `IsArtinOf`, `Quarter`, `Tie`, `IsMaassForm`, `Rational`

**MainClauses.ArithmeticGeometry.CoverRepresentations.CoverEveryPlace** (1): `Composite`

**MainClauses.ArithmeticGeometry.DescentOverNumberFields** (4): `Sums`, `Descent`, `WeightMonodromy`, `ArtinType`

**MainClauses.ArithmeticGeometry.Dict** (3): `OneRepresentation`, `SameLocalInvariants`, `OverField`

**MainClauses.ArithmeticGeometry.Eigen** (6): `Agrees`, `Forms`, `Tempered`, `OverField`, `RankTwo`, `EveryRank`

**MainClauses.ArithmeticGeometry.Etale** (3): `IsWeilSystem`, `IsRationalSystem`, `IsRealization`

**MainClauses.ArithmeticGeometry.Field** (11): `Factors`, `IsIntrinsic`, `IsCompleted`, `IsAnalytic`, `IsWeilSystem`, `IsLFunction`, `IsCompatible`, `IsGaloisSide`, `IsLFunctionOfCohomology`, `IsWeightOne`, `IsModular`

**MainClauses.ArithmeticGeometry.FiniteType** (1): `IsMotivicCuspForm`

**MainClauses.ArithmeticGeometry.FlathDecomposition** (2): `IrreducibleGKModule`, `Components`

**MainClauses.ArithmeticGeometry.FlathDecomposition.Components** (1): `IsProduct`

**MainClauses.ArithmeticGeometry.FunctorialOperations** (4): `IsProduct`, `IsLift`, `IsParameter`, `Corresponds`

**MainClauses.ArithmeticGeometry.Growth** (1): `IsContinuation`

**MainClauses.ArithmeticGeometry.Infinity** (3): `HarishChandra`, `Local`, `Component`

**MainClauses.ArithmeticGeometry.Joint** (3): `Distribution`, `Sums`, `Groups`

**MainClauses.ArithmeticGeometry.Lift** (3): `LocalParameters`, `Parameters`, `Constituents`

**MainClauses.ArithmeticGeometry.MaassFormsAdelic** (5): `DefinitionsAgree`, `Coefficients`, `IsArtinOf`, `IsSource`, `Result`

**MainClauses.ArithmeticGeometry.Mixed** (2): `OperatorSpace`, `Tower`

**MainClauses.ArithmeticGeometry.Model** (5): `OneRepresentation`, `Forms`, `LocalFactors`, `Geometric`, `AdicReciprocity`

**MainClauses.ArithmeticGeometry.Name** (2): `IsField`, `Agree`

**MainClauses.ArithmeticGeometry.Newform** (1): `IsLocalGlobal`

**MainClauses.ArithmeticGeometry.Param** (4): `IsParameter`, `Bijection`, `OverField`, `Identifies`

**MainClauses.ArithmeticGeometry.Place** (4): `WeilDeligne`, `IsLocalGaloisReading`, `WordsFor`, `IsCompatible`

**MainClauses.ArithmeticGeometry.Projector** (4): `Correspondence`, `IsLFunction`, `IsGaloisSide`, `IsAutomorphicMotive`

**MainClauses.ArithmeticGeometry.Proper** (3): `IsLFunction`, `IsGaloisSide`, `IsLFunctionOverField`

**MainClauses.ArithmeticGeometry.ProperChow** (4): `Correspondence`, `Variety`, `Roof`, `Chart`

**MainClauses.ArithmeticGeometry.Purity** (6): `Data`, `Belongs`, `IsPureSystem`, `IsProduct`, `IsMember`, `IsSystem`

**MainClauses.ArithmeticGeometry.Rest.Proj** (3): `Correspondence`, `IsRational`, `IsAutomorphicMotive`

**MainClauses.ArithmeticGeometry.Rest.WeilDeligneOperations₂** (2): `IsPair`, `Commutes`

**MainClauses.ArithmeticGeometry.Rest.ZerosAndPoles** (1): `IsOrder`

**MainClauses.ArithmeticGeometry.Ring** (15): `IsEmbedding`, `IsRep`, `IsFontaineWeilDeligneWith`, `IsSplitting`, `IsSubobject`, `Laws`, `Crystalline`, `Constants`, `Admissibility`, `WeilDeligne`, `Filtration`, `GaussRing`, `IsPeriodRingIdentification`, `IsSandwich`, `IsPure`

**MainClauses.ArithmeticGeometry.Transfer** (3): `IsBaseChange`, `IsInduction`, `IsGlobal`

**MainClauses.ArithmeticGeometry.Variety** (2): `IsLFunction`, `IsGaloisSide`

**MainClauses.ArithmeticGeometry.Words** (3): `Parameters`, `Components`, `Multiplicities`

**MainClauses.IntegralRep** (11): `Rep`, `Basics`, `IsPure`, `IsPartialLFunctionPoleCleared`, `ObeysRiemann`, `FiniteProduct`, `CompletionData`, `IsCompletion`, `IsWeakCompletion`, `IsUniqueCompletion`, `Theorems`

**MainClauses.IntegralRep.Rep** (3): `IsQuotientMap`, `Series`, `IsOmitted`

**ModelCorollaries.Statement** (9): `CuspFormAnyRank`, `IsSatoTate`, `ObeysRiemann`, `NotEmpty`, `IsCompleted`, `IsParameter`, `IsTransfer`, `Equidistributed`, `Claims`

**PadicHodge** (2): `Good`, `Mor`

**PadicHodge.T** (2): `AmaxCoefficientProperties`, `DeRhamRingEmbedding`

**PeriodRingTheory** (4): `IsC`, `IsAct`, `Per`, `Plus`

**Quarter** (1): `IsMaassForm`

**RamanujanBound.Statement** (2): `IsCuspForm`, `HasSatake`

**RamanujanSelberg** (3): `IsCuspForm`, `Form`, `RealIsobaricSum`

**RankTwoForms.Statement** (1): `Eigenform`

**ReciprocityAllWeights.GaloisAwayFromEll** (2): `IsIrreducibleGeometric`, `ReciprocityFor`

**ReciprocityAllWeights.GaloisConjugates** (2): `IsConjugateEverywhere`, `IsArithmeticForm`

**ReciprocityAllWeights.LocalGlobalCompatibility** (1): `IsExact`

**SectionsAndComplements** (5): `Section`, `Conclusion`, `OpenConclusion`, `BirationalSection`, `BirationalConclusion`

**SectionsAndComplements.Close.BlockLifts** (2): `Splitting`, `IsParameter`

**SectionsAndComplements.Close.FunctorialLifts** (10): `IsLift`, `IsFin`, `IsInf`, `Chart`, `Operations`, `Commutes`, `Along`, `Representations`, `Parameters`, `BuzzardGee`

**SectionsAndComplements.Close.Gb** (8): `IsLFunction`, `Parameters`, `Distribution`, `IsField`, `Agree`, `Sums`, `Groups`, `Components`

**SectionsAndComplements.Close.Gq** (13): `IsTwisted`, `IsChart`, `Twists`, `Sums`, `Signs`, `Pairs`, `Local`, `Transfers`, `Examples`, `Laws`, `Attached`, `GeometricRepresentations₂`, `Forms`

**SectionsAndComplements.Close.Gr** (10): `IsFinMap`, `IsInfMap`, `IsGlobal`, `Places`, `Representations`, `IsLFunction`, `IsRealisation`, `HasField`, `Agree`, `Splitting`

**SectionsAndComplements.Close.Gs** (2): `IsAutomorphic`, `IsRational`

**SectionsAndComplements.Close.Gu** (3): `IsObstruction`, `Descent`, `IsOrder`

**SectionsAndComplements.Close.NonUnitaryPairs** (3): `Riemann`, `Mixed`, `Exist`

**SectionsAndComplements.Close.RationalityOfParameters** (3): `IsConjugateSum`, `IsRationalSum`, `Choices`

**SectionsAndComplements.Close.Two** (1): `Converse`

**SectionsAndComplements.Close.WeilForm** (7): `IsFinMap`, `IsInfMap`, `IsRealMap`, `IsTied`, `LocalParameters`, `Parameters`, `IsLift`

**ShtukaTheory** (18): `AlgebraicPrime`, `Weight`, `Index`, `Adic`, `Spaces`, `System`, `System.Hom`, `Preworld`, `HeightedPlaceSystem`, `Fibre`, `IsTrace`, `GalRep`, `HasDim`, `Noises`, `NoisesExist`, `Spot`, `System.In`, `HeightedPlaceSystem.In`

**ShtukaTheory.AlgebraicPrime** (1): `Simple`

**ShtukaTheory.Fibre** (4): `State`, `Box`, `IsLattice`, `Spans`

**ShtukaTheory.GalRep** (1): `IsFrame`

**ShtukaTheory.HeightedPlaceSystem** (1): `LowLattice`

**ShtukaTheory.Index** (1): `HasSize`

**ShtukaTheory.Model** (1): `Shares`

**ShtukaTheory.ModelOverPrimes** (6): `Marks`, `Sites`, `Zones`, `Big.SizeLe`, `Mx`, `Tied`

**ShtukaTheory.Positive** (2): `Motive`, `Motive.Fixed`

**ShtukaTheory.Scaling** (1): `Level`

**ShtukaTheory.Shtuka** (3): `Small`, `Good`, `GoodPlace`

**ShtukaTheory.Statement** (3): `GoodPrime`, `FrobAt`, `ShtukaOf`

**SlidingFunctions** (3): `IsShortUnimodal`, `Tower.Curves`, `Ground`

**SlidingFunctions.Tower** (1): `HasLFunctions`

**SymmetricPowerDeduction** (4): `Loc`, `TotallyRealSubfield`, `PrimeWithPadicComplexIso`, `MatrixGaloisRep`

**SymmetricPowerDeduction.Loc** (1): `Laws`

**SymplecticTransfer** (2): `URep`, `Blocks`

**TotallyRealAndCMFunctoriality** (1): `Fam`

**UnitarySimilitudeShimura** (4): `Over`, `IntegralCorrespondence`, `Coh`, `WeilCoh`

**Weights.Statement** (1): `IsNumberFieldGaloisRepresentation`

**WeilDeligneTheory** (4): `WeilDeligneRep₂`, `Pt`, `IsEps`, `Ov`

**WeilDeligneTheory.T** (7): `Weil`, `Dec`, `Rec`, `Psi`, `Hecke`, `Eps`, `ParFacts`
