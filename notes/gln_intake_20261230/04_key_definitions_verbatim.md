# 04 · Key Definitions from `Challenge.lean` (Verbatim)

**Compiled for:** Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 30 December 2026

**Source:** `Challenge.lean` at the stated lines. Blocks stop at the first blank line, so a few definitions are cut short; long lines (>520 characters) are truncated and marked. [VERBATIM] unless marked.
Names are as parsed with a namespace stack; the namespace shown is my reconstruction (approximate when a definition sits inside nested `section`s).


## Local Langlands data, epsilon factors, reciprocity record

### `EpsilonFactorFunction` — line 8117
```lean
abbrev EpsilonFactorFunction := ∀ x : LF, AddChar x.K Circle → (x.W → ℂ) → ℂ
```

### `LocalCorrespondence.Rec` — line 8242
```lean
abbrev Rec := ∀ x n, Irr x n → WD x n
```

### `IsLocalLanglandsData` — line 8273
```lean
def IsLocalLanglandsData (a : ArtinMapFamily) (ε : EpsilonFactorFunction) (r : Rec) : Prop := IsArt a ∧ IsEps a ε ∧ IsLocalLanglandsCorrespondence a ε r
```

### `LLC (local Langlands correspondence statement)` — line 8289
```lean
def LLC : Prop := All ∧ LocalDataNonempty ∧ (∃ a ε r, IsLocalLanglandsData a ε r) ∧ (∀ a a', IsArt a → IsArt a' → a = a') ∧
  (∀ a ε ε', IsArt a → IsEps a ε → IsEps a ε' → ∀ x (D : Ms x) n (V : WD x n), ε x D.ψ V.tr = ε' x D.ψ V.tr) ∧
  (∀ a ε r a' ε' r', IsLocalLanglandsData a ε r → IsLocalLanglandsData a' ε' r' → ∀ x n σ, (r x n σ).Iso (r' x n σ)) ∧
  ∀ a ε r, IsLocalLanglandsData a ε r → HenniartUniqueness a ε r ∧ Natural a ε r
```

## Automorphic representations and families

### `AutomorphicRepresentation.Rep` — line 8638
```lean
structure Rep where
  V : Submodule ℂ (AdelicFunction F n)
  W : Submodule ℂ (AdelicFunction F n)
  aut : ∀ φ ∈ V, IsAut φ
  irr : IrrSub W V
```

### `Rep.Cuspidal` — line 8648
```lean
def Cuspidal : Prop := 0 < n ∧ π.W = ⊥ ∧ ∀ φ ∈ π.V, HasVanishingConstantTerms φ
```

### `Rep.Unitary` — line 8650
```lean
def Unitary : Prop := ∀ z : (Ad F)ˣ, ∃ c : ℂ, ‖c‖ = 1 ∧ ∀ φ ∈ π.V, rt (blockScalarDiagonal n z) φ - c • φ ∈ π.W
```

### `Rep.Tempered` — line 8666
```lean
def Tempered : Prop := (∀ v, π.IsTemperedAlong (finitePlaceEmbedding v)) ∧ (∀ w hw, π.IsTemperedAlong (infinitePlaceEmbedding w (ringEquivRealOfIsReal hw))) ∧
  ∀ w hw, π.IsTemperedAlong (infinitePlaceEmbedding w (ringEquivComplexOfIsComplex hw))
```

### `AutomorphicRepresentation.Fam` — line 8796
```lean
structure Fam where
  fin : ∀ v : Pl F, LocalCorrespondence.WD (lf v) n
  inf : ∀ τ : F →+* ℂ, Representation ℂ (ArchimedeanLanglandsParameter.W τ) (Fin n → ℂ)
```

### `Rep.Rec` — line 8813
```lean
def Rep.Rec (π : Rep F n) (φ : Fam F n) : Prop := π.RecFin rec φ ∧ ∀ τ, π.RecAt τ (φ.inf τ)
```

## Completed L-functions

### `Aux` — line 9278
```lean
structure Aux where
  c : Fˣ
  ψ : ∀ v : Pl F, AddChar (lf v).K Circle
  cont : ∀ v, Continuous (ψ v)
  unr : ∀ᶠ v in cofinite, ∀ x, ‖x‖ ≤ 1 → ψ v x = 1
  triv : ∀ x : F, (∏ᶠ v, ψ v (algebraMap F _ x)) * Circle.exp (2 * Real.pi * (Algebra.trace ℚ F (c * x) : ℚ)) = 1
  Φ : ∀ v : Pl F, (lf v).W
  frob : ∀ v, LocalCorrespondence.LF.deg (Φ v) = -1
  t : InfinitePlace F → F →+* ℂ
  pl : ∀ w, InfinitePlace.mk (t w) = w
```

### `HasCompletedEulerProduct` — line 9299
```lean
def HasCompletedEulerProduct (χ : Fam F n) (s x : ℂ) : Prop := HasProd (fun v => (InverseLocalLFactor₂ A χ v s)⁻¹) x
```

### `Nice` — line 9320
```lean
def Nice (χ : Fam F n) (T : Multiset ℝ) : Prop := ∀ A χ', IsDualParameterFamily χ χ' → CompletedFunctionalEquation₃ ε A χ χ' (edge T)
```

### `Root` — line 9397
```lean
def Root (χ : Fam F n) : Prop := (∀ᶠ v in cofinite, WeilDeligneDictionary.cond (χ.fin v) = 0) ∧
  ∃ W : ℂ, ‖W‖ = 1 ∧ ∀ A s, globalEpsilon ε A χ s = W * (globalConductorNorm χ : ℂ) ^ (1 / 2 - s)
```

## Grand Riemann hypothesis and Ramanujan (model versions)

### `Model.Riemann` — line 23629
```lean
def Riemann {n : ℕ} (ψ : Fam F n) (T : Multiset ℝ) : Prop := Nice ε ψ T ∧ Root ε ψ ∧ ∀ (X : Aux F) (E : ℂ → ℂ), Differentiable ℂ E →
  (∀ s : ℂ, 1 < s.re → ∃ x, HasCompletedEulerProduct X ψ s x ∧ E s = CompletedLFunctionResults.pol (CompletedLFunctionResults.edge T) s * x) → OrderLeOne E ∧ ∀ s, E s = 0 → s.re = 1 / 2
```

### `Model.Ramanujan` — line 23632
```lean
def Ramanujan : Prop := ∀ n (π : Rep F n), π.Cuspidal → π.Unitary → π.Tempered ∧ (∀ φ, π.Rec rec φ → φ.Tempered) ∧ ∀ v a, π.HasSatakeParameters v a → ∀ z ∈ a, ‖z‖ = 1
```

### `Model.MultiplicityOne` — line 23634
```lean
def MultiplicityOne : Prop := ∀ n (φ ψ : Fam F n), Isobaric rec φ .univ → Isobaric rec ψ .univ → (∀ᶠ v in cofinite, (φ.fin v).Iso (ψ.fin v)) → φ.Iso ψ
```

### `Model.GrandRiemann` — line 23636
```lean
def GrandRiemann : Prop := ∀ n r (m : Fin r → ℕ) (π : ∀ i, Rep F (m i)) (ψ : Fam F n), 0 < r → ψ.IsIsobaricSum rec π 0 →
  (∃ T, Riemann ε ψ T ∧ ∀ t, T.count t = {i | CompletedLFunctionResults.IsAbs (π i) t}.ncard) ∧
  ∀ n' r' (m' : Fin r' → ℕ) (π' : ∀ i, Rep F (m' i)) (ψ' : Fam F n') χ, 0 < r' → ψ'.IsIsobaricSum rec π' 0 → ψ.IsTensorFamily ψ' χ →
    Isobaric rec χ {0} ∧ ∃ T, Riemann ε χ T ∧ ∀ t, T.count t = {p : Fin r × Fin r' | CompletedLFunctionResults.Contra (π p.1) (π' p.2) t}.ncard
```

### `Model.StrongArtin` — line 23645
```lean
def StrongArtin : Prop := ∀ n : ℕ,
  (∀ r : Gal(AlgebraicClosure F/F) →* GL (Fin n) ℂ, Continuous r → (∃ ψ : Fam F n, ψ.Gal r) ∧ ∀ ψ : Fam F n, ψ.Gal r → Isobaric rec ψ {0} ∧ (ψ.Cuspidal rec ↔ IsIrreducible r) ∧
    (∀ r' : Gal(AlgebraicClosure F/F) →* GL (Fin n) ℂ, Continuous r' → (ψ.Gal r' ↔ ∃ a, ∀ g, r g * a = a * r' g)) ∧
    (0 < n → Riemann ε ψ (Multiset.replicate (Module.finrank ℂ (Artin.invariants ((Units.coeHom _).comp r))) 0))) ∧
  ∀ ψ : Fam F n, Isobaric rec ψ {0} → ((∃ r, ψ.Gal r ∧ Continuous r) ↔ ∀ τ (x : ArchimedeanLanglandsParameter.W τ) (z : ℂ), x.1.val = z → ψ.inf τ x = 1)
```

### `OrderLeOne` — line 21843
```lean
def OrderLeOne (f : ℂ → ℂ) : Prop := ∀ δ : ℝ, 0 < δ → ∃ K : ℝ, ∀ s, ‖f s‖ ≤ K * Real.exp (‖s‖ ^ (1 + δ))
```

### `Selberg.RiemannHypothesis` — line 23778
```lean
def RiemannHypothesis : Prop := ∀ s, F.entire s = 0 → s.re = 1 / 2 ∨ ∃ g ∈ F.gamma, ∃ n : ℕ, g.1 * s + g.2 = -n
```

## Maass forms / eigenvalue 1/4

### `Quarter.IsMaassForm` — line 24885
```lean
structure IsMaassForm (N : ℕ) (χ : DirichletCharacter ℂ N) (f : ℍ → ℂ) : Prop where
  smooth : ContDiffOn ℝ ∞ (f ∘ ofComplex) {z | 0 < z.im}
  automorphic : ∀ γ ∈ Gamma0 N, ∀ z : ℍ, f (γ • z) = χ (γ 1 1 : ℤ) * f z
  bounded : ∃ C : ℝ, ∀ z, ‖f z‖ ≤ C
  cuspidal : ∀ (γ : SL(2, ℤ)) (z : ℍ), ∫ x in (0 : ℝ)..N, f (γ • (x +ᵥ z)) = 0
  eigenvalue : ∀ z : ℍ, -(z.im : ℂ) ^ 2 * Δ (f ∘ ofComplex) (z : ℂ) = f z / 4
```

### `Quarter.EigenvaluesAreAlgebraic` — line 24896
```lean
def EigenvaluesAreAlgebraic : Prop :=
  ∀ (N : ℕ) (χ : DirichletCharacter ℂ N) (f : ℍ → ℂ) (a : ℕ → ℂ), 0 < N → IsMaassForm N χ f →
    f ≠ 0 → (∀ n, 0 < n → maassHecke χ n f = a n • f) → ∀ n, 0 < n → IsAlgebraic ℚ (a n)
```

### `(line) Maass eigenvalue 1/4 + t^2` — line 20490
```lean
  | .maass t => IsMaassForm χ (1 / 4 + (t : ℂ) ^ 2) f
```

## Sato–Tate, weight–monodromy, Fontaine–Mazur

### `Field.SatoTate` — line 24297
```lean
def SatoTate : Prop :=
  (∀ (ℓ r : ℕ) [Fact ℓ.Prime] (ι : PadicAlgCl ℓ →+* ℂ) (ρ : Gal(AlgebraicClosure F/F) →* GL (Fin r) (PadicAlgCl ℓ)), (Geometric ρ → FontaineMazurTheory.SatoTate.Law ι ρ) ∧
    ∀ (X : Scheme.{0}) (f : X ⟶ Spec (.of F)) (d i : ℕ), IsVariety d f → IsCohomology f i ρ → HasWeight ρ i ∧ FontaineMazurTheory.SatoTate.Law ι ρ) ∧
  ∀ (r : ℕ) (ψ : Fam F r), Isobaric rec ψ .univ → Algebraic ψ → ∃ K : Subgroup (Matrix.unitaryGroup (Fin r) ℂ), IsClosed (K : Set (Matrix.unitaryGroup (Fin r) ℂ)) ∧
    ∃ (x : HeightOneSpectrum (𝓞 F) → K) (b : _), FontaineMazurTheory.SatoTate.IsEquidistributed x ∧ CompletedLFunctionResults.HasFrobeniusEigenvalues ψ b ∧ ∀ᶠ v in cofinite, (x v).val.val.charpoly.roots = (b v).map fun α : ℂ => α / ‖α‖
```

### `Proper.WeightMonodromy` — line 26110
```lean
def WeightMonodromy : Prop := WeightMonodromyOverPadicFields ∧ JannsenWeightMonodromyPadic ∧ PureAtAllPlaces ∧
  ∀ (K : Type) [Field K] (X : Scheme.{0}) (f : X ⟶ Spec (.of K)) (d : ℕ), IsVariety d f → IsSmoothProper d f
```

### `WeightMonodromyEveryPrime.FontaineMazur` — line 25646
```lean
def FontaineMazur : Prop :=
  ∀ (F : CharactersWithLocalConditions.Fld) [NumberField F] (c : CharactersWithLocalConditions.Qb ≃ₐ[F] AlgebraicClosure F) (ℓ : ℕ) [Fact ℓ.Prime] (σ : PadicAlgCl ℓ ≃+* ℂ) (r : ℕ)
    (ρ : Gal(AlgebraicClosure F/F) →* GL (Fin r) (PadicAlgCl ℓ)), Continuous ρ → IsSemisimple ρ →
    List.TFAE [IsGeometric ρ,
      ∃ A, IsLAlgebraic A ∧ Matches σ ρ A,
      ∃ A wt, IsExact σ (ρ.comp c.autCongr.toMonoidHom) A wt,
      ∃ 𝒮 : CompatibleSystem F r, 𝒮.IsMember c σ ρ ∧ ∀ (ℓ₁ : ℕ) [Fact ℓ₁.Prime] (σ₁ : PadicAlgCl ℓ₁ ≃+* ℂ), ∃ ρ₁, 𝒮.IsMember c σ₁ ρ₁,
      ∃ (ℓ₁ : ℕ) (_ : Fact ℓ₁.Prime) (σ₁ : PadicAlgCl ℓ₁ ≃+* ℂ) (ρ₁ : Gal(AlgebraicClosure F/F) →* GL (Fin r) (PadicAlgCl ℓ₁)), IsGeometric ρ₁ ∧
        ∀ᶠ v : HeightOneSpectrum (𝓞 F) in cofinite, ∀ 𝔓 : Ideal (𝓞 (AlgebraicClosure F)), 𝔓.IsMaximal → 𝔓.LiesOver v.asIdeal →
          ∀ g : Gal(AlgebraicClosure F/F), (∀ x : 𝓞 (AlgebraicClosure F), g • x - x ^ Ideal.absNorm v.asIdeal ∈ 𝔓) →
            (ρ g⁻¹).val.charpoly.map σ.toRingHom = (ρ₁ g⁻¹).val.charpoly.map σ₁.toRingHom,
      ∃ (k : ℕ) (n : Fin k → ℕ) (τ : ∀ j, Gal(AlgebraicClosure F/F) →* GL (Fin (n j)) (PadicAlgCl ℓ)),
        (∀ g, (ρ g).val.charpoly = ∏ j, (τ j g).val.charpoly) ∧ ∀ j, Continuous (τ j) ∧ IsIrreducible (τ j) ∧ ∃ w m, HasArithmeticTwist (τ j) w m] ∧
    ∀ w, IsGeometric ρ ∧ IsPure σ (ρ.comp c.autCongr.toMonoidHom) w ↔ ∃ m, HasArithmeticTwist ρ w m
```

## Covers, section conjecture, shtukas, zeros as points

### `FormsAsCovers.Statement.IsCover` — line 15347
```lean
def IsCover (f : Eigenform n E) : Prop :=
  ∀ (L : Lin) [World L] [Integers.Large L] (Θ : Integers.Theta L) (Z : Flow) (N : Integers.Cover Θ Z), Equipped L → IsAbsolute N →
    Nonempty (Labels N E) ∧ ∀ Λ : Labels N E, ∃ ρ : Λ.group →ₜ* Matrix.unitaryGroup (Fin n) ℂ,
      (∀ᶠ v in cofinite, (∃ u, Λ.IsFrob v u) ∧ ∀ u, Λ.IsFrob v u → (ρ u).1.charpoly.roots = params f v) ∧
      ∀ V : Submodule ℂ (Fin n → ℂ), (∀ g, ∀ x ∈ V, (ρ g).1.mulVec x ∈ V) → V = ⊥ ∨ V = ⊤
```

### `FormsOfAllRanks.Statement.Eigenform` — line 10130
```lean
structure Eigenform (n : ℕ) (E : Type) [Field E] [NumberField E] where
  φ : GL (Fin n) 𝔸[E] → ℂ
  S : Finset (HeightOneSpectrum (𝓞 E))
  α : HeightOneSpectrum (𝓞 E) → Fin n → ℂ
  cusp : IsCuspForm φ
  satake : ∀ p ∉ S, HasSatake p φ (α p)
```

### `SectionConjecture` — line 29499
```lean
def SectionConjecture : Prop :=
  ∀ (K : Type) [Field K] [NumberField K] (X : Over (Spec (.of K))) [SmoothOfRelativeDimension 1 X.hom] [IsProper X.hom]
    [GeometricallyConnected X.hom], 2 ≤ genus X → Conclusion X
```

### `AbelianMotives.Shtukas` — line 37222
```lean
def Shtukas : Prop := ∃ (_ : NoisesExist) (B : Base) (S : ModelOverPrimes.Sites B.zones.D) (W : HeightedPlaceSystem), Nonempty (W.In S) ∧
  Scaling.TheoremC W ∧ Statement.RepresentationHasShtuka W ∧ LangTheoremOverIntegers W ∧ ∀ m : Positive.Motive, m.IsPositive W
```

### `Points.PointsAreZeros` — line 19018
```lean
def PointsAreZeros : Prop := ScalarsExist ∧
  ∀ (k : Type) [Field k] [Ground k] (L : Lin) [World L] [Sheaves L] [Places L] [Integers.Large L] [Module k L.M] [Scalars k L]
    (Θ : Integers.Theta L) (Z : Flow) (N : Cover Θ Z), Z.Lie → RationalPointsTheorem k N ∧
      ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] (h : H1 k N H), h.PairsSpan ∧ h.TheoremB ∧ h.RationalPointsDuality
```

### `ArithmeticGeometry.Words` — line 22785
```lean
def Words : Prop := AutomorphicRepresentationsGL.IsRecs AutomorphicRepresentationsGL.rec' ∧ ReciprocityAllWeights.CorrespondenceIsUnique ∧ LocalFields ∧ Parameters ∧ Components ∧ Multiplicities ∧
  NormPowers ∧ ∀ (k : CharactersWithLocalConditions.Fld) [NumberField k] (A : AutomorphicTensorProduct.Isob k), AutomorphicTensorProduct.Unit A → LocalLanglandsTheory.TemperedFin A ∧ LocalLanglandsTheory.TemperedInf A
```

## Arthur parameters

### `Chevalley.Ramanujan` — line 37556
```lean
def Chevalley.Ramanujan (G : Chevalley C n) : Prop :=
  ∀ (E : Type) [Field E] [NumberField E] (v : HeightOneSpectrum (𝓞 E)) (m : Measure (G.Space E)),
    IsProbabilityMeasure m → SMulInvariantMeasure (G.points 𝔸[E]) _ m →
  ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] (π : G.points (v.adicCompletion E) →* H ≃ₗᵢ[ℂ] H),
    Unitary.IsIrreducible π → IsWeaklyIn π m (G.place v · • ·) → IsGeneric π G.wt (C.A ·) G.e G.IsUnipotent →
      HasIwahoriVector π G.wt (C.A ·) (G.integral v) → IsTempered π
```

### `Split.Ramanujan` — line 37563
```lean
def Split.Ramanujan {D : Datum C κ} (G : Split D n) : Prop :=
  ∀ (E : Type) [Field E] [NumberField E] (v : HeightOneSpectrum (𝓞 E)) (m : Measure (G.Space E)),
    SigmaFinite m → SMulInvariantMeasure (G.points 𝔸[E]) _ m →
  ∀ (H : Type) [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H] (π : G.points (v.adicCompletion E) →* H ≃ₗᵢ[ℂ] H),
    Unitary.IsIrreducible π → IsWeaklyIn π m (G.place v · • ·) → IsGeneric π G.wt D.root G.e G.IsUnipotent →
      HasIwahoriVector π G.wt D.root (G.integral v) → IsTempered π
```
